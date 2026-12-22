#!/usr/bin/env python3
"""Merge exact independently printed chunks and remap all links globally.
The output page numbers are the actual physical sequence, including the cover.
"""
from pathlib import Path
import argparse, collections, hashlib, json, re, sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (NameObject, TextStringObject, DictionaryObject, ArrayObject, FloatObject, NumberObject, NullObject, DecodedStreamObject, Fit)
N=NameObject; A=ArrayObject; F=FloatObject; T=TextStringObject
SENT='https://textbook-navigation.invalid/'

def indexes(structure,pdf_dir):
    counts={};anchors={};offset=0;readers={}
    for group in structure['groups']:
        pdf=pdf_dir/(group+'.pdf');assert pdf.is_file(),pdf
        r=PdfReader(pdf);readers[group]=r;counts[group]=len(r.pages)
        expected=set(structure['anchors'][group]);actual=set(k.lstrip('/') for k in r.named_destinations)
        assert expected==actual,(group,sorted(expected-actual),sorted(actual-expected))
        for key,d in r.named_destinations.items():
            k=key.lstrip('/');assert k not in anchors,k
            pg=r.get_destination_page_number(d);assert pg>=0,(key,pg)
            left=float(d.get('/Left') or 0);top=float(d.get('/Top') or r.pages[pg].mediabox.height)
            anchors[k]={'page':offset+pg,'left':left,'top':top,'group':group}
        offset+=len(r.pages)
    return counts,anchors,readers

def add_numbers_and_footers(writer,anchors):
    # Base-14 font is deliberately used only for the ASCII pagination digits;
    # every medical/body glyph remains in the browser's embedded font streams.
    font=writer._add_object(DictionaryObject({N('/Type'):N('/Font'),N('/Subtype'):N('/Type1'),N('/BaseFont'):N('/Helvetica'),N('/Encoding'):N('/WinAnsiEncoding')}))
    # The browser's page content begins with a persistent CSS-to-PDF matrix.
    # Wrap the complete source page in an isolated graphics state so the
    # additional footer uses the original unscaled PDF user coordinates.
    begin=DecodedStreamObject();begin.set_data(b'q\n');begin_ref=writer._add_object(begin)
    end=DecodedStreamObject();end.set_data(b'Q\n');end_ref=writer._add_object(end)
    toc=anchors['toc'];target=A([writer.pages[toc['page']].indirect_reference,N('/XYZ'),F(toc['left']),F(toc['top']),NullObject()])
    for i,p in enumerate(writer.pages):
        if i==0:continue  # unnumbered title page, physical sequence still starts at 1
        w,h=float(p.mediabox.width),float(p.mediabox.height)
        resources=p['/Resources'];fonts=resources.get('/Font')
        if fonts is None:fonts=DictionaryObject();resources[N('/Font')]=fonts
        else:fonts=fonts.get_object()
        fonts[N('/GlobalPageNumber')]=font
        x=211.2 if w>1000 else 56.7 if w>800 else 53.9
        stream=DecodedStreamObject();stream.set_data(f'q\n0.325 0.412 0.478 rg\nBT /GlobalPageNumber 8.5 Tf 1 0 0 1 {x:.2f} 27.50 Tm ({i+1}) Tj ET\nQ\n'.encode('ascii'));ref=writer._add_object(stream)
        raw=p.raw_get('/Contents') if '/Contents' in p else None
        content=raw.get_object() if raw is not None else None
        if isinstance(content,A):p[N('/Contents')]=A([begin_ref]+list(content)+[end_ref,ref])
        elif raw is not None:p[N('/Contents')]=A([begin_ref,raw,end_ref,ref])
        else:p[N('/Contents')]=ref
        anno=DictionaryObject({N('/Type'):N('/Annot'),N('/Subtype'):N('/Link'),N('/Rect'):A([F(w/2-42),F(12),F(w/2+42),F(45)]),N('/Border'):A([NumberObject(0),NumberObject(0),NumberObject(0)]),N('/Dest'):A(list(target))})
        arr=p.get('/Annots');arr=arr.get_object() if arr else A();p[N('/Annots')]=arr;arr.append(writer._add_object(anno))

def merge(structure,pdf_dir,output,expected_counts=None,calibrate_ecg=False):
    counts,anchors,readers=indexes(structure,pdf_dir)
    if expected_counts is not None:assert counts==expected_counts,(counts,expected_counts)
    writer=PdfWriter();offset=0
    for group in structure['groups']:
        r=readers[group]
        for p in r.pages:writer.add_page(p)
        offset+=len(r.pages)
        print('Imported',group,len(r.pages),'pages, cumulative',offset,flush=True)
    if calibrate_ecg:
        from calibrate_ecg import calibrate_ecg_pages
        first=sum(counts[g] for g in list(structure['groups'])[:list(structure['groups']).index('app_D')])
        calibration=calibrate_ecg_pages(writer,first,counts['app_D'])
        output.with_suffix('.ecg_calibration.json').write_text(json.dumps(calibration,indent=2))
        print('Calibrated',len(calibration),'exact original ECG image placements',flush=True)
    def dest(k):
        a=anchors[k];return A([writer.pages[a['page']].indirect_reference,N('/XYZ'),F(a['left']),F(a['top']),NullObject()])
    for key in sorted(anchors):writer.add_named_destination_array(T(key),dest(key))
    patched=collections.Counter();bad=[]
    for i,p in enumerate(writer.pages):
        for ref in p.get('/Annots',[]):
            a=ref.get_object()
            if a.get('/Subtype')!='/Link':continue
            key=None
            if '/Dest' in a:
                d=a['/Dest'];assert isinstance(d,str),(i,type(d),str(d)[:160]);key=str(d).lstrip('/')
            elif '/A' in a:
                x=a['/A'];uri=str(x.get('/URI',''))
                if uri.startswith(SENT):key=uri[len(SENT):]
                else:
                    assert x.get('/S')=='/URI' and uri.startswith(('https://','http://','mailto:')),(i,x)
                    patched['external']+=1
            if key is not None:
                assert key in anchors,(i,key)
                if '/A' in a:del a[N('/A')]
                a[N('/Dest')]=dest(key);patched['internal']+=1
    parents={}
    for h in structure['headings']:
        key=h['id'];a=anchors[key];level=int(h['level']);par=parents.get(level-1) if level>1 else None
        item=writer.add_outline_item(h['title'],a['page'],parent=par,fit=Fit.xyz(a['left'],a['top'],None),is_open=False if level>1 else True)
        parents[level]=item
        for l in list(parents):
            if l>level:del parents[l]
    add_numbers_and_footers(writer,anchors)
    writer.add_metadata({'/Title':'ספר לימוד לפרמדיקים — Paramedic Textbook','/Subject':'רפואת חירום טרום־אשפוזית — מהדורה לימודית מאוירת','/Creator':'Hebrew textbook publication workflow'})
    writer.root_object[N('/Lang')]=T('he-IL');writer.root_object[N('/PageMode')]=N('/UseOutlines');writer.root_object[N('/PageLayout')]=N('/SinglePage')
    prefs=writer.create_viewer_preferences();prefs[N('/Direction')]=N('/R2L');prefs[N('/DisplayDocTitle')]=__import__('pypdf').generic.BooleanObject(True)
    finaltmp=output.with_suffix('.partial.pdf');writer.write(finaltmp);finaltmp.replace(output)
    out=PdfReader(output);assert len(out.pages)==sum(counts.values()) and len(out.named_destinations)==len(anchors)
    print('Merged',len(out.pages),'pages',len(anchors),'destinations',dict(patched),flush=True)
    report={'pdf':str(output),'sha256':hashlib.sha256(output.read_bytes()).hexdigest(),'pages':len(out.pages),'anchors':len(anchors),'link_counts_before_footer':dict(patched),'chunk_page_counts':counts,'outlines':len(structure['headings']),'footer_links':len(out.pages)-1}
    output.with_suffix('.merge.json').write_text(json.dumps(report,indent=2,ensure_ascii=False));return report

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('structure',type=Path);ap.add_argument('pdf_dir',type=Path);ap.add_argument('--map',type=Path);ap.add_argument('--output',type=Path);ap.add_argument('--counts',type=Path);ap.add_argument('--calibrate-ecg',action='store_true');a=ap.parse_args();structure=json.loads(a.structure.read_text())
    if a.map:
        counts,anchors,_=indexes(structure,a.pdf_dir);a.map.write_text(json.dumps({k:d['page']+1 for k,d in anchors.items()},indent=2));a.map.with_suffix('.counts.json').write_text(json.dumps(counts,indent=2));print('Mapped',len(anchors),'anchors;',sum(counts.values()),'pages. Front',counts['front'])
    if a.output:merge(structure,a.pdf_dir,a.output,json.loads(a.counts.read_text()) if a.counts else None,a.calibrate_ecg)
