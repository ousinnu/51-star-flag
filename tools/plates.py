"""Dimensioned A4 plates. SVG needs only Python, PDF embeds Noto Sans SC subsets."""
import argparse
from pathlib import Path
from math import pi, sin, cos, sqrt, hypot, atan2
from html import escape
from io import BytesIO
from geometry import (U,V,W,H,S,P,Q,R,RED,BLUE,WHITE,STARS,LAYOUT,
                      PER_MM,star,num,points)

OUT = Path(__file__).resolve().parents[1]/'drawings'
INK='#152B49'
MID='#385574'
DIM='#34597C'
FAINT='#B5C5D5'
GRID='#CDDBE8'
TINT='#F1F6FA'
WARM='#B32134'
PAPER='#FFFFFF'
XMAX,YMAX=1188,840
IDENT='51-STAR FLAG'
SCALE=4/PER_MM

class Board:
    def __init__(self,lang):
        self.en=lang=='en'
        self.ops=[]
        self.labels=[]
        self.rect(0,0,XMAX,YMAX,PAPER)
    def tr(self,zh,en):
        return en if self.en else zh
    def line(self,x1,y1,x2,y2,color=MID,w=1.2,dash=''):
        self.ops.append(('L',(x1,y1,x2,y2,color,w,dash)))
    def rect(self,x,y,w,h,fill,stroke=None,sw=1):
        self.ops.append(('B',(x,y,w,h,fill,stroke,sw)))
    def poly(self,pts,fill,stroke=None,sw=1):
        self.ops.append(('P',(pts,fill,stroke,sw)))
    def circle(self,x,y,r,fill=None,stroke=None,sw=1):
        self.ops.append(('C',(x,y,r,fill,stroke,sw)))
    def text(self,x,y,text,size=16,color=INK,weight=400,anchor='start',angle=0,limit=None):
        self.labels.append(text)
        self.ops.append(('T',(x,y,text,size,color,weight,anchor,angle,limit)))
    def arc(self,x,y,r,start,end,color=RED,w=1.7):
        ns=75
        a=[start+(end-start)*i/ns for i in range(ns+1)]
        for t,u in zip(a,a[1:]):
            self.line(x+r*cos(t),y+r*sin(t),x+r*cos(u),y+r*sin(u),color,w)
    def arrow(self,x,y,angle,size=8,col=DIM):
        self.poly([(x,y)]+[(x+size*cos(angle+d),y+size*sin(angle+d)) for d in (.32,-.32)],col)
    def dimx(self,x0,x1,y,y0,caption,size=16):
        d=1 if y<y0 else -1
        for a in (x0,x1): self.line(a,y-7*d,a,y0-4*d,FAINT,1.1)
        self.line(x0,y,x1,y,DIM)
        self.arrow(x0,y,0)
        self.arrow(x1,y,pi)
        self.text((x0+x1)/2,y+(-8 if d>0 else 23),caption,size,DIM,600,'middle')
    def dimy(self,x,y0,y1,x0,caption,size=16):
        d=1 if x<x0 else -1
        for y in (y0,y1): self.line(x-7*d,y,x0-4*d,y,FAINT,1.1)
        self.line(x,y0,x,y1,DIM)
        self.arrow(x,y0,pi/2)
        self.arrow(x,y1,-pi/2)
        self.text(x+(-10 if d>0 else 21),(y0+y1)/2,caption,size,DIM,600,'middle',-90)
    def header(self,n,zh,en,subtitle_zh,subtitle_en):
        self.text(44,60,f'0{n}',37,WARM,700)
        self.text(110,59,self.tr(zh,en),31,INK,700,limit=780)
        self.text(110,91,self.tr(subtitle_zh,subtitle_en),16,MID,limit=905)
        self.text(1143,48,IDENT,16,INK,700,'end')
        self.text(1143,76,f'0{n}  /  03',15,MID,400,'end')
        self.line(45,109,1143,109,INK,1.4)
    def footer(self,zh,en):
        self.line(45,779,1143,779,FAINT)
        self.text(45,812,self.tr(zh,en),14,MID,limit=884)
        self.text(1143,812,'ousinnu   /   6 · 5 · 6',14,INK,600,'end')
    def svg(self,path):
        data=['<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" viewBox="0 0 1188 840" role="img" aria-labelledby="title">',
              f'<title id="title">{escape(self.labels[1])}</title>',
              '<g stroke-linejoin="round" font-family="Noto Sans SC, Noto Sans CJK SC, PingFang SC, Microsoft YaHei, Arial, sans-serif">']
        for tag,a in self.ops:
            if tag=='L':
                x,y,X,Y,col,w,dash=a
                extra=f' stroke-dasharray="{dash}"' if dash else ''
                data.append(f'<line x1="{num(x)}" y1="{num(y)}" x2="{num(X)}" y2="{num(Y)}" stroke="{col}" stroke-width="{w}"{extra}/>')
            elif tag=='T':
                x,y,t,z,col,weight,anchor,angle,limit=a
                extra=f' transform="rotate({angle} {x} {y})"' if angle else ''
                data.append(f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{weight}" fill="{col}" text-anchor="{anchor}"{extra}>{escape(t)}</text>')
            else:
                fill,stroke,w=a[-3:]
                style=f' fill="{fill or "none"}" stroke="{stroke or "none"}" stroke-width="{w}"/>'
                if tag=='P':
                    shape=f'<polygon points="{points(a[0])}"'
                if tag=='C':
                    shape=f'<circle cx="{num(a[0])}" cy="{num(a[1])}" r="{num(a[2])}"'
                if tag=='B':
                    shape=f'<rect x="{num(a[0])}" y="{num(a[1])}" width="{num(a[2])}" height="{num(a[3])}"'
                data.append(shape+style)
        data+=['</g>','</svg>']
        path.write_text('\n'.join(data)+'\n',encoding='utf-8')
    def pdf(self,c):
        from reportlab.lib.colors import HexColor
        from reportlab.pdfbase.pdfmetrics import stringWidth
        from reportlab.lib.units import mm
        c.saveState()
        c.translate(0,210*mm)
        c.scale(mm/4,-mm/4)
        c.setLineJoin(1)
        for tag,a in self.ops:
            if tag=='L':
                x,y,X,Y,col,w,dash=a
                c.setStrokeColor(HexColor(col))
                c.setLineWidth(w)
                if dash: c.setDash([float(v) for v in dash.split()])
                c.line(x,y,X,Y)
                if dash: c.setDash()
            elif tag=='T':
                x,y,t,z,col,weight,anchor,angle,limit=a
                face=f'NotoSC{weight}'
                length=stringWidth(t,face,z)
                if limit and length>limit+1:
                    raise ValueError(f'Line width {length} > {limit} for {t!r}')
                c.saveState()
                c.setFillColor(HexColor(col))
                c.translate(x,y)
                c.rotate(angle)
                c.scale(1,-1)
                c.setFont(face,z)
                c.drawString(-length*{'start':0,'middle':.5,'end':1}[anchor],0,t)
                c.restoreState()
            else:
                fill,stroke,w=a[-3:]
                if fill: c.setFillColor(HexColor(fill))
                if stroke:
                    c.setStrokeColor(HexColor(stroke))
                    c.setLineWidth(w)
                style=dict(fill=int(bool(fill)),stroke=int(bool(stroke)))
                if tag=='P':
                    p=c.beginPath()
                    for i,(x,y) in enumerate(a[0]):
                        (p.lineTo if i else p.moveTo)(x,y)
                    p.close()
                    c.drawPath(p,**style)
                if tag=='C':c.circle(*a[:3],**style)
                if tag=='B':c.rect(*a[:4],**style)
        c.restoreState()
        c.showPage()

def proportions(b):
    b.header(1,'旗面比例','Flag proportions',
             '十三道条纹等宽，首尾为红色。蓝色星区的下边与第七道条纹的下边对齐。',
             'Thirteen equal stripes start and end in red. The canton extends to the lower edge of stripe seven.')
    x,y,k=100,188,SCALE
    b.rect(x,y,W*k,H*k,WHITE)
    for n in range(0,13,2):b.rect(x,y+n*S*k,W*k,S*k,RED)
    b.rect(x,y,U*k,V*k,BLUE)
    for _,_,xx,yy in STARS:
        b.poly(star(x+xx*k,y+yy*k,R*k),WHITE)
    b.rect(x,y,W*k,H*k,None,'#8398AF',.72)
    b.dimx(x,x+U*k,153,y,'U = 2W / 5 = 98.8 mm')
    b.dimx(x,x+W*k,732,y+H*k,'W = 19H / 10 = 247 mm')
    b.dimy(58,y,y+V*k,x,'V = 7S = 70 mm')
    b.dimy(1128,y,y+H*k,x+W*k,'H = 13S = 130 mm')
    for dy in (0,40): b.line(1089,y+dy,1113,y+dy,MID)
    b.line(1105,188,1105,228,DIM)
    b.arrow(1105,188,pi/2,7)
    b.arrow(1105,228,-pi/2,7)
    b.line(1105,189,1082,149,DIM)
    b.line(1082,149,1062,149,DIM)
    b.text(1050,154,'S = H / 13 = 10 mm',16,DIM,600,'end')
    b.footer('A4 纸按实际大小打印，本页旗面为 247 × 130 mm。后两页为放大示意，以标注尺寸为准。',
             'Print at 100% on A4 for a 247 × 130 mm flag. Sheets 2 and 3 show enlarged details.')
    b.text(667,145,b.tr('校准尺  20 mm','Scale check  20 mm'),14,MID,400,'middle')
    b.line(627,153,707,153,INK,1.8)
    for X in (627,667,707): b.line(X,148,X,158,INK,1.8)

def layout(b):
    b.header(2,'星心定位图','Star positions',
             '从星区左上角量起。横向分为 10 等份，纵向分为 12 等份。红点表示星心。',
             'Divide the canton into 10 equal intervals across and 12 down. The red dots mark star centers.')
    x,y=85,183
    u,v=711.36,504
    p,q=u/10,v/12
    b.rect(x,y,u,v,TINT)
    for i in range(11):
        pos=x+p*i
        b.line(pos,y,pos,y+v,FAINT if i!=5 else MID,1 if i!=5 else 1.5,'5 5' if i==5 else '')
        b.text(pos,y-12,str(i),14,INK,600,'middle')
    for j in range(13):
        pos=y+q*j
        b.line(x,pos,x+u,pos,FAINT if j!=6 else MID,1 if j!=6 else 1.5,'5 5' if j==6 else '')
        b.text(x-13,pos+5,str(j),14,INK,600,'end')
    b.text(814,171,'i',17,WARM,700)
    b.text(67,713,'j',17,WARM,700,'end')
    b.rect(x,y,u,v,None,MID,1.4)
    b.dimx(x,x+p,143,y-20,'p',15)
    b.dimy(41,y,y+q,x-34,'q',15)
    for i,j,_,_ in STARS:
        xc,yc=x+p*i,y+q*j
        b.poly(star(xc,yc,u*R/U),WHITE,BLUE,1.7)
        b.circle(xc,yc,3.3,RED)
    for index,c in enumerate(LAYOUT,1):
        b.text(x+index*p,y+v+28,str(c),18,INK,700,'middle')
    for g in range(3):
        lo=x+(.6+3*g)*p
        hi=x+(3.4+3*g)*p
        b.line(lo,728,hi,728,MID,1.2)
        for xx in (lo,hi):b.line(xx,722,xx,728,MID,1.2)
        b.text((lo+hi)/2,753,b.tr('17 颗','17 stars'),15,INK,600,'middle')
    a=846
    def s(y,text,size=16,col=INK,wt=400):
        b.text(a,y,text,size,col,wt,limit=300)
    s(161,b.tr('坐标与步长','Coordinates and pitch'),21,INK,700)
    s(194,b.tr('原点在左上，向右为 x，向下为 y。','Top left origin. x right, y down.'),15,MID)
    s(232,'x = i p,    y = j q',20,INK,600)
    s(269,'p = U / 10 = 9.88 mm',17)
    s(299,'q = V / 12 = 35 / 6 mm',17)
    b.line(a,327,1143,327,FAINT)
    s(365,b.tr('六星列','Six stars'),20,INK,700)
    s(400,'i = 1, 3, 4, 6, 7, 9',17)
    s(429,'j = 1, 3, 5, 7, 9, 11',17)
    s(487,b.tr('五星列','Five stars'),20,INK,700)
    s(522,'i = 2, 5, 8',17)
    s(551,'j = 2, 4, 6, 8, 10',17)
    b.line(a,582,1143,582,FAINT)
    s(623,b.tr('对称中心','Center of symmetry'),20,INK,700)
    s(659,'(5p, 6q) = (49.4, 35) mm',17)
    s(710,'3 × (6 + 5 + 6) = 51',23,WARM,700)
    b.footer('两条虚线分别是星心分布的水平与竖直对称轴。全部五角星均有一角朝上。',
             'The dashed axes reflect the centers horizontally and vertically. Every star points up.')

def construction(b):
    b.header(3,'正五角星的尺规作图','Constructing a regular star',
             '令 O 为星心，外接圆半径 R 取单道条纹宽度 S 的 3/7。三幅图沿用相同的外接圆。',
             'Place the compass at a star center O. Each diagram uses the same radius R, three sevenths of stripe width S.')
    cy=303
    rad=128
    xx=[210,593,976]
    for x in xx:
        b.circle(x,cy,rad,None,'#728DA9',1.5)
    def dot(x,y):b.circle(x,y,3.6,INK)
    def label(x,y,t):b.text(x,y,t,17,INK,600,'middle')
    x=xx[0];mx=x+rad/2;px=x-rad*(sqrt(5)-1)/2
    b.line(x-rad,cy,x+rad,cy,MID,1.4)
    b.line(x,cy-rad,x,cy,FAINT,1.3)
    b.line(mx,cy,x,cy-rad,DIM,1.4,'5 4')
    b.arc(mx,cy,hypot(rad,rad/2),atan2(-rad,-rad/2),-pi,INK,1.5)
    b.line(px,cy,x,cy-rad,RED,2.8)
    for a,d,dx,dy,t in [(x,cy-rad,0,-13,'A'),(x,cy,0,24,'O'),(mx,cy,0,24,'M'),
                         (px,cy,-5,25,'P'),(x+rad,cy,18,6,'T')]:
        dot(a,d);label(a+dx,d+dy,t)
    for a in (x+rad/4,x+3*rad/4):b.line(a-3,cy+6,a+3,cy-6,MID,1.2)
    x=xx[1]
    tips=star(x,cy,rad)[::2]
    for i,(a,d) in enumerate(tips):
        b.line(a,d,*tips[(i+2)%5],BLUE,2.3)
        b.line(a,d,*tips[(i+1)%5],FAINT,1.2,'4 5')
    b.line(*tips[0],*tips[1],RED,2.8)
    for i,(a,d) in enumerate(tips):
        dot(a,d)
        label(x+(a-x)*1.16,cy+(d-cy)*1.16+6,'ABCDE'[i])
    b.text(x+105,cy-116,'AB = AP',14,RED,700,'middle')
    x=xx[2]
    r=rad*(3-sqrt(5))/2
    b.poly(star(x,cy,rad),BLUE)
    b.circle(x,cy,r,None,'#93A4C3',1.5)
    b.line(x,cy,x,cy-rad,WHITE,1.5)
    b.line(x,cy,x+r*sin(pi/5),cy-r*cos(pi/5),WHITE,1.5)
    b.arc(x,cy,32,-pi/2,-pi/2+pi/5,WHITE,1.15)
    b.circle(x,cy,3,WHITE)
    b.text(x-10,cy-52,'R',16,WHITE,600,'middle')
    b.text(x+27,cy-13,'r',16,WHITE,600,'middle')
    b.text(x,cy-141,'A',17,INK,600,'middle')
    items=[
       ('定弦长','Find the chord',
        ['取向上的顶点 A 和最右点 T。取 OT 的中点 M，','以 M 为圆心、MA 为半径画弧，交水平直径于','O 左侧的 P 点。弦长取 AP。'],
        ['Mark the top A and rightmost point T.','Bisect OT at M. Draw an arc centered at M','with radius MA. It meets the diameter at P','to the left of O. Set the compass to AP.']),
       ('取五个顶点','Mark the five tips',
        ['圆规开度保持为 AP。从 A 顺时针沿圆周','依次标出 B、C、D、E 四点。隔点相连，','顺序为 A、C、E、B、D、A。'],
        ['Starting at A, step the chord AP around','the circle to mark B, C, D and E. Join','every other point in the order A, C, E, B,','D, A to form a pentagram.']),
       ('描出实心星','Trace a solid star',
        ['沿五个外顶点与五个内交点交替描边，','闭合后连同中心五边形一起填白。','图中以深色示意，星尖竖直向上。'],
        ['Trace the outline through all five tips and','five inner corners. Fill the entire shape','white, including its center. The dark fill','here makes the outline easier to read.'])]
    for ix,(zh,en,zh_lines,en_lines) in enumerate(items):
        left=45+ix*382
        b.text(left,485,str(ix+1),22,WARM,700)
        b.text(left+28,485,b.tr(zh,en),20,INK,700)
        for k,line in enumerate(b.tr(zh_lines,en_lines)):
            b.text(left,520+25*k,line,15,MID,limit=345)
    b.line(45,633,1143,633,FAINT)
    b.text(45,674,'R = 3S / 7 = 30 / 7 mm',19,INK,600)
    b.text(427,674,'r = R (3 − √5) / 2',19,INK,600)
    b.text(809,674,'θ = k × 36°,   k = 0, …, 9',19,INK,600)
    b.text(45,716,b.tr('从正上方起顺时针取点。k 为偶数时 ρ = R，为奇数时 ρ = r。','Work clockwise from the top. For even k use ρ = R. For odd k use ρ = r.'),16,MID,limit=709)
    b.text(45,752,b.tr('轮廓点','Vertex')+'    (x + ρ sin θ,  y − ρ cos θ)',19,INK,600)
    b.footer('外接圆半径根据原图拟合。圆规开度 AP 等于正五边形边长，五个外顶点相隔 72°。','The radius is fitted to the design. AP gives the side of the regular pentagon. Its five tips are 72° apart.')

def register_fonts(filename,text):
    from fontTools.ttLib import TTFont as OpenType
    from fontTools import subset
    from fontTools.varLib.instancer import instantiateVariableFont
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfbase.pdfmetrics import registerFont
    font=OpenType(filename,recalcTimestamp=False)
    wanted=set(text)
    missing=wanted-{chr(k) for k in font.getBestCmap()}
    if missing:raise ValueError('Font lacks characters '+repr(missing))
    part=subset.Subsetter()
    part.populate(text=''.join(sorted(wanted)))
    part.subset(font)
    for weight in (400,600,700):
        scaled=instantiateVariableFont(font,{'wght':weight},inplace=False)
        name='NotoSC'+str(weight)
        names=scaled['name']
        for record in names.names:
            if record.nameID in (1,4,6):
                record.string=name.encode(record.getEncoding())
        f=BytesIO()
        scaled.save(f)
        f.seek(0)
        registerFont(TTFont(name,f))

def plates(font):
    OUT.mkdir(exist_ok=True)
    boards=[]
    for lang in ('zh','en'):
        for index,draw in enumerate((proportions,layout,construction),1):
            b=Board(lang)
            draw(b)
            b.svg(OUT/f'0{index}-{draw.__name__}.{lang}.svg')
            boards.append(b)
    if not font:
        return
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.lib.pagesizes import A4,landscape
    register_fonts(font,' '.join(t for b in boards for t in b.labels))
    for index,lang in enumerate(('zh','en')):
        c=Canvas(str(OUT/f'construction.{lang}.pdf'),pagesize=landscape(A4),
                 pageCompression=1,invariant=1,initialFontName='NotoSC400')
        c.setTitle('51 星美国旗 | 比例与尺规作图' if lang=='zh' else '51-star U.S. flag | Construction sheets')
        c.setAuthor('ousinnu')
        c.setCreator('51-star-flag')
        for b in boards[index*3:index*3+3]:
            c.bookmarkPage(b.labels[0])
            c.addOutlineEntry(b.labels[1],b.labels[0])
            b.pdf(c)
        c.save()

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf-font',type=Path,help='Also generate PDFs from a Noto Sans SC variable TTF.')
    plates(parser.parse_args().pdf_font)
