#!/usr/bin/env python3
"""Typeset the frozen Hebrew Markdown manuscript into a PDF-printable ODF package.
ODF is an internal print input only. Source Markdown and reviewed images are not edited.
"""
from pathlib import Path
import argparse, collections, hashlib, html, json, re, zipfile
from markdown_it import MarkdownIt
from PIL import Image

BUILD=Path(__file__).resolve().parent
ROOT=BUILD.parent
TEXT=ROOT/'textbook'
CATALOG=ROOT/'assets'/'illustrations'/'catalog.json'
VERSION=(ROOT/'VERSION').read_text(encoding='utf-8').strip()
RELEASE_MANIFEST=ROOT/'docs'/f'draft-{VERSION}-manifest.json'
MD=MarkdownIt('commonmark', {'html':False}).enable('table')
NS='''xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0" xmlns:draw="urn:oasis:names:tc:opendocument:xmlns:drawing:1.0" xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:meta="urn:oasis:names:tc:opendocument:xmlns:meta:1.0" xmlns:number="urn:oasis:names:tc:opendocument:xmlns:datastyle:1.0" xmlns:svg="urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0" xmlns:manifest="urn:oasis:names:tc:opendocument:xmlns:manifest:1.0"'''
XML='<?xml version="1.0" encoding="UTF-8"?>\n'
A='אבגדהוזחט'
PALETTE={'ink':'#162D3D','navy':'#12334C','teal':'#177E89','slate':'#53697A','rule':'#C5D4DA','light':'#ECF4F5','pale':'#F4F7F9','accent':'#C95743'}
BODY_WIDTH=17.2

def esc(s):return html.escape(str(s),quote=False)
def attr(s):return html.escape(str(s),quote=True)
def tag(name,contents='',**attrs):
    a=''.join(f' {k.replace("__",":").replace("_","-")}="{attr(v)}"' for k,v in attrs.items())
    return f'<{name}{a}>{contents}</{name}>'
def p(s,style='Body'):return f'<text:p text:style-name="{style}">{s}</text:p>'
def link(dest,s):return f'<text:a xlink:type="simple" xlink:href="{attr(dest)}" text:style-name="Link">{s}</text:a>'
def bookmark(name):return f'<text:bookmark text:name="{attr(name)}"/>'
def span(s,style):return f'<text:span text:style-name="{style}">{s}</text:span>'
def num_anchor(s):return 'sec_'+s.replace('.','_')
def figure_anchor(id):return 'fig_'+re.sub(r'[^A-Za-z0-9]+','_',str(id))
def chapter_anchor(n):return f'ch_{int(n):02d}'
def file_anchor(f):return f'part_{int(f.stem.split("_")[1]):02d}' if f.name.startswith('Part_') else f'app_{f.name[9]}'
def has_he(s):return bool(re.search('[\u0590-\u05ff]',s))
def plain(t):return ''.join(x.content if x.type in {'text','code_inline'} else ' ' if x.type in {'softbreak','hardbreak'} else x.content if x.type=='image' else '' for x in (t.children or []))

# UAX #9 directional controls are layout-only. Explicit LTR embedding prevents
# numerical comparators from mirroring and prevents sign, range, unit, exponent,
# and chemical-ion rearrangement in RTL paragraphs. Hebrew syntax remains RTL.
LRE='\u202a'; PDF='\u202c'; LRM='\u200e'; RLI='\u2067'; PDI='\u2069'
HEBREW=r'[\u0590-\u05ff]'
MIXED_FORMULAS=re.compile(r'(?:SBP\s*[<≤]\s*70\s*\+\s*2\s*[×x]\s*גיל(?: בשנים)?|54\s*≤\s*ערך\s*<\s*70\s*mg/dL|RTS\s*=\s*0\.9368\s*×\s*קטגוריית GCS\s*\+\s*0\.7326\s*×\s*קטגוריית SBP\s*\+\s*0\.2908\s*×\s*קטגוריית קצב הנשימה|HR ממוצע\s*=\s*מספר QRS\s*×\s*60\s*/\s*משך הקטע בשניות|mEq\s*=\s*mmol\s*×\s*ערך מוחלט של מטען היון|Glucose Infusion Rate — GIR ב־mg/kg/min\s*=\s*ריכוז גלוקוז ב־mg/mL\s*×\s*קצב mL/kg/h\s*÷\s*60|אחוז אובדן\s*=\s*\(משקל קודם\s*−\s*נוכחי\)\s*/\s*משקל קודם\s*×\s*100)')

# Reviewed additional mixed formulas with Hebrew named operands.
EXACT_MIXED_FORMULAS = ('70 + (2 × גיל בשנים)', '70 + 2 × גיל בשנים', 'GIR במ״ג/ק״ג/דקה = ריכוז באחוזים × קצב במ״ל/ק״ג/שעה ÷ 6', 'mL/h = נפח mL ÷ זמן h', 'drops/min = נפח mL × מקדם סט drops/mL ÷ זמן min', 'mcg/h ÷ ריכוז סופי (mcg/mL) = קצב משאבה ב־mL/h', 'יעד עירוי (mcg/kg/min) × משקל (kg) = mcg/min', 'מנה כוללת (mg) = מינון (mg/kg) × משקל (kg)', 'נפח שיש לשאוב (mL) = המנה שנקבעה (mg) ÷ הריכוז (mg/mL)', 'ריכוז סופי (mg/mL) = כמות החומר הכוללת (mg) ÷ נפח סופי (mL)', 'נפח זמין (L) ≈ קיבולת מים של המכל (L) × הפרש בין הלחץ הנמדד לבין לחץ העתודה (bar)', 'זמן משוער (min) = נפח זמין (L) ÷ צריכה (L/min)', 'נפח נדרש (mL) = מנה נדרשת (mg) / ריכוז זמין (mg/mL)', 'תפוקת הלב (Cardiac Output — CO) = קצב הלב (Heart Rate — HR) × נפח פעימה (Stroke Volume — SV)', '4 mL × משקל בק״ג × אחוז TBSA', 'מנה (mg) = מנה ליחידת משקל (mg/kg) × משקל (kg)', 'נפח (mL) = מנה (mg) ÷ ריכוז (mg/mL)', 'נפח (mL) = mL/kg × משקל מתאים (kg)', '2.5 × 18 = כ־45 mg/dL', '1.34×14×0.98 = כ־18.4 mL O₂/dL', '1.34×7×0.98 = כ־9.2 mL O₂/dL')
MIXED_FORMULAS = re.compile(MIXED_FORMULAS.pattern + "|" + "|".join(re.escape(x) for x in sorted(EXACT_MIXED_FORMULAS, key=len, reverse=True)))

def protect_ltr(s,table=False):
    # Preserve source punctuation exactly. Keep short quantitative expressions
    # together on a line while still allowing normal wrapping of long English.
    if re.search(r'\d',s) and len(s)<= (18 if table else 38) and not has_he(s):
        if re.search(r'(?:[≥≤<>±≈=+−×÷^/%°]|\d\s+[A-Za-zμµ])',s):s=s.replace(' ','\u00a0')
    unit=r'(?:mcg|μg|µg|mg|mL|mmol|mEq|mOsm|mmHg|cmH[₂2]O|cm|mm|ms|kg|g|L|J|V|mV|kPa|IU|U|s|min|h|bpm|°C|°F|%)'
    s=re.sub(r'(?<=\d)[ \t]+(?='+unit+r'(?![A-Za-z]))','\u00a0',s)
    s=re.sub(r'(?<=[≥≤<>±≈])[ \t]+(?=[+−-]?\d)','\u00a0',s)
    # Prevent the browser from splitting a quantitative range or a short
    # fraction at its internal dash/slash. A wrap at an en dash inside an
    # embedded LTR run makes the second endpoint appear at the opposite end
    # of the next Hebrew line. WORD JOINER is invisible and does not alter
    # the source expression or its directional class.
    s=re.sub(r'(?<=[\d%])([−–—‑/-])(?=\d)',lambda m:'\u2060'+m[0]+'\u2060',s)
    return LRE+LRM+s+LRM+PDF

def protect_formula(s):
    # Each Hebrew operand retains its own RTL word order inside the complete
    # LTR mathematical expression, so the operator/operand order is explicit.
    inner=re.sub(r'[\u0590-\u05ff]+(?:[ /\u00a0]+[\u0590-\u05ff]+)*',lambda m:RLI+m[0]+PDI,s)
    return LRE+LRM+inner+LRM+PDF

def bidi_plain(s,table=False):
    def segment(m):
        raw=m[0];left=0;right=len(raw)
        # Edge punctuation belongs to the surrounding RTL sentence unless it
        # is part of a balanced parenthesis or scientific expression.
        while left<right and raw[left] in ' \t\n\r,;:!?':left+=1
        while right>left and raw[right-1] in ' \t\n\r,.;:!?':right-=1
        if left<right and raw[left]=='.' and (left+1>=right or not raw[left+1].isdigit()):left+=1
        core=raw[left:right]
        # Do not force a Hebrew prefix's ASCII hyphen into a negative sign.
        if core.startswith('-') and m.start()+left>0 and re.match(HEBREW,s[m.start()+left-1]):
            left+=1;core=raw[left:right]
        # A terminal math operator separated by whitespace and followed by a
        # Hebrew phrase belongs to the RTL formula, not the preceding unit.
        if m.end()<len(s) and re.match(HEBREW,s[m.end()]):
            tail=re.search(r'\s+[=×÷<>≤≥≈±+−*/-]$',core)
            if tail:right=left+tail.start();core=raw[left:right]
        # Leave unmatched parens with the surrounding Hebrew clause.
        while core.startswith('(') and core.count('(')>core.count(')'):
            left+=1;core=raw[left:right]
        while core.endswith(')') and core.count(')')>core.count('('):
            right-=1;core=raw[left:right]
        while core.startswith('[') and core.count('[')>core.count(']'):
            left+=1;core=raw[left:right]
        while core.endswith(']') and core.count(']')>core.count('['):
            right-=1;core=raw[left:right]
        if not core or not re.search(r'[A-Za-z0-9\u0370-\u03ff\u00b2\u00b3\u2080-\u209fμµ]',core):return raw
        return raw[:left]+protect_ltr(core,table)+raw[right:]
    return re.sub(r'[^\u0590-\u05ff\u202a-\u202e\u2066-\u2069]+',segment,s)

def bidi_text(s,table=False):
    # Supersede legacy Markdown directional marks with the PDF-specific runs.
    s=s.replace('\u200e','').replace('\u200f','')
    out=[];start=0
    for m in MIXED_FORMULAS.finditer(s):
        out.append(bidi_plain(s[start:m.start()],table));out.append(protect_formula(m[0]));start=m.end()
    out.append(bidi_plain(s[start:],table))
    # Hebrew clinical units are in the surrounding RTL run, while their value
    # is often in an embedded LTR run. Keep the value and unit together across
    # that bidi boundary; otherwise the unit can appear at the far right of the
    # following Hebrew line. Match established units, including compounds.
    unit=r'(?:מק[״"]ג|מ[״"]ג|ק[״"]ג|מ[״"]ל|ממ[״"]כ|מ[״"]מ(?:\s+כספית)?|ס[״"]מ|מיקרוגרם(?:ים)?|מיליגרם(?:ים)?|מיליליטר(?:ים)?|גרם(?:ים)?|ליטר(?:ים)?|שני(?:ות|יה)|דק(?:ות|ה)|שע(?:ות|ה)|שנים|חודשים|פעימות(?:\s+בדקה)?|נשימות(?:\s+בדקה)?|מעלות)'
    compound=unit+r'(?:\s*/\s*(?:'+unit+r'|דקה|שעה))*'
    def join_unit(match):
        value,units=match[1],match[2]
        units=re.sub(r'[ \t]+','\u00a0',units)
        units=units.replace('/','\u2060/\u2060')
        return value+'\u2060\u00a0\u2060'+units
    return re.sub(r'([0-9](?:[\u200e\u202c\u2069])*)[ \t\u00a0]+('+compound+r')(?![\w])',join_unit,''.join(out))

def parse_files(files):
    output={}
    for f in files:
        tokens=MD.parse(f.read_text(encoding='utf-8'))
        entries=[]; current=None; fanchor=file_anchor(f)
        for i,t in enumerate(tokens):
            if t.type!='heading_open':continue
            title=plain(tokens[i+1]);lvl=int(t.tag[1]);anchor=None;chap=None;sec=None
            if lvl==1:anchor=fanchor
            elif f.name.startswith('Part_') and lvl==2:
                m=re.match(r'פרק\s+(\d+)\b',title)
                if m:chap=int(m[1]);current=chap;anchor=chapter_anchor(chap)
            elif f.name.startswith('Part_') and lvl==3:
                m=re.match(r'(\d+\.\d+)\b',title)
                if m:sec=m[1];anchor=num_anchor(sec)
            elif f.name.startswith('Appendix_') and lvl<=3:
                anchor=f'{fanchor}_h{i}'
            if anchor:entries.append(dict(i=i,level=lvl,title=title,anchor=anchor,chapter=current,section=sec))
        output[f]=(tokens,entries)
    return output

class Book:
    def __init__(self,files,figures,mode,edition='מהדורה לימודית מאוירת'):
        self.files=files;self.parsed=parse_files(files);self.mode=mode;self.edition=edition;self.assets={};self.figures=collections.defaultdict(list);self.inserted=[];self.fig_records=[];self.link_counts=collections.Counter();self.table_count=0;self.styles=automatic_cell_styles();self.headings=[];self.body=[];self.appendix_letter={A[i]:f'app_{chr(65+i)}' for i in range(9)}
        self.part_targets={f.name:file_anchor(f) for f in files};self.targets={'toc'}|{e['anchor'] for _,es in self.parsed.values() for e in es};self.image_count=0
        self.cur_file=None;self.section=None;self.chapter=None;self.figure_mode=figures;self.in_table=False;self.ecg_wide=False;self.last_heading=''
        for rec in figures:
            section=rec['section'];
            if section is None:section=''
            section=str(section)
            if not re.fullmatch(r'\d+\.\d+',section) or num_anchor(section) not in self.targets:
                choices=[e['section'] for _,es in self.parsed.values() for e in es if e['section'] and int(e['section'].split('.')[0])==int(rec['chapter'])]
                if choices:section=choices[0]
                else:continue
            self.figures[section].append(rec)
        self.figure_total=sum(map(len,self.figures.values()))
    def inline_text(self,s,autolink=True):
        # Link only explicitly named cross-references; preserve source wording exactly.
        if not autolink:return esc(bidi_text(s,self.in_table))
        pattern=r'https?://[^\s<>]+|(?<![\w])(?:פרק(?:ים)?\s+\d{1,2}(?:[–-]\d{1,2})?|סעיף\s+\d{1,2}\.\d{1,2}|§\s*\d{1,2}\.\d{1,2}|נספח\s+[אבגדהוזחט])(?![\w])'
        buff=[];end=0
        for m in re.finditer(pattern,s):
            buff.append(esc(bidi_text(s[end:m.start()],self.in_table))); hit=m.group();target=None
            if hit.startswith(('http://','https://')):
                url=hit.rstrip('.,;:)]}׳״');suffix=hit[len(url):]
                buff.append(link(url,esc(protect_ltr(url)))+esc(suffix));self.link_counts['external']+=1;end=m.end();continue
            if hit.startswith('פרק'):target=chapter_anchor(re.search(r'\d+',hit)[0])
            elif hit.startswith('נספח'):target=self.appendix_letter.get(hit[-1])
            else:target=num_anchor(re.search(r'\d+\.\d+',hit)[0])
            if target in self.targets:
                buff.append(link('#'+target,esc(bidi_text(hit,self.in_table))));self.link_counts['crossref']+=1
            else:buff.append(esc(bidi_text(hit,self.in_table)))
            end=m.end()
        buff.append(esc(bidi_text(s[end:],self.in_table)));return ''.join(buff)
    def inline(self,token,autolink=True,allow_images=True):
        out=[];linked=False
        for t in token.children or []:
            k=t.type
            if k=='text':out.append(self.inline_text(t.content,autolink and not linked))
            elif k=='softbreak':out.append(' ')
            elif k=='hardbreak':out.append('<text:line-break/>')
            elif k=='strong_open':out.append('<text:span text:style-name="Bold">')
            elif k=='strong_close':out.append('</text:span>')
            elif k=='em_open':out.append('<text:span text:style-name="Emphasis">')
            elif k=='em_close':out.append('</text:span>')
            elif k=='code_inline':out.append(span(esc(bidi_text(t.content,self.in_table)),'CodeChar'))
            elif k=='link_open':
                href=t.attrGet('href');linked=True
                if href and not href.startswith(('https://','http://','mailto:','#')):
                    name=Path(href.split('#')[0]).name
                    if name in self.part_targets:href='#'+self.part_targets[name]
                out.append(f'<text:a xlink:type="simple" xlink:href="{attr(href)}" text:style-name="Link">');self.link_counts['markdown']+=1
            elif k=='link_close':out.append('</text:a>');linked=False
            elif k=='image' and allow_images:
                path=(self.cur_file.parent/t.attrGet('src')).resolve()
                if path.parent.name=='ecg_atlas':
                    with Image.open(path) as im:w,h=im.size
                    out.append(self.frame(path,t.content,maxwidth=w/80,maxheight=h/80))
                else:out.append(self.frame(path,t.content,maxwidth=BODY_WIDTH,maxheight=12.0))
                self.image_count+=1
            else:out.append(esc(t.content))
        return ''.join(out)
    def frame(self,path,description,maxwidth=BODY_WIDTH,maxheight=13):
        path=Path(path);assert path.is_file(),path
        with Image.open(path) as im:w,h=im.size
        width=min(maxwidth,maxheight*w/h);height=width*h/w
        digest=hashlib.sha256(path.read_bytes()).hexdigest()[:22];asset=f'Pictures/{digest}{path.suffix.lower()}';self.assets[asset]=path
        return f'<draw:frame draw:style-name="ImageFrame" draw:name="Image{len(self.assets)}" text:anchor-type="as-char" svg:width="{width:.3f}cm" svg:height="{height:.3f}cm" draw:z-index="0"><svg:title>{esc(description)}</svg:title><draw:image xlink:href="{asset}" xlink:type="simple" xlink:show="embed" xlink:actuate="onLoad"/></draw:frame>'
    def insert_figures(self):
        if self.section is None:return
        for rec in self.figures.get(self.section,[]):
            title=rec['title_he'];en=rec['title_en'];label='איור '+rec['id']+' — '+title+' ('+en+')'
            self.body.append(p(bookmark(figure_anchor(rec['id']))+self.frame(rec['_path'],label,maxwidth=BODY_WIDTH,maxheight=14.2),'Figure'))
            caption_text=rec.get('caption_he','')
            section_target='#'+num_anchor(self.section)
            # When the authored caption already identifies its own section,
            # make that reference clickable and avoid repeating the locator.
            existing_ref=re.search(r'(?<![\w])(?:[במל])?סעיף\s+'+re.escape(self.section)+r'(?!\d|\.\d)',caption_text)
            if existing_ref:
                body=esc(bidi_text(caption_text[:existing_ref.start()]))
                body+=link(section_target,esc(bidi_text(existing_ref.group())))
                body+=esc(bidi_text(caption_text[existing_ref.end():]))+' איור לימודי.'
            else:
                body=esc(bidi_text(caption_text))+' '+esc('איור לימודי; ראו ')+link(section_target,esc('סעיף '+self.section))+'.'
            caption=span(esc(bidi_text(label)),'Bold')+'<text:line-break/>'+body
            if rec.get('source_records'):
                caption+='<text:line-break/>'+esc('מקור ורישיון: ')
                credits=[]
                for src in rec['source_records']:
                    credit=src['author']+' — '+src['title']
                    attribution=src.get('required_attribution')
                    if attribution and attribution not in credit:credit+=' · '+attribution
                    credits.append(link(src['source_page'],esc(bidi_text(credit)))+' · '+link(src['license_url'],esc(bidi_text(src['license']))))
                adaptation='עיבוד: שינוי גודל, שילוב עם הסכמה הלימודית ותוספת תוויות לפי הצורך.' if rec['review_action']=='supplement' else 'עיבוד: התאמת גודל ועיצוב מחדש של האיור כיחידת לימוד דו־לשונית.'
                caption+='; '.join(credits)+'. '+esc(adaptation)
            self.body.append(p(caption,'Caption'));self.inserted.append(rec['id']);self.fig_records.append({'id':rec['id'],'section':self.section,'path':str(rec['_path'])})
        self.section=None
    def heading(self,entry,token,level):
        title=self.inline(token,False);label=plain(token);self.last_heading=label
        if entry:
            self.insert_figures()
            if entry['section']:
                self.section=entry['section']
            if entry['chapter'] and level==2:self.chapter=entry['chapter']
            self.headings.append(entry)
            if level==1:
                self.body.append(f'<text:h text:style-name="PartTitle" text:outline-level="1">{bookmark(entry["anchor"])}{title}</text:h>')
                if self.cur_file.name.startswith('Appendix_D_'):
                    self.body.append(p(esc(bidi_text('הערת הדפסה: קנה המידה של אטלס האק״ג נשמר ב־100% בהדפסה ללא התאמה לגודל הדף. ששת הלוחות D25–D30 מופיעים בעמודי רוחב בגודל A3. בעת הגדלה או הקטנה של התמונה יש למדוד באמצעות משבצות הרשת ופעימת הכיול, משום שמידתן הפיזית משתנה.')),'TOCIntro'))
                if self.cur_file.name.startswith('Part_'):
                    self.body.append(p('הפרקים בחלק זה','PartSubtitle'))
                    for e in self.parsed[self.cur_file][1]:
                        if e['level']==2:self.body.append(p(link('#'+e['anchor'],esc(bidi_text(e['title']))),'PartChapter'))
                    self.body.append(p(link('#toc','חזרה לתוכן העניינים המלא'),'PartFoot'))
                return
            if self.cur_file.name.startswith('Part_'):
                st='ChapterTitle' if level==2 else 'SectionTitle'
            else:
                st='AppendixHeading2' if level==2 else 'AppendixHeading3'
                if self.cur_file.name.startswith('Appendix_D_'):
                    if re.fullmatch(r'D(?:2[5-9]|30)',label):st='ECGWideTitle';self.ecg_wide=True
                    elif level==2 and self.ecg_wide:st='ECGReturnTitle';self.ecg_wide=False
            self.body.append(f'<text:h text:style-name="{st}" text:outline-level="{level}">{bookmark(entry["anchor"])}{title}</text:h>')
        else:
            st='SubHead' if level<=4 else 'MinorHead';self.body.append(p(title,st))
    def table(self,tokens,idx):
        rows=[];row=[];is_header=False;j=idx+1
        while tokens[j].type!='table_close':
            t=tokens[j];k=t.type
            if k=='tr_open':row=[]
            elif k in ('th_open','td_open'):
                token=tokens[j+1];row.append((token,k=='th_open'))
            elif k=='tr_close':rows.append(row)
            j+=1
        cols=len(rows[0]);self.table_count+=1;n=self.table_count
        # The widest forms retain all columns and their empty writable cells, on a landscape page.
        wide=cols>=7
        if wide:self.body.append(p(esc(self.last_heading),'LandscapeBreak'))
        total=25.7 if wide else BODY_WIDTH
        lens=[]
        for col in range(cols):
            values=[len(plain(row[col][0])) if col<len(row) else 0 for row in rows]
            values=sorted(values);q=values[min(len(values)-1,int(len(values)*.72))];lens.append(max(9,min(120,q))**.58)
        base=1.05 if wide else 1.5
        widths=[base+(total-base*cols)*v/sum(lens) for v in lens]
        ts=f'Tbl{n}';self.styles.append(f'<style:style style:name="{ts}" style:family="table"><style:table-properties style:width="{total:.3f}cm" table:align="center" style:writing-mode="rl-tb" fo:margin-top="0.15cm" fo:margin-bottom="0.24cm"/></style:style>')
        col_styles=[]
        for k,w in enumerate(widths):
            cs=f'{ts}C{k}';self.styles.append(f'<style:style style:name="{cs}" style:family="table-column"><style:table-column-properties style:column-width="{w:.3f}cm"/></style:style>');col_styles.append(f'<table:table-column table:style-name="{cs}"/>')
        body=[f'<table:table table:name="{ts}" table:style-name="{ts}">'+''.join(col_styles)];self.in_table=True
        for r,row in enumerate(rows):
            if r==0:body.append('<table:table-header-rows>')
            elif r==1:body.append('</table:table-header-rows>')
            blank=wide and r>0 and all(re.fullmatch(r'[\s_]*',plain(tok)) for tok,_ in row)
            body.append('<table:table-row table:style-name="'+('RowWrite' if blank else 'RowKeep')+'">')
            for token,head in row:
                cell='CellHeader' if head else ('CellEven' if r%2==0 else 'CellOdd')
                sty='TableHeader' if head else ('TableWide' if wide else 'TableText')
                if not has_he(plain(token)) and plain(token).strip():sty+='LTR'
                body.append(f'<table:table-cell table:style-name="{cell}" office:value-type="string">{p(self.inline(token),sty)}</table:table-cell>')
            body.append('</table:table-row>')
        if len(rows)==1:body.append('</table:table-header-rows>')
        body.append('</table:table>');self.body.append(''.join(body));self.in_table=False
        if wide:self.body.append(p('','PortraitBreak'))
        return j+1
    def render_file(self,file):
        self.cur_file=file;self.chapter=None;self.section=None
        tokens,entries=self.parsed[file];by_i={e['i']:e for e in entries};stack=[];i=0;item_prefix=None
        while i<len(tokens):
            t=tokens[i];k=t.type
            if k=='heading_open':
                self.heading(by_i.get(i),tokens[i+1],int(t.tag[1]));i+=3;continue
            if k=='table_open':i=self.table(tokens,i);continue
            if k in ('bullet_list_open','ordered_list_open'):
                stack.append({'ordered':k.startswith('ordered'),'number':int(t.attrGet('start') or 1)});i+=1;continue
            if k in ('bullet_list_close','ordered_list_close'):stack.pop();i+=1;continue
            if k=='list_item_open':
                info=stack[-1];item_prefix=(str(info['number'])+'.' if info['ordered'] else '•')+' ';info['number']+=1;i+=1;continue
            if k=='list_item_close':item_prefix=None;i+=1;continue
            if k=='paragraph_open':
                tok=tokens[i+1];img_only=bool(tok.children and len(tok.children)==1 and tok.children[0].type=='image')
                style='FigureExisting' if img_only else 'List'+str(min(3,len(stack))) if stack else 'Body'
                if not img_only and not stack and not has_he(plain(tok)) and plain(tok).strip():style='LTRBody'
                prefix=esc(item_prefix or '');item_prefix=None
                self.body.append(p(prefix+self.inline(tok),style));i+=3;continue
            if k=='fence':
                for line in t.content.rstrip('\n').split('\n'):
                    s=re.sub(r' +',lambda m:f'<text:s text:c="{len(m[0])}"/>',esc(line));self.body.append(p(s,'CodeBlock'))
                i+=1;continue
            if k in ('hr',):self.body.append(p('','Rule'));i+=1;continue
            # markdown parser inventory must be explicit to catch unintended data loss
            raise ValueError((file.name,i,k,t.content[:80]))
        self.insert_figures()
    def cover_and_toc(self):
        self.body.extend([p('רפואת חירום טרום־אשפוזית','CoverKicker'),p('ספר לימוד לפרמדיקים','CoverTitle'),p('PARAMEDIC TEXTBOOK','CoverEn'),p('מדעי היסוד • הערכת מטופל • טיפול מתקדם • קבלת החלטות קלינית','CoverSub'),p('11 חלקים  |  62 פרקים  |  9 נספחים','CoverStats'),p(esc(bidi_text(self.edition)),'CoverEdition'),p('דצמבר 2026','CoverDate'),p('הספר מיועד להכשרה וללמידה. היישום הישראלי מוצג על בסיס '+link('https://www.mdais.org/media/5033/als-2024.pdf',esc(bidi_text('פרוטוקולי ALS בישראל, מהדורת הייחוס מאפריל 2024')))+'. זו מהדורה לימודית עצמאית. השימוש הקליני כפוף לנוהל התקף במסגרת השירות, להרשאה ולפיקוח רפואי; נדרש אימות מקצועי אנושי של התוכן והמיומנויות.','CoverNotice'),p('התוכן והאיורים המקוריים ברישיון '+link('https://creativecommons.org/licenses/by-sa/4.0/',esc(bidi_text('CC BY-SA 4.0')))+'. המקורות החיצוניים נשמרים ברישיונותיהם. '+link('https://github.com/ElazarMoshkovits/Hebrew-paramedic-textbook','מקור הספר וגרסאותיו')+'.','CoverNotice'),p(link('#toc','מעבר לתוכן העניינים'),'CoverLink')])
        self.body.append(f'<text:h text:style-name="TOCTitle" text:outline-level="1">{bookmark("toc")}תוכן העניינים</text:h>')
        self.body.append(p('לחצו על שם החלק, הפרק או הסעיף כדי לעבור ישירות לתוכן. ניתן להשתמש גם בסימניות במסמך.','TOCIntro'))
        for f,(_,entries) in self.parsed.items():
            for e in entries:
                if e['level']<=3 and (f.name.startswith('Part_') or e['level']==1):
                    style={1:'TOCPart',2:'TOCChapter',3:'TOCSection'}[e['level']]
                    txt=link('#'+e['anchor'],esc(bidi_text(e['title'])))+'<text:tab/>'+f'<text:bookmark-ref text:reference-format="page" text:ref-name="{e["anchor"]}">0000</text:bookmark-ref>'
                    self.body.append(p(txt,style))
        self.body.append(p('הנספחים כוללים מילון דו־לשוני, ערכי ייחוס, חישובים, אטלס אק״ג, תרופות, טפסים, מיומנויות, מטרות למידה ומפתח מקורות.','TOCIntro'))
        if self.figure_total:
            self.body.append(p(link('#figure_index','מפתח האיורים והתרשימים'),'TOCPart'))
            self.body.append(f'<text:h text:style-name="TOCTitle" text:outline-level="1">{bookmark("figure_index")}מפתח האיורים והתרשימים</text:h>')
            self.body.append(p('האיורים משולבים בפרקים המתאימים. לחצו על שם האיור כדי לעבור אליו. קרדיט ורישיון למקורות חיצוניים מופיעים לצד האיור.','TOCIntro'))
            for section,recs in sorted(self.figures.items(),key=lambda item:tuple(map(int,item[0].split('.')))):
                for r in recs:
                    anchor=figure_anchor(r['id']);txt=link('#'+anchor,esc(bidi_text(f'{r["id"]} — {r["title_he"]} ({r["title_en"]})')))+'<text:tab/>'+f'<text:bookmark-ref text:reference-format="page" text:ref-name="{anchor}">0000</text:bookmark-ref>'
                    self.body.append(p(txt,'TOCSection'))
            for f,(_,es) in self.parsed.items():
                if f.name.startswith('Appendix_D_'):
                    self.body.append(p(link('#'+file_anchor(f),'נספח ד — אטלס אק״ג ותרשימי תרגול מקוריים'),'TOCPart'))
                    for e in es:
                        if re.fullmatch(r'D\d{2}',e['title']):
                            self.body.append(p(link('#'+e['anchor'],esc(bidi_text(e['title'])))+'<text:tab/>'+f'<text:bookmark-ref text:reference-format="page" text:ref-name="{e["anchor"]}">0000</text:bookmark-ref>','TOCSection'))
    def write(self,dest):
        self.cover_and_toc()
        for f in self.files:self.render_file(f)
        # Every selected illustration has its own in-flow caption, plus the original atlas images.
        content=XML+f'<office:document-content {NS} office:version="1.3"><office:font-face-decls>{font_decls()}</office:font-face-decls><office:automatic-styles>'+''.join(self.styles)+'</office:automatic-styles><office:body><office:text>'+''.join(self.body)+'</office:text></office:body></office:document-content>'
        style=XML+f'<office:document-styles {NS} office:version="1.3"><office:font-face-decls>{font_decls()}</office:font-face-decls>{style_defs()}</office:document-styles>'
        meta=XML+f'<office:document-meta {NS} office:version="1.3"><office:meta><dc:title>ספר לימוד לפרמדיקים — Paramedic Textbook</dc:title><dc:subject>רפואת חירום טרום־אשפוזית</dc:subject><dc:language>he-IL</dc:language><dc:description>מהדורה לימודית מאוירת, דצמבר 2026</dc:description></office:meta></office:document-meta>'
        package=XML+f'<manifest:manifest {NS} manifest:version="1.3"><manifest:file-entry manifest:full-path="/" manifest:media-type="application/vnd.oasis.opendocument.text"/>' + ''.join(f'<manifest:file-entry manifest:full-path="{k}" manifest:media-type="text/xml"/>' for k in ('content.xml','styles.xml','meta.xml'))+''.join(f'<manifest:file-entry manifest:full-path="{k}" manifest:media-type="image/png"/>' for k in self.assets)+'</manifest:manifest>'
        with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            z.writestr('mimetype','application/vnd.oasis.opendocument.text',compress_type=zipfile.ZIP_STORED)
            z.writestr('content.xml',content);z.writestr('styles.xml',style);z.writestr('meta.xml',meta);z.writestr('META-INF/manifest.xml',package)
            for name,path in self.assets.items():z.write(path,name)
        stats=dict(files=[x.name for x in self.files],headings=len(self.headings),tables=self.table_count,original_atlas_images=self.image_count,new_figures=len(self.inserted),images_unique=len(self.assets),links=dict(self.link_counts),figure_records=self.fig_records,omitted_figure_ids=sorted({r['id'] for v in self.figures.values() for r in v}-set(self.inserted)),source_sha256={x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in self.files})
        dest.with_suffix('.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in stats.items() if k not in ('figure_records','source_sha256')},ensure_ascii=False),flush=True)

def font_decls():
    return ''.join(f'<style:font-face style:name="{n}" svg:font-family="{f}" style:font-family-generic="swiss" style:font-pitch="variable"/>' for n,f in [('BodyFont','Liberation Sans'),('Mono','DejaVu Sans Mono'),('Display','DejaVu Sans')])
def automatic_cell_styles():
    styles=[]
    for name,color in [('CellHeader','#D9ECEE'),('CellOdd','#FFFFFF'),('CellEven','#F1F6F7')]:
        styles.append(f'<style:style style:name="{name}" style:family="table-cell"><style:table-cell-properties fo:background-color="{color}" fo:padding-top="0.11cm" fo:padding-bottom="0.11cm" fo:padding-left="0.13cm" fo:padding-right="0.13cm" fo:border="0.35pt solid #C5D4DA" style:vertical-align="top" style:writing-mode="rl-tb"/></style:style>')
    styles.append('<style:style style:name="RowKeep" style:family="table-row"><style:table-row-properties fo:keep-together="always"/></style:style>')
    styles.append('<style:style style:name="RowWrite" style:family="table-row"><style:table-row-properties style:min-row-height="1.45cm" fo:keep-together="always"/></style:style>')
    styles.append('<style:style style:name="ImageFrame" style:family="graphic"><style:graphic-properties style:vertical-pos="top" style:vertical-rel="baseline" fo:margin="0cm" style:wrap="none" draw:stroke="none"/></style:style>')
    return styles

def style_defs():
    styles=[]
    def para(name,props='',font='',parent='Body',master='',outline=''):
        tabs=f'<style:tab-stops><style:tab-stop style:position="{17.05 if name=="TOCPart" else 16.7 if name=="TOCChapter" else 16.25}cm" style:type="right" style:leader-style="dotted" style:leader-text="."/></style:tab-stops>' if name in ('TOCPart','TOCChapter','TOCSection') else ''
        styles.append(f'<style:style style:name="{name}" style:display-name="{name}" style:family="paragraph"'+(f' style:parent-style-name="{parent}"' if parent else '')+(f' style:master-page-name="{master}"' if master else '')+(f' style:default-outline-level="{outline}"' if outline else '')+f'><style:paragraph-properties {props}>{tabs}</style:paragraph-properties><style:text-properties {font}/></style:style>')
    def size(n,color=None,bold=False,face='BodyFont'):
        return f'style:font-name="{face}" style:font-name-complex="{face}" fo:font-size="{n}pt" style:font-size-complex="{n}pt"'+(f' fo:color="{color}"' if color else '')+(' fo:font-weight="bold" style:font-weight-complex="bold"' if bold else '')
    body_fmt='style:writing-mode="rl-tb" fo:text-align="start" fo:margin-top="0cm" fo:margin-bottom="0.15cm" fo:line-height="128%" fo:widows="2" fo:orphans="2"'
    para('Body',body_fmt,size(11.0,PALETTE['ink']),parent='')
    para('LTRBody','style:writing-mode="lr-tb" fo:text-align="start"',size(10.5))
    for n in range(1,4):para('List'+str(n),f'fo:margin-right="{0.38*n:.2f}cm" fo:text-indent="-0.30cm" fo:margin-bottom="0.08cm" fo:line-height="123%"',size(10.95))
    para('PartTitle','fo:margin-top="3.0cm" fo:margin-bottom="0.65cm" fo:line-height="118%" fo:keep-with-next="always" fo:break-before="page"',size(28,PALETTE['navy'],True,'Display'),master='Standard',outline='1')
    para('PartSubtitle','fo:margin-top="0.25cm" fo:margin-bottom="0.40cm" fo:border-bottom="0.8pt solid #177E89" fo:padding-bottom="0.15cm"',size(14,PALETTE['teal'],True))
    para('PartChapter','fo:margin-bottom="0.3cm"',size(15,PALETTE['navy']))
    para('PartFoot','fo:margin-top="0.8cm"',size(11))
    para('ChapterTitle','fo:break-before="page" fo:margin-top="0.50cm" fo:margin-bottom="0.42cm" fo:line-height="118%" fo:keep-with-next="always" fo:border-bottom="1.1pt solid #177E89" fo:padding-bottom="0.18cm"',size(23,PALETTE['navy'],True,'Display'),outline='2')
    para('SectionTitle','fo:margin-top="0.52cm" fo:margin-bottom="0.21cm" fo:keep-with-next="always" fo:line-height="119%"',size(15.5,PALETTE['teal'],True),outline='3')
    para('SubHead','fo:margin-top="0.31cm" fo:margin-bottom="0.12cm" fo:keep-with-next="always" fo:line-height="114%"',size(12.3,PALETTE['navy'],True))
    para('MinorHead','fo:margin-top="0.25cm" fo:margin-bottom="0.09cm" fo:keep-with-next="always"',size(11.4,PALETTE['navy'],True))
    para('AppendixHeading2','fo:margin-top="0.48cm" fo:margin-bottom="0.19cm" fo:keep-with-next="always"',size(18,PALETTE['navy'],True),outline='2')
    para('AppendixHeading3','fo:margin-top="0.26cm" fo:margin-bottom="0.12cm" fo:keep-with-next="always"',size(14,PALETTE['teal'],True),outline='3')
    para('ECGWideTitle','fo:break-before="page" fo:margin-top="0.1cm" fo:margin-bottom="0.1cm" fo:keep-with-next="always"',size(18,PALETTE['navy'],True),master='ECGWide',outline='3')
    para('ECGReturnTitle','fo:break-before="page" fo:margin-bottom="0.19cm" fo:keep-with-next="always"',size(18,PALETTE['navy'],True),master='Standard',outline='2')
    para('Figure','fo:text-align="center" fo:margin-top="0.22cm" fo:margin-bottom="0.08cm" fo:keep-with-next="always" fo:line-height="100%"',size(9))
    para('FigureExisting','fo:text-align="center" fo:margin-top="0.08cm" fo:margin-bottom="0.18cm" fo:line-height="100%" fo:keep-with-next="always"',size(9))
    para('Caption','fo:margin-top="0.03cm" fo:margin-bottom="0.34cm" fo:line-height="117%" fo:border-bottom="0.45pt solid #C5D4DA" fo:padding-bottom="0.13cm"',size(9.5,PALETTE['slate']))
    para('TableText','fo:margin-top="0cm" fo:margin-bottom="0cm" fo:line-height="120%" fo:widows="1" fo:orphans="1"',size(9.5))
    para('TableTextLTR','style:writing-mode="lr-tb" fo:text-align="right" fo:margin-top="0cm" fo:margin-bottom="0cm" fo:line-height="120%" fo:widows="1" fo:orphans="1"',size(9.5))
    para('TableWideLTR','style:writing-mode="lr-tb" fo:text-align="right" fo:margin-top="0cm" fo:margin-bottom="0cm" fo:line-height="118%" fo:widows="1" fo:orphans="1"',size(9.3))
    para('TableHeaderLTR','style:writing-mode="lr-tb" fo:text-align="right" fo:margin-top="0cm" fo:margin-bottom="0cm" fo:line-height="117%"',size(9.5,PALETTE['navy'],True))
    para('TableWide','fo:margin-top="0cm" fo:margin-bottom="0cm" fo:line-height="118%" fo:widows="1" fo:orphans="1"',size(9.3))
    para('TableHeader','fo:margin-top="0cm" fo:margin-bottom="0cm" fo:line-height="117%"',size(9.5,PALETTE['navy'],True))
    para('CodeBlock','style:writing-mode="lr-tb" fo:text-align="start" fo:margin-bottom="0.02cm" fo:line-height="115%"',size(9.5,PALETTE['ink'],False,'Mono'))
    para('Rule','fo:border-bottom="0.5pt solid #C5D4DA" fo:margin-bottom="0.12cm"',size(2))
    para('LandscapeBreak','fo:break-before="page" fo:margin-top="0cm" fo:margin-bottom="0.2cm" fo:line-height="118%" fo:keep-with-next="always"',size(15,PALETTE['navy'],True),master='Landscape')
    para('PortraitBreak','fo:break-before="page" fo:margin-top="0cm" fo:margin-bottom="0cm" fo:line-height="100%"',size(1),master='Standard')
    para('CoverKicker','fo:margin-top="2.6cm" fo:margin-bottom="0.55cm" fo:text-align="start" fo:border-bottom="2.2pt solid #177E89" fo:padding-bottom="0.25cm"',size(18,PALETTE['teal'],True),master='Cover')
    para('CoverTitle','fo:margin-top="0.65cm" fo:margin-bottom="0.4cm" fo:line-height="111%"',size(44,PALETTE['navy'],True,'Display'))
    para('CoverEn','style:writing-mode="lr-tb" fo:text-align="right" fo:margin-bottom="0.6cm"',size(21,PALETTE['teal'],True,'Display'))
    para('CoverSub','fo:margin-bottom="1.2cm"',size(15,PALETTE['slate']))
    para('CoverStats','fo:margin-bottom="0.65cm" fo:padding="0.35cm" fo:background-color="#ECF4F5"',size(18,PALETTE['navy'],True))
    para('CoverEdition','fo:margin-top="0.8cm" fo:margin-bottom="0.25cm"',size(18,PALETTE['navy'],True))
    para('CoverDate','fo:margin-bottom="1.2cm"',size(12,PALETTE['slate']))
    para('CoverNotice','fo:margin-bottom="0.35cm" fo:line-height="132%"',size(10.4,PALETTE['slate']))
    para('CoverLink','fo:margin-top="0.35cm"',size(12,PALETTE['teal'],True))
    para('TOCTitle','fo:break-before="page" fo:margin-top="0.25cm" fo:margin-bottom="0.45cm" fo:border-bottom="1.2pt solid #177E89" fo:padding-bottom="0.18cm" fo:keep-with-next="always"',size(28,PALETTE['navy'],True,'Display'),master='Standard')
    para('TOCIntro','fo:margin-bottom="0.30cm"',size(10.5,PALETTE['slate']))
    para('TOCPart','fo:margin-top="0.42cm" fo:margin-bottom="0.14cm" fo:keep-with-next="always" fo:border-bottom="0.6pt solid #C5D4DA" fo:padding-bottom="0.10cm"',size(14,PALETTE['navy'],True))
    para('TOCChapter','fo:margin-top="0.19cm" fo:margin-bottom="0.08cm" fo:margin-right="0.35cm" fo:keep-with-next="always"',size(11.6,PALETTE['navy'],True))
    para('TOCSection','fo:margin-top="0cm" fo:margin-bottom="0.05cm" fo:margin-right="0.78cm" fo:line-height="117%"',size(10.4))
    para('Header','fo:text-align="center" fo:margin-bottom="0.0cm" fo:line-height="115%" fo:border-bottom="0.55pt solid #C5D4DA" fo:padding-bottom="0.16cm"',size(8.4,PALETTE['slate']))
    para('Footer','fo:text-align="center" fo:margin-top="0.0cm" fo:line-height="115%" fo:border-top="0.55pt solid #C5D4DA" fo:padding-top="0.15cm"',size(8.5,PALETTE['slate']))
    styles.extend(['<style:style style:name="Bold" style:family="text"><style:text-properties fo:font-weight="bold" style:font-weight-complex="bold"/></style:style>', '<style:style style:name="Emphasis" style:family="text"><style:text-properties fo:font-style="italic" style:font-style-complex="italic"/></style:style>', '<style:style style:name="Link" style:family="text"><style:text-properties fo:color="#116D7A" style:text-underline-style="none"/></style:style>', '<style:style style:name="CodeChar" style:family="text"><style:text-properties style:font-name="Mono" style:font-name-complex="Mono"/></style:style>'])
    default=f'<style:default-style style:family="paragraph"><style:paragraph-properties {body_fmt}/><style:text-properties {size(11)} fo:language="he" fo:country="IL" style:language-complex="he" style:country-complex="IL"/></style:default-style>'
    layout='''<style:page-layout style:name="Portrait"><style:page-layout-properties fo:page-width="21cm" fo:page-height="29.7cm" style:print-orientation="portrait" fo:margin-left="1.9cm" fo:margin-right="1.9cm" fo:margin-top="1.50cm" fo:margin-bottom="1.45cm" style:writing-mode="rl-tb"/><style:header-style><style:header-footer-properties fo:min-height="0.55cm" fo:margin-bottom="0.28cm"/></style:header-style><style:footer-style><style:header-footer-properties fo:min-height="0.5cm" fo:margin-top="0.25cm"/></style:footer-style></style:page-layout>
<style:page-layout style:name="LandscapeLayout"><style:page-layout-properties fo:page-width="29.7cm" fo:page-height="21cm" style:print-orientation="landscape" fo:margin-left="2cm" fo:margin-right="2cm" fo:margin-top="1.50cm" fo:margin-bottom="1.45cm" style:writing-mode="rl-tb"/><style:header-style><style:header-footer-properties fo:min-height="0.55cm" fo:margin-bottom="0.28cm"/></style:header-style><style:footer-style><style:header-footer-properties fo:min-height="0.5cm" fo:margin-top="0.25cm"/></style:footer-style></style:page-layout>
<style:page-layout style:name="ECGWideLayout"><style:page-layout-properties fo:page-width="42cm" fo:page-height="29.7cm" style:print-orientation="landscape" fo:margin-left="7.45cm" fo:margin-right="7.45cm" fo:margin-top="1.50cm" fo:margin-bottom="1.45cm" style:writing-mode="rl-tb"/><style:header-style><style:header-footer-properties fo:min-height="0.55cm" fo:margin-bottom="0.28cm"/></style:header-style><style:footer-style><style:header-footer-properties fo:min-height="0.5cm" fo:margin-top="0.25cm"/></style:footer-style></style:page-layout>
<style:page-layout style:name="CoverLayout"><style:page-layout-properties fo:page-width="21cm" fo:page-height="29.7cm" style:print-orientation="portrait" fo:margin-left="1.9cm" fo:margin-right="1.9cm" fo:margin-top="1.85cm" fo:margin-bottom="1.85cm" style:writing-mode="rl-tb"/></style:page-layout>'''
    header='<style:header>'+p('ספר לימוד לפרמדיקים  |  <text:chapter text:display="name" text:outline-level="2">רפואת חירום טרום־אשפוזית</text:chapter>','Header')+'</style:header>'
    footer='<style:footer>'+p(link('#toc','תוכן העניינים')+'   ·   <text:page-number text:select-page="current">1</text:page-number>','Footer')+'</style:footer>'
    masters='<style:master-page style:name="Cover" style:page-layout-name="CoverLayout" style:next-style-name="Standard"/>'+f'<style:master-page style:name="Standard" style:page-layout-name="Portrait">{header}{footer}</style:master-page>'+f'<style:master-page style:name="Landscape" style:page-layout-name="LandscapeLayout">{header}{footer}</style:master-page>'+f'<style:master-page style:name="ECGWide" style:page-layout-name="ECGWideLayout">{header}{footer}</style:master-page>'
    return '<office:styles>'+default+''.join(styles)+'</office:styles><office:automatic-styles>'+layout+'</office:automatic-styles><office:master-styles>'+masters+'</office:master-styles>'

def load_figures():
    catalog = json.loads(CATALOG.read_text(encoding='utf-8'))
    figures = []
    for record in catalog['figures']:
        image = (ROOT / record['path']).resolve()
        if ROOT.resolve() not in image.parents or not image.is_file():
            raise ValueError(f'Missing or invalid illustration path: {record["path"]}')
        if hashlib.sha256(image.read_bytes()).hexdigest() != record['sha256']:
            raise ValueError(f'Illustration hash mismatch: {record["id"]}')
        figures.append(dict(record, _path=image))
    ids = [figure['id'] for figure in figures]
    if len(ids) != len(set(ids)):
        raise ValueError('Duplicate illustration IDs')
    return sorted(figures, key=lambda x: (int(x['chapter']), tuple(map(int, str(x['section']).split('.'))), x['id']))


def main():
    parser = argparse.ArgumentParser(description='Prepare the Hebrew textbook print document.')
    parser.add_argument('--sample', action='store_true')
    parser.add_argument('--no-new-figures', action='store_true')
    parser.add_argument('--output', type=Path, default=ROOT/'build'/'textbook.odt')
    parser.add_argument('--edition', default=f'מהדורה לימודית מותאמת לישראל, טיוטה {VERSION}')
    parser.add_argument('--verify-source', action='store_true', help='Require the exact current release manuscript and illustration hashes.')
    args = parser.parse_args()
    files = sorted(TEXT.glob('Part_*.md')) + sorted(TEXT.glob('Appendix_*.md'))
    if args.verify_source:
        from check_release import check_files
        check_files(ROOT, RELEASE_MANIFEST)
    if args.sample:
        files = [files[0], TEXT/'Appendix_D_ECG_Atlas.md', TEXT/'Appendix_F_Clinical_Templates.md']
    figures = [] if args.no_new_figures else load_figures()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    Book(files, figures, args.sample, args.edition).write(args.output)

if __name__=='__main__':main()
