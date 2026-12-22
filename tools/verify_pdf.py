#!/usr/bin/env python3
"""Audit the PDF against frozen Markdown, figures, named destinations, and text positions."""
from pathlib import Path
import sys, json, re, unicodedata, collections, argparse, subprocess, hashlib, xml.etree.ElementTree as ET
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject
from PIL import Image
from build_publication import TEXT, BUILD, MD, parse_files, file_anchor, chapter_anchor, num_anchor, figure_anchor, load_figures, ROOT

def normalize(s):return unicodedata.normalize('NFKC',s)
def chars(s):return collections.Counter(c for c in normalize(s) if unicodedata.category(c)[0] in 'LN')
def source_text(tokens):
    out=[]
    for t in tokens:
        if t.type=='inline':
            out.extend(c.content for c in t.children or [] if c.type in ('text','code_inline'))
        elif t.type=='fence':out.append(t.content)
    return '\n'.join(out)
def pixels(p):
    with Image.open(p) as i:
        i=i.convert('RGB');return (i.size,hashlib.sha256(i.tobytes()).hexdigest())
def href_page(reader,obj):
    try:return reader.get_page_number(obj.get_object())
    except Exception:return -1

def run(pdf,folder,baseline=False,extract_images=False,skip_bounds=False):
    folder.mkdir(parents=True,exist_ok=True);r=PdfReader(pdf);dests={k.lstrip('/').replace('5F','_'):r.get_destination_page_number(v) for k,v in r.named_destinations.items()}
    files=sorted(TEXT.glob('Part_*.md'))+sorted(TEXT.glob('Appendix_*.md'));pmap=parse_files(files)
    expected={e['anchor'] for _,es in pmap.values() for e in es}|{'toc'}
    figures=[] if baseline else load_figures();expected|={figure_anchor(x['id']) for x in figures}
    if figures:expected.add('figure_index')
    missing=sorted(expected-set(dests));outofrange={k:v for k,v in dests.items() if v<0 or v>=len(r.pages)}
    outlines=[]
    def walk(tree):
        for x in tree:
            if isinstance(x,list):walk(x)
            else:outlines.append((x.title,r.get_destination_page_number(x)))
    walk(r.outline)
    link_types=collections.Counter();bad_links=[];counter=collections.Counter();pageids={p.indirect_reference.idnum:i for i,p in enumerate(r.pages)}
    for i,p in enumerate(r.pages):
        counter[(round(float(p.mediabox.width)),round(float(p.mediabox.height)))]+=1
        for rr in p.get('/Annots',[]):
            an=rr.get_object()
            if an.get('/Subtype')!='/Link':continue
            if '/Dest' in an:
                d=an['/Dest'];link_types['internal']+=1
                if isinstance(d,list):
                    dest=d[0];pid=dest.idnum if hasattr(dest,'idnum') else getattr(getattr(dest,'indirect_reference',None),'idnum',None)
                    if pid not in pageids:bad_links.append((i+1,'internal',str(dest)[:100]))
                elif str(d).lstrip('/').replace('5F','_') not in dests:bad_links.append((i+1,'unresolved name',str(d)))
            elif '/A' in an:
                a=an['/A'];action=a.get('/S');link_types[str(action)]+=1
                if action=='/URI' and not str(a.get('/URI','')).startswith(('https://','http://','mailto:')):bad_links.append((i+1,'non-web URI',str(a.get('/URI'))[:200]))
                elif action not in ('/URI','/GoTo'):bad_links.append((i+1,str(action),str(a)[:200]))
    textfile=folder/'text.raw.txt';subprocess.run(['pdftotext','-raw',str(pdf),str(textfile)],check=True)
    text=textfile.read_text();pages=text.split('\f');pages=pages[:len(r.pages)];assert len(pages)==len(r.pages)
    regions=[]
    for f,(ts,es) in pmap.items():
        if f.name.startswith('Part_'):
            chapters=[e for e in es if e['level']==2]
            for ix,e in enumerate(chapters):
                end=chapters[ix+1]['i'] if ix+1<len(chapters) else len(ts)
                regions.append((e['anchor'],f.name,source_text(ts[e['i']:end])))
        else:regions.append((file_anchor(f),f.name,source_text(ts)))
    # The next main chapter/appendix or part-divider page defines the end of each region.
    starts=sorted([dests.get(k,-1) for k in expected if re.fullmatch(r'(?:ch_\d+|part_\d+|app_[A-I])',k)])
    report=[];symbol_deficits=[]
    critical_symbols=set('≤≥±→←↔↑↓×÷−+–—=<>√~≈≠°%/⁄:☐')
    for key,f,s in regions:
        start=dests.get(key,-1);end=min([x for x in starts if x>start]+[len(pages)])
        if start<0:continue
        pc=chars('\n'.join(pages[start:end]));sc=chars(s);total=sum(sc.values());deficits={c:n-pc[c] for c,n in sc.items() if n>pc[c]};dcount=sum(deficits.values())
        actual_text='\n'.join(pages[start:end]);sym_source=collections.Counter(c for c in s if c in critical_symbols);sym_pdf=collections.Counter(c for c in actual_text if c in critical_symbols);sym_def=sym_source-sym_pdf
        if sym_def:symbol_deficits.append({'id':key,'deficit':dict(sym_def)})
        report.append({'id':key,'file':f,'start_page':start+1,'end_page':end,'source_alnum':total,'extracted_alnum':sum(pc.values()),'deficient_alnum':dcount,'deficit_ratio':round(dcount/max(1,total),7),'deficient_characters':dict(sorted(deficits.items(),key=lambda x:-x[1])[:20])})
    images=[];missing_images=[];extra_images=[]
    if extract_images:
        imagefolder=folder/'extracted_images';imagefolder.mkdir(exist_ok=True)
        subprocess.run(['pdfimages','-png',str(pdf),str(imagefolder/'img')],check=True)
        wanted={pixels(p):str(p.relative_to(ROOT)) for p in sorted((TEXT/'ecg_atlas').glob('D*.png'))}
        wanted.update({pixels(x['_path']):str(x['_path'].relative_to(ROOT)) for x in figures})
        found=collections.defaultdict(list)
        for p in imagefolder.glob('img-*.png'):found[pixels(p)].append(p.name)
        missing_images=[v for k,v in wanted.items() if k not in found]
        extra_images=[n for k,n in found.items() if k not in wanted]
        images=[{'source':v,'extracted':found.get(k,[]),'width':k[0][0],'height':k[0][1],'pixel_sha256':k[1]} for k,v in wanted.items()]
    bounds=[];low=[];empty=[];toc_matches=[];toc_mismatches=[];toc_unchecked=[];toc_printed=[];toc_targets={}
    if not skip_bounds:
        bbox=folder/'bounds.xhtml';subprocess.run(['pdftotext','-bbox-layout',str(pdf),str(bbox)],check=True)
        ns='{http://www.w3.org/1999/xhtml}';pn=0
        first_part=dests['part_01'];toc_first=dests['toc'];fig_index=dests.get('figure_index',-1)
        def signature(d):
            if not isinstance(d,list) or len(d)<5:return None
            pid=getattr(d[0],'idnum',None)
            return (pid,round(float(d[2] or 0),1),round(float(d[3] or 0),1))
        anchor_by_dest={}
        for k,v in r.named_destinations.items():
            key=k.lstrip('/').replace('5F','_');page=v.raw_get('/Page');anchor_by_dest[(getattr(page,'idnum',None),round(float(v.get('/Left',0) or 0),1),round(float(v.get('/Top',0) or 0),1))]=key
        for evt,e in ET.iterparse(bbox,events=('end',)):
            if e.tag!=ns+'page':continue
            pn+=1;w=float(e.attrib['width']);h=float(e.attrib['height']);words=list(e.iter(ns+'word'));body=0;bad=[]
            for x in words:
                aw=x.attrib;left=float(aw['xMin']);top=float(aw['yMin']);right=float(aw['xMax']);bot=float(aw['yMax']);
                if top>45 and bot<h-55:body+=len(x.text or '')
                if left<-0.75 or top<-0.75 or right>w+0.75 or bot>h+0.75:bad.append((x.text,left,top,right,bot))
            if bad:bounds.append((pn,bad[:10]))
            if toc_first<=pn-1<first_part:
                page=r.pages[pn-1]
                # Bookmark refs are fields resolved by the typesetter; verify the printed number beside actual internal link destinations.
                lines=[]
                for line in e.iter(ns+'line'):
                    lw=sorted(list(line.iter(ns+'word')),key=lambda node:float(node.attrib['xMin']))
                    if not lw:continue
                    head=lw[0];txt=head.text or '';left=float(head.attrib['xMin']);yy=float(line.attrib['yMin']);yb=float(line.attrib['yMax'])
                    match=re.fullmatch(r'([0-9]+)[.·]*',txt)
                    if match and left<120 and yy>50 and yb<h-50:lines.append((yy,yb,int(match[1])))
                for ref in page.get('/Annots',[]):
                    ann=ref.get_object();dest=ann.get('/Dest');sig=signature(dest)
                    target=anchor_by_dest.get(sig)
                    if target is None or target=='toc' or target=='figure_index' or (fig_index>=0 and pn-1>=fig_index and target=='app_D'):continue
                    if target not in expected:continue
                    rect=ann.get('/Rect');mid=h-(float(rect[1])+float(rect[3]))/2
                    candidate=[(abs((t+b)/2-mid),number) for t,b,number in lines if abs((t+b)/2-mid)<18]
                    if not candidate:toc_unchecked.append([pn,target]);continue
                    distance,printed=min(candidate);expected_page=dests[target]+1
                    if printed==expected_page:toc_matches.append([pn,target,printed]);toc_targets[target]=True
                    else:toc_mismatches.append([pn,target,printed,expected_page,distance])
            if body<180:low.append((pn,body))
            if body==0:empty.append(pn)
            e.clear()
        assert pn==len(pages),(pn,len(pages))
    stats={'pdf':str(pdf),'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'pages':len(r.pages),'page_sizes':{f'{k[0]}x{k[1]}':v for k,v in counter.items()},'outline_entries':len(outlines),'expected_destinations':len(expected),'named_destinations':len(dests),'missing_destinations':missing,'out_of_range_destinations':outofrange,'link_counts':dict(link_types),'invalid_links':bad_links[:100],'text_replacement_characters':text.count('\ufffd'),'critical_symbol_deficits':symbol_deficits,'region_audit':report,'regions_with_deficit_over_0_5pct':[x for x in report if x['deficit_ratio']>.005],'bounds_violations':bounds,'toc_page_number_matches':len(toc_targets),'toc_page_number_mismatches_unmatched':[m for m in toc_mismatches if m[1] not in toc_targets],'toc_page_number_entries_unchecked':[m for m in toc_unchecked if m[1] not in toc_targets],'low_text_pages':low,'empty_text_pages':empty,'figures_verified':images,'missing_figures':missing_images,'unexpected_images':extra_images,'root_viewer_prefs':str(r.root_object.get('/ViewerPreferences'))}
    (folder/'pdf_verification.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2))
    (folder/'page_destinations.json').write_text(json.dumps(dests,indent=2))
    summary={k:v for k,v in stats.items() if k not in ('region_audit','low_text_pages','figures_verified')};summary['regions']=len(report);summary['low_text_page_count']=len(low);summary['exact_pixel_images']=len(images)-len(missing_images);print(json.dumps(summary,ensure_ascii=False,indent=2))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('pdf',type=Path);ap.add_argument('folder',type=Path);ap.add_argument('--baseline',action='store_true');ap.add_argument('--images',action='store_true');ap.add_argument('--skip-bounds',action='store_true');a=ap.parse_args();run(a.pdf,a.folder,a.baseline,a.images,a.skip_bounds)
