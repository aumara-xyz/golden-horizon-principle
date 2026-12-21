#!/usr/bin/env python3
"""Offline journal PDF. Usage: python3 render.py manuscript.md manuscript.pdf"""
from pathlib import Path
import sys, os, re, functools, unicodedata, datetime
from dataclasses import dataclass
from urllib.parse import urlsplit
import tempfile
_cache_dir = tempfile.TemporaryDirectory()
cache = Path(_cache_dir.name)
os.environ.setdefault("MPLCONFIGDIR",str(cache / "mpl"))
os.environ.setdefault("XDG_CACHE_HOME",str(cache / "cache"))
os.environ.setdefault("MPLBACKEND","Agg")
import matplotlib as mpl
from matplotlib.mathtext import MathTextParser
from matplotlib.font_manager import FontProperties
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
mpl.rcParams["mathtext.fontset"]="stix"
parser=MathTextParser("path")
def register(path):
    path=Path(path)
    name=path.stem
    if name not in fm.getRegisteredFontNames(): fm.registerFont(TTFont(name,str(path)))
    return name
fonts=Path(mpl.get_data_path()) / "fonts/ttf"
body,bold,italic,bi,sans,heavy,mono=[register(fonts/(n+".ttf")) for n in ("STIXGeneral","STIXGeneralBol","STIXGeneralItalic","STIXGeneralBolIta","DejaVuSans","DejaVuSans-Bold","DejaVuSansMono")]
INK="#16222D"; MUTED="#50606F"; ACCENT="#15625E"; LINE="#B6C8CE"; LINK="#125B89"; STRIPE="#F1F6F6"
W,H=A4
M=63; RIGHT=W-M; WIDTH=W-2*M; TOP=H-65; BOTTOM=61
BODY=12.1
tiny=1e-4

def normalize(s):
    s=s.strip().replace(r"\displaystyle","").replace(r"\textstyle","")
    s=re.sub(r"\\(?:big|Big|bigg|Bigg)[lr]?(?![A-Za-z])","",s)
    s=s.replace("'_",r"^{\prime}_")
    aliases={"lVert":"Vert","rVert":"Vert","lvert":"vert","rvert":"vert","ge":"geq","le":"leq","ne":"neq","tfrac":"frac","dfrac":"frac","textrm":"mathrm","texttt":"mathtt","textbf":"mathbf","textit":"mathit","mathsf":"mathsf","Re":"operatorname{Re}","Im":"operatorname{Im}","R":"mathbb{R}","C":"mathbb{C}","Z":"mathbb{Z}","dots":"ldots","iff":"Longleftrightarrow","implies":"Longrightarrow","coloneqq":"mathrel{:=}","ddots":"ddots","quad":"quad"}
    s=re.sub(r"\\([a-zA-Z]+)",lambda m:chr(92)+aliases.get(m[1],m[1]),s)
    s=re.sub(r"\\frac\s*([0-9])\s*([0-9])",r"\\frac{\1}{\2}",s)
    s=re.sub(r"\\frac\s*([0-9])(?=\{)",r"\\frac{\1}",s)
    s=re.sub(r"\\(mathbb|mathbf|mathcal|mathrm|mathsf|mathit|mathtt|widehat|hat|bar|overline|tilde|sqrt)(?![a-zA-Z])\s*([a-zA-Z0-9])",r"\\\1{\2}",s)
    s=re.sub(r"\\(mathbb|mathbf|mathcal|mathrm|mathsf|mathit|mathtt|widehat|hat|bar|overline|tilde|sqrt)\s+(?=[A-Za-z0-9])([a-zA-Z0-9])",r"\\\1{\2}",s)
    s=re.sub(r"\{([^{}]+?)\s*\\choose\s*([^{}]+?)\}",r"\\binom{\1}{\2}",s)
    return s

@functools.lru_cache(maxsize=4096)
def formula(s,pt):
    t=normalize(s)
    try: a=parser.parse("$"+t+"$",dpi=72,prop=FontProperties(size=pt))
    except Exception as e: raise ValueError(f"Math error in {s!r} ({t!r}) {e}") from e
    glyphs=[]
    for f,size,n,x,y in a.glyphs:
        name=register(f.fname)
        if n>65535 and "MATHEMATICAL SANS-SERIF" in unicodedata.name(chr(n),""):
            n=ord(unicodedata.normalize("NFKC",chr(n)))
            name=sans
        if n>65535 or n not in fm.getFont(name).face.charWidths:
            raise ValueError(f"Missing glyph U+{n:04X} in {name} for {s}")
        glyphs.append((name,float(size),chr(n),float(x),float(y)))
    return float(a.width),float(a.height-a.depth),float(a.depth),glyphs,a.rects

@dataclass
class Atom:
    text:str; font:str; size:float; w:float; up:float; dn:float
    color:str=INK; eq:object=None; url:str=""; zoom:float=1
    def draw(self,c,x,y):
        c.setFillColor(HexColor(self.color))
        if self.eq:
            z=self.zoom
            for name,size,ch,u,v in self.eq[3]:
                c.setFont(name,z*size)
                c.drawString(x+z*u,y+z*v,ch)
            for u,v,w,h in self.eq[4]: c.rect(x+z*float(u),y+z*float(v),z*float(w),z*float(h),stroke=0,fill=1)
        else:
            c.setFont(self.font,self.size*self.zoom); c.drawString(x,y,self.text)
        if self.url and urlsplit(self.url).scheme in ("http","https"):
            c.linkURL(self.url,(x,y-self.dn,x+self.w,y+self.up),relative=0,thickness=0)
    def scale(self,z):
        self.zoom*=z;self.w*=z;self.up*=z;self.dn*=z

def eq_atom(s,pt,color=INK):
    a=formula(s,pt)
    return Atom(s,"",pt,a[0],a[1],a[2],color,a)

def text_atom(s,font,pt,color,url=''):
    f=fm.getFont(font)
    if any(ord(ch) not in f.face.charWidths for ch in s):
        if all(ord(ch) in fm.getFont(sans).face.charWidths for ch in s): font=sans
        else: raise ValueError("Missing printable glyph in "+s)
    return Atom(s,font,pt,fm.stringWidth(s,font,pt),.76*pt,.23*pt,color,None,url)

def typeset(s,pt=BODY,font=body,color=INK):
    groups=[];g=[]; isbold=(font==bold); isitalic=False;code=False
    def put(t,url=''):
        nonlocal g
        active=mono if code else (bi if isbold and isitalic else bold if isbold and font in (body,bold,italic) else italic if isitalic else font)
        for piece in re.findall(r"\s+|\S+",t):
            if piece.isspace():
                if g:groups.append(g);g=[]
            else:g.append(text_atom(piece,active,pt*.85 if code else pt,LINK if url else color,url))
    pos=0
    for m in re.finditer(r"\$([^$]+)\$|\[([^\]]+)\]\(([^)]+)\)|\*\*|\*|`",s):
        put(s[pos:m.start()])
        if m[1] is not None:g.append(eq_atom(m[1],pt*1.02,color))
        elif m[2] is not None:put(m[2],m[3])
        elif m[0]=='**':isbold=not isbold
        elif m[0]=='*':isitalic=not isitalic
        else:code=not code
        pos=m.end()
    put(s[pos:])
    if g:groups.append(g)
    if s.count('$')%2:raise ValueError('Unpaired math delimiter: '+s)
    return groups

def gw(g):return sum(a.w for a in g)
def natural(groups,pt):return sum(gw(g) for g in groups)+max(0,len(groups)-1)*pt*.25

class Line:
    def __init__(self,gs,pt,gap=3.6):
        self.gs=gs;self.pt=pt;self.gap=gap
        a=[x for g in gs for x in g]
        self.up=max([pt*.76]+[x.up for x in a])
        self.dn=max([pt*.23]+[x.dn for x in a])
        self.h=self.up+self.dn+gap
    def draw(self,c,x,top,w,how='left'):
        space=self.pt*.25
        extra=w-natural(self.gs,self.pt)
        if how=='center':x+=extra/2
        if how=='right':x+=extra
        if how=='justify' and len(self.gs)>1 and extra/(len(self.gs)-1)<self.pt*.25:space+=extra/(len(self.gs)-1)
        for g in self.gs:
            for a in g:a.draw(c,x,top-self.up-self.gap/2);x+=a.w
            x+=space

def wrap(groups,pt,w,gap=3.6):
    lines=[];buf=[];used=0
    for g in groups:
        a=gw(g)
        if a>w+tiny:
            if w/a<.78:print('Scaled',round(w/a,2),g[0].text[:72],file=sys.stderr)
            for t in g:t.scale(w/a)
            a=w
        if buf and used+a+pt*.25>w+tiny:lines.append(Line(buf,pt,gap));buf=[];used=0
        used+=a+(pt*.25 if buf else 0)
        buf.append(g)
    if lines and len(buf)==1 and gw(buf[0])<w*.18 and len(lines[-1].gs)>=4:
        prev=lines[-1].gs[:]
        while len(prev)>2 and natural(buf,pt)<w*.23 and natural([prev[-1]]+buf,pt)<=w:
            buf.insert(0,prev.pop())
        lines[-1]=Line(prev,pt,gap)
    if buf:lines.append(Line(buf,pt,gap))
    return lines

def data(lines):
    blocks=[];i=0
    def cells(s):
        f=re.split(r"(\$[^$]*\$)",s.strip().strip('|'));out=['']
        for k,v in enumerate(f):
            if k%2:out[-1]+=v;continue
            part=v.split('|');out[-1]+=part[0];out.extend(part[1:])
        return [a.strip() for a in out]
    while i<len(lines):
        s=lines[i].strip();i+=1
        if not s: continue
        if s=='<!-- page -->':blocks.append(('page',''));continue
        if s.startswith('<!--'):continue
        if s.startswith('$$'):
            math=s[2:]
            while not math.strip().endswith('$$') and i<len(lines):
                math+=' '+lines[i].strip();i+=1
            if not math.strip().endswith('$$'): raise ValueError('Open display: '+s)
            blocks.append(('display',math.strip()[:-2].strip()));continue
        if s.startswith('|'):
            rows=[cells(s)]
            while i<len(lines) and lines[i].strip().startswith('|'):
                row=cells(lines[i]);i+=1
                if all(re.fullmatch(':?-+:?',x) for x in row):continue
                if len(row)!=len(rows[0]):raise ValueError('Mismatched table cells '+str(row))
                rows.append(row)
            blocks.append(('table',rows));continue
        if s.startswith('#'):
            lvl=len(s)-len(s.lstrip('#'));blocks.append(('h'+str(lvl),s[lvl:].strip()));continue
        if s.startswith('---'):continue
        blocks.append(('p',s))
    return blocks

def text(c,x,y,s,font,size,color,align=False):
    c.setFont(font,size);c.setFillColor(HexColor(color))
    if align:c.drawRightString(x,y,s)
    else:c.drawString(x,y,s)

def rule(c,x,y,end,color=LINE,w=.55):
    c.setLineWidth(w);c.setStrokeColor(HexColor(color));c.line(x,y,end,y)

class Book:
    def __init__(self,path,title):
        os.environ.setdefault("SOURCE_DATE_EPOCH",str(int(datetime.datetime(2026,12,21,tzinfo=datetime.timezone.utc).timestamp())))
        self.c=Canvas(str(path),pagesize=A4,pageCompression=1,invariant=1)
        self.c.setTitle(title.replace('$',''));self.c.setAuthor('Peter Viviani');self.c.setCreator("GHP research papers");self.c.setSubject("Bounds for Weil’s quadratic form and the recovery of prime weights")
        self.page=0;self.bookmarks=0;self.next()
    def next(self):
        c=self.c
        if self.page:
            if os.environ.get('PDF_DIAGNOSTIC'): print('Page',self.page,'remaining',round(self.y-BOTTOM))
            c.showPage()
        self.page+=1
        text(c,M,H-40,'GOLDEN HORIZON PRINCIPLE',heavy,7.7,ACCENT)
        text(c,RIGHT,H-40,'MATHEMATICS   /   RESEARCH PAPER',sans,7.3,MUTED,True)
        rule(c,M,H-49,RIGHT)
        rule(c,M,45,RIGHT)
        text(c,M,30,'Peter Viviani',italic,10,MUTED)
        text(c,W/2-28,30,'Weil’s quadratic form',body,9.3,MUTED)
        text(c,RIGHT,30,str(self.page),heavy,8.7,ACCENT,True)
        self.y=TOP
    def room(self,h):
        if self.y-h<BOTTOM and self.y<TOP-tiny:self.next()
    def heading(self,s,k):
        ft,pt,gap,above,below={1:(bold,24,4,5,10),2:(bold,15.7,4,10,4),3:(bold,12.9,4,7,3)}[k]
        lines=wrap(typeset(s,pt,ft,INK if k!=2 else ACCENT),pt,WIDTH,gap)
        self.room(sum(l.h for l in lines)+above+below+47)
        if self.y<TOP or k==1:self.y-=above
        if k in (2,3):
            name='section'+str(self.bookmarks);self.bookmarks+=1
            self.c.bookmarkHorizontalAbsolute(name,self.y+18)
            if k==2:self.c.addOutlineEntry(s.replace('$','').replace('**',''),name,0)
        for l in lines:l.draw(self.c,M,self.y,WIDTH);self.y-=l.h
        self.y-=below
    def paragraph(self,s,follow):
        pt=BODY
        ls=wrap(typeset(s,pt),pt,WIDTH,3.6 if self.page==1 else 5.4)
        h=sum(l.h for l in ls)
        if len(ls)<=3:self.room(h+follow)
        elif self.y-sum(l.h for l in ls[:2])<BOTTOM:self.next()
        for j,l in enumerate(ls):
            if j==len(ls)-2 and self.y-l.h-ls[-1].h-follow<BOTTOM:self.next()
            self.room(l.h+(follow if j==len(ls)-1 else 0))
            l.draw(self.c,M,self.y,WIDTH,'justify' if j<len(ls)-1 else 'left')
            self.y-=l.h
        self.y-=5.8 if self.page==1 else 7.3
    def display(self,s):
        a=eq_atom(s,13.25)
        if a.w>WIDTH-8:
            z=(WIDTH-8)/a.w
            print('Display scale',round(z,3),s[:75],file=sys.stderr)
            a.scale(z)
        gap=11 if self.page==1 else 18
        self.room(a.up+a.dn+gap)
        a.draw(self.c,(W-a.w)/2,self.y-a.up-gap*.20)
        self.y-=a.up+a.dn+gap
    def table(self,rows):
        n=len(rows[0]);pad=6;pt=10.7
        def build():
            g=[[typeset(v,pt,bold if i==0 else body,ACCENT if i==0 else INK) for v in r] for i,r in enumerate(rows)]
            ws=[max(natural(r[j],pt) for r in g)+2*pad+1 for j in range(n)]
            mins=[max((gw(grp) for r in g for grp in r[j]),default=1)+2*pad+1 for j in range(n)]
            return g,ws,mins
        g,ws,mins=build()
        while sum(mins)>WIDTH and pt>8.1:
            pt-=.35;g,ws,mins=build()
        if sum(ws)<=WIDTH:ws=[x+(WIDTH-sum(ws))/n for x in ws]
        elif sum(mins)<WIDTH:
            f=(WIDTH-sum(mins))/(sum(ws)-sum(mins))
            ws=[a+f*(b-a) for a,b in zip(mins,ws)]
        else:ws=[x*WIDTH/sum(mins) for x in mins]
        layout=[ [wrap(cell,pt,w-2*pad,2.1) for cell,w in zip(r,ws)] for r in g]
        hs=[max(sum(l.h for l in cell) for cell in r)+8 for r in layout]
        if sum(hs)<TOP-BOTTOM-10:self.room(sum(hs)+8)
        else:self.room(sum(hs[:2])+8)
        def row(i):
            h=hs[i];c=self.c
            if i==0:
                c.setFillColor(HexColor(STRIPE));c.rect(M,self.y-h,WIDTH,h,stroke=0,fill=1)
                rule(c,M,self.y,RIGHT,ACCENT,1)
            x=M
            for j,(ls,w) in enumerate(zip(layout[i],ws)):
                y=self.y-(h-sum(l.h for l in ls))/2
                for l in ls:l.draw(c,x+pad,y,w-2*pad,'left' if j==0 or len(ls)>1 else 'center');y-=l.h
                x+=w
            self.y-=h
            rule(c,M,self.y,RIGHT,ACCENT if i==len(rows)-1 else LINE,.75 if i==len(rows)-1 else .38)
        for i,h in enumerate(hs):
            if self.y-h<BOTTOM:
                self.next()
                if i>0:row(0)
            row(i)
        self.y-=10
    def draw(self,blocks):
        for i,(kind,value) in enumerate(blocks):
            try:
                if kind=='page':
                    if self.y<TOP:self.next()
                elif kind.startswith('h'): self.heading(value,int(kind[1:]))
                elif kind=='p':
                    next_kind=blocks[i+1][0] if i+1<len(blocks) else ''
                    follow=0
                    if next_kind=='display':
                        a=eq_atom(blocks[i+1][1],13.25);follow=a.up+a.dn+13
                    self.paragraph(value,follow)
                elif kind=='display':self.display(value)
                elif kind=='table':self.table(value)
            except Exception as exc:
                raise RuntimeError('Rendering block %d near %r'%(i,str(value)[:150])) from exc
        if os.environ.get("PDF_DIAGNOSTIC"):print("Page",self.page,"remaining",round(self.y-BOTTOM))
        self.c.save()
        print(f'Rendered {self.page} pages, {len(blocks)} blocks, {formula.cache_info().currsize} math layouts')
if __name__=='__main__':
    if len(sys.argv)!=3:sys.exit('usage: python3 render.py manuscript.md manuscript.pdf')
    p,q=map(Path,sys.argv[1:])
    blocks=data(p.read_text().splitlines())
    assert blocks and blocks[0][0]=='h1'
    Book(q,blocks[0][1]).draw(blocks)
