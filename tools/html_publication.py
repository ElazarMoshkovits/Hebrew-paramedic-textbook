#!/usr/bin/env python3
"""Convert the exact publication ODT to resumable HTML print chunks.
All visible text comes from the generated ODT. No medical source text changes.
"""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import argparse, json, re, html, hashlib

O='urn:oasis:names:tc:opendocument:xmlns:office:1.0';T='urn:oasis:names:tc:opendocument:xmlns:text:1.0';TB='urn:oasis:names:tc:opendocument:xmlns:table:1.0';ST='urn:oasis:names:tc:opendocument:xmlns:style:1.0';D='urn:oasis:names:tc:opendocument:xmlns:drawing:1.0';S='urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0';X='http://www.w3.org/1999/xlink'
q=lambda n,k:f'{{{n}}}{k}'
esc=lambda s:html.escape(s or '',quote=True)
strip_controls=lambda s:re.sub('[\u200e\u200f\u202a-\u202e\u2066-\u2069]','',s)
STY=q(T,'style-name');BASE=Path(__file__).resolve().parent
CSS='''
@page { size:A4; margin:1.82cm 1.9cm 1.75cm;
 @top-center {content:"ספר לימוד לפרמדיקים";font:8.4pt "Liberation Sans";color:#53697A;border-bottom:0.4pt solid #C5D4DA;vertical-align:bottom;padding-bottom:0.12cm;}
 @bottom-center {content:"תוכן העניינים";font:8.2pt "Liberation Sans";color:#177E89;border-top:0.4pt solid #C5D4DA;vertical-align:top;padding-top:0.12cm;}}
@page cover {size:A4;margin:1.85cm 1.9cm;@top-center{content:none;border:none;}@bottom-center{content:none;border:none;}}
@page wide {size:A4 landscape;margin:1.82cm 2cm 1.75cm;}
@page ecg {size:A3 landscape;margin:1.82cm 7.45cm 1.75cm;}
* {box-sizing:border-box;}
html {font-family:"Liberation Sans","DejaVu Sans",sans-serif;font-size:11pt;color:#162D3D;direction:rtl;text-align:right;}
body {margin:0;line-height:1.27;}
p {margin:0 0 0.12cm;orphans:2;widows:2;}
a {color:#137682;text-decoration:none;overflow-wrap:anywhere;}
a.self {color:inherit;text-decoration:none;overflow-wrap:normal;}
.LTRBody,.TableTextLTR,.TableWideLTR,.TableHeaderLTR,.CodeBlock {direction:ltr;unicode-bidi:embed;text-align:right;}
.CodeBlock {font-family:"DejaVu Sans Mono",monospace;font-size:9.5pt;text-align:left;white-space:pre-wrap;margin:0.02cm 0;}
.List1{margin-right:0.65cm;text-indent:-0.5cm;margin-bottom:0.13cm;}
.List2{margin-right:1.0cm;text-indent:-0.45cm;margin-bottom:0.13cm;}
.List3{margin-right:1.3cm;text-indent:-0.45cm;margin-bottom:0.13cm;}
h1,h2,h3,h4,h5{margin:0.35cm 0 0.18cm;line-height:1.16;break-after:avoid;}
.PartTitle{font-family:"DejaVu Sans",sans-serif;font-weight:bold;color:#12334C;font-size:27pt;margin-top:2.3cm;margin-bottom:0.65cm;break-before:page;}
.PartSubtitle{font-size:14pt;font-weight:bold;color:#177E89;border-bottom:0.8pt solid #177E89;padding-bottom:0.15cm;margin-bottom:0.35cm;}
.PartChapter{font-size:14pt;line-height:1.25;margin-bottom:0.25cm;}
.PartFoot{margin-top:0.8cm;font-size:11pt;}
.ChapterTitle{font-family:"DejaVu Sans",sans-serif;font-size:22pt;color:#12334C;border-bottom:1.1pt solid #177E89;padding-bottom:0.18cm;margin-top:0.50cm;margin-bottom:0.42cm;break-before:page;}
.SectionTitle{font-size:15.5pt;color:#177E89;margin-top:0.48cm;margin-bottom:0.19cm;}
.SubHead{font-size:12.3pt;font-weight:bold;color:#12334C;margin-top:0.30cm;margin-bottom:0.12cm;break-after:avoid;}
.MinorHead{font-size:11.4pt;font-weight:bold;color:#12334C;margin-top:0.22cm;margin-bottom:0.09cm;break-after:avoid;}
.AppendixHeading2{font-size:18pt;color:#12334C;margin-top:0.42cm;margin-bottom:0.18cm;}
.AppendixHeading3{font-size:14pt;color:#177E89;margin-top:0.24cm;margin-bottom:0.12cm;}
.ECGWideTitle,.ECGReturnTitle{font-size:18pt;color:#12334C;break-after:avoid;margin:0.1cm 0;}
.wide-block{page:wide;break-before:page;break-after:page;}
.ecg-wide{page:ecg;break-before:page;break-after:page;}
.LandscapeBreak{font-size:15pt;font-weight:bold;color:#12334C;margin-bottom:0.2cm;}
img {display:block;margin:0 auto;object-fit:contain;max-width:100%;}
figure{break-inside:avoid;margin:0.24cm 0 0.3cm;padding:0;}
.figure-img,.Figure,.FigureExisting{margin:0.05cm auto 0.09cm;text-align:center;}
.ecg-figure{margin-top:0.1cm;margin-bottom:0.2cm;}
.Caption{font-size:9.5pt;color:#53697A;line-height:1.2;margin:0.03cm 0 0.22cm;border-bottom:0.45pt solid #C5D4DA;padding-bottom:0.13cm;}
.Caption a{font-size:9pt;}
table{width:100%;border-collapse:collapse;table-layout:fixed;margin:0.12cm 0 0.22cm;direction:rtl;font-size:9.5pt;}
thead{display:table-header-group;}
tr{break-inside:avoid;}
th,td{border:0.4pt solid #C5D4DA;vertical-align:top;padding:0.10cm 0.12cm;}
th{background:#D9ECEE;font-weight:bold;color:#12334C;}
tr:nth-child(even) td{background-color:#F1F6F7;}
.TableText,.TableWide,.TableHeader,.TableTextLTR,.TableWideLTR,.TableHeaderLTR{margin:0;line-height:1.2;font-size:9.5pt;overflow-wrap:anywhere;orphans:1;widows:1;}
.TableWide,.TableWideLTR{font-size:9.3pt;}
.RowWrite{height:1.4cm;}
.Rule{border-top:0.5pt solid #C5D4DA;height:0.12cm;}
.cover{page:cover;break-after:page;}
.CoverKicker{font-size:18pt;color:#177E89;font-weight:bold;margin-top:2.6cm;border-bottom:2.2pt solid #177E89;padding-bottom:0.25cm;margin-bottom:0.55cm;}
.CoverTitle{font-family:"DejaVu Sans",sans-serif;font-size:43pt;font-weight:bold;line-height:1.1;color:#12334C;margin:0.65cm 0 0.4cm;}
.CoverEn{font-family:"DejaVu Sans",sans-serif;font-size:21pt;color:#177E89;font-weight:bold;direction:ltr;text-align:right;margin-bottom:0.6cm;}
.CoverSub{font-size:15pt;color:#53697A;margin-bottom:1.2cm;}
.CoverStats{font-size:18pt;font-weight:bold;color:#12334C;background:#ECF4F5;padding:0.35cm;margin-bottom:0.65cm;}
.CoverEdition{font-size:18pt;font-weight:bold;color:#12334C;margin:0.8cm 0 0.25cm;}
.CoverDate{font-size:12pt;color:#53697A;margin-bottom:1.2cm;}
.CoverNotice{font-size:10.4pt;color:#53697A;line-height:1.32;margin-bottom:0.35cm;}
.CoverLink{font-size:12pt;font-weight:bold;margin-top:0.35cm;}
.TOCTitle{font-family:"DejaVu Sans",sans-serif;font-size:28pt;color:#12334C;padding-bottom:0.18cm;border-bottom:1.2pt solid #177E89;margin:0.25cm 0 0.45cm;break-before:page;}
.TOCIntro{font-size:10.5pt;color:#53697A;margin-bottom:0.30cm;}
.TOCPart{font-size:13.5pt;font-weight:bold;color:#12334C;margin:0.35cm 0 0.12cm;break-after:avoid;}
.TOCChapter{font-size:11.4pt;font-weight:bold;margin:0.12cm 0.45cm 0.07cm;break-after:avoid;}
.TOCSection{font-size:10.1pt;margin:0.05cm 0.85cm 0.03cm;}
.toc-numbered{display:grid;grid-template-columns:minmax(0,1fr) 3.1em;align-items:baseline;gap:0.25em;break-inside:avoid;line-height:1.16;}
.toc-numbered .page-ref{direction:ltr;text-align:left;white-space:nowrap;font-variant-numeric:tabular-nums;color:#12334C;}
.toc-numbered .entry{border-bottom:0.5pt dotted #AFC3CA;}
'''

class Converter:
 def __init__(self,odt,folder):
  self.odt=Path(odt);self.folder=Path(folder);self.folder.mkdir(parents=True,exist_ok=True);self.imgdir=self.folder/'images';self.imgdir.mkdir(exist_ok=True)
  with ZipFile(self.odt) as z:
   self.tree=ET.fromstring(z.read('content.xml'))
   for k in z.namelist():
    if k.startswith('Pictures/'):
     f=self.imgdir/Path(k).name
     data=z.read(k)
     if not f.exists() or hashlib.sha256(f.read_bytes()).digest()!=hashlib.sha256(data).digest():f.write_bytes(data)
  self.column_widths={}
  for st in self.tree.iter(q(ST,'style')):
   p=st.find(q(ST,'table-column-properties'))
   if p is not None:
    x=p.get(q(ST,'column-width'),'0cm');self.column_widths[st.get(q(ST,'name'))]=float(x.replace('cm',''))
  body=self.tree.find(q(O,'body')).find(q(O,'text'));self.chunks={};cur='front'
  for el in body:
   a=self.anchor(el)
   if el.get(STY)=='PartTitle' and a and re.fullmatch(r'(part_\d+|app_[A-I])',a):cur=a
   self.chunks.setdefault(cur,[]).append(el)
  self.anchors={k:{self.anchor(el) for el in elements if self.anchor(el)} for k,elements in self.chunks.items()};self.heading_records=[]
  for group,els in self.chunks.items():
   for el in els:
    a=self.anchor(el)
    if a and el.tag==q(T,'h'):
     title=strip_controls(''.join(el.itertext()));self.heading_records.append(dict(group=group,id=a,level=int(el.get(q(T,'outline-level'),'1')),title=title))
  self.group=None;self.pages={}
 @staticmethod
 def anchor(el):
  b=el.find(q(T,'bookmark'))
  return b.get(q(T,'name')) if b is not None else None
 def href(self,h):
  if h.startswith('#'):
   id=h[1:];return h if id in self.anchors[self.group] else 'https://textbook-navigation.invalid/'+id
  return h
 def children(self,el):
  out=[esc(el.text)]
  for ch in el:out += [self.inline(ch),esc(ch.tail)]
  return ''.join(out)
 def inline(self,el):
  if el.tag==q(T,'bookmark'):return ''
  if el.tag==q(T,'span'):
   n=el.get(STY,'');x=self.children(el)
   return f'<strong>{x}</strong>' if n=='Bold' else f'<em>{x}</em>' if n=='Emphasis' else f'<span class="{esc(n)}">{x}</span>'
  if el.tag==q(T,'a'):return f'<a href="{esc(self.href(el.get(q(X,"href"),"")))}">{self.children(el)}</a>'
  if el.tag==q(T,'line-break'):return '<br>'
  if el.tag==q(T,'tab'):return '\t'
  if el.tag==q(T,'s'):return ' '*int(el.get(q(T,'c'),'1'))
  if el.tag==q(T,'bookmark-ref'):return esc(str(self.pages.get(el.get(q(T,'ref-name')),'0000')))
  if el.tag==q(D,'frame'):
   im=el.find(q(D,'image'));title=el.find(q(S,'title'));path=(self.imgdir/Path(im.get(q(X,'href'))).name).resolve()
   assert path.is_file(),path
   return f'<img src="{esc(path.as_uri())}" style="width:{esc(el.get(q(S,"width")))};height:{esc(el.get(q(S,"height")))};" alt="{esc(title.text if title is not None else "")}">'
  raise ValueError('Unhandled inline element '+el.tag)
 def paragraph(self,el):
  st=el.get(STY,'Body');a=self.anchor(el);tag='h'+el.get(q(T,'outline-level'),'1') if el.tag==q(T,'h') else 'p';tag=tag if tag in ('p','h1','h2','h3','h4','h5','h6') else 'h3'
  if st.startswith('TOC') and el.find(q(T,'bookmark-ref')) is not None:
   ref=el.find(q(T,'bookmark-ref'));num=self.pages.get(ref.get(q(T,'ref-name')),'0000')
   content=''.join(self.inline(ch) for ch in el if ch.tag==q(T,'a'))
   return f'<div class="{st} toc-numbered"><span class="entry">{content}</span><span class="page-ref">{num}</span></div>'
  content=self.children(el); idattr=f' id="{esc(a)}"' if a else ''
  if a and '<a ' not in content:content=f'<a class="self" href="#{esc(a)}">{content}</a>'
  elif a:
   # Rare anchored rich paragraphs contain an existing link. A visible section marker establishes a PDF destination.
   content=f'<a class="self" href="#{esc(a)}" aria-label="מיקום הכותרת">§</a> '+content
  if st=='CodeBlock':tag='pre'
  return f'<{tag}{idattr} class="{esc(st)}">{content}</{tag}>'
 def table(self,el):
  columns=el.findall(q(TB,'table-column'));widths=[self.column_widths.get(c.get(q(TB,'style-name')),1.0) for c in columns]
  result=['<table><colgroup>'+''.join(f'<col style="width:{100*w/sum(widths):.4f}%">' for w in widths)+'</colgroup>']
  def row(r,heading=False):
   t='th' if heading else 'td';out=[f'<tr class="{esc(r.get(q(TB,"style-name"),""))}">']
   for cell in r:
    assert cell.tag==q(TB,'table-cell'),cell.tag
    out.append('<'+t+'>'+''.join(self.paragraph(p) for p in cell)+'</'+t+'>')
   return ''.join(out)+'</tr>'
  for node in el:
   if node.tag==q(TB,'table-header-rows'):result.append('<thead>'+''.join(row(r,True) for r in node)+'</thead>')
  result.append('<tbody>'+''.join(row(r) for r in el if r.tag==q(TB,'table-row'))+'</tbody></table>')
  return ''.join(result)
 def render_chunk(self,group,pages={}):
  self.group=group;self.pages=pages;els=self.chunks[group];out=[];i=0;cover=False;region=None
  if group=='front':out.append('<section class="cover">');cover=True
  while i<len(els):
   e=els[i];st=e.get(STY,'');a=self.anchor(e)
   if cover and st=='TOCTitle':out.append('</section>');cover=False
   if st=='LandscapeBreak':
    assert region is None
    # Keep consecutive headings immediately preceding a wide table on the
    # landscape page with the table, so a forced page break cannot strand them.
    headings=[]
    while out and re.match(r'<h[2-5]\b',out[-1]):
     headings.insert(0,out.pop())
    out.append('<section class="wide-block">');region='wide'
    if headings:
     out.extend(headings)
     # The print marker repeats the final preceding heading.
     i+=1;continue
   elif st=='PortraitBreak':
    if region:out.append('</section>');region=None
    i+=1;continue
   elif group=='app_D' and st=='AppendixHeading2' and i+1<len(els) and els[i+1].get(STY)=='ECGWideTitle':
    if region:out.append('</section>')
    out.append('<section class="ecg-wide">');region='ecg-first'
   elif st=='ECGWideTitle':
    if region=='ecg-first':region='ecg'
    else:
     if region:out.append('</section>')
     out.append('<section class="ecg-wide">');region='ecg'
   elif st=='ECGReturnTitle' and region:out.append('</section>');region=None
   if st=='Figure':
    assert i+1<len(els) and els[i+1].get(STY)=='Caption',a
    out.append('<figure>'+self.paragraph(e)+self.paragraph(els[i+1])+'</figure>');i+=2;continue
   if st=='FigureExisting':
    assert i+1<len(els);next_e=els[i+1]
    assert next_e.tag==q(T,'p'),(group,i)
    out.append('<figure class="ecg-figure">'+self.paragraph(e)+self.paragraph(next_e)+'</figure>');i+=2;continue
   if e.tag==q(TB,'table'):out.append(self.table(e))
   elif e.tag in (q(T,'h'),q(T,'p')):out.append(self.paragraph(e))
   else:raise ValueError('Top-level unsupported '+e.tag)
   i+=1
  if cover or region:out.append('</section>')
  file=self.folder/f'{group}.html';file.write_text('<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>ספר לימוד לפרמדיקים</title><style>'+CSS+('body{line-height:1.25;} .List1{margin-bottom:0.07cm;} .List2,.List3{margin-bottom:0.08cm;}' if group=='app_C' else '#figure_index ~ .TOCSection {margin-top:0.025cm;margin-bottom:0.015cm;line-height:1.14;}' if group=='front' else '')+'</style></head><body>'+''.join(out)+'</body></html>',encoding='utf-8');return file
 def write(self,only=None,pages={}):
  for group in self.chunks:
   if only and group not in only:continue
   self.render_chunk(group,pages)
  (self.folder/'structure.json').write_text(json.dumps({'groups':list(self.chunks),'anchors':{k:sorted(v) for k,v in self.anchors.items()},'headings':self.heading_records,'odt_sha256':hashlib.sha256(self.odt.read_bytes()).hexdigest()},ensure_ascii=False,indent=2))

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('odt',type=Path);ap.add_argument('folder',type=Path);ap.add_argument('--only',nargs='+');ap.add_argument('--page-map',type=Path);a=ap.parse_args();Converter(a.odt,a.folder).write(a.only,json.loads(a.page_map.read_text()) if a.page_map else {})
