"""Build artwork and tables, with no system fonts, web calls or external artwork."""
import argparse
import csv
from fractions import Fraction
import json
from math import ceil
from pathlib import Path
from geometry import (S,H,W,U,V,P,Q,K,R,INNER,PER_MM,RED,BLUE,WHITE,LAYOUT,
                      STARS,star,num,points)

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT/'artwork'
DATA = ROOT/'data'
TITLE = '51-Star American Flag Design | The 6-5-6 Pattern'
INK = 'http://www.inkscape.org/namespaces/inkscape'

def write(path,lines):
    path.write_text('\n'.join(lines)+'\n',encoding='utf-8')

def stripes(red=RED):
    return [f'<rect width="{W}" height="{H}" fill="{WHITE}"/>',
            *[f'<rect id="red-{1+n//2}" y="{n*S}" width="{W}" height="{S}" fill="{red}"/>'
              for n in range(0,13,2)]]

def svg(kind):
    """Each plain star is a separately addressable, non-self-intersecting path."""
    is_canton = kind in ('canton','stars')
    w,h = (U,V) if is_canton else (W,H)
    layered = kind=='flag-layered'
    compact = kind=='flag-compact'
    outline = kind=='flag-outline'
    title = {'canton':'Blue canton with 51 stars','stars':'51 white stars on a transparent field',
             'flag-outline':'51-Star American Flag Outline'}.get(kind,TITLE)
    extra = f' xmlns:inkscape="{INK}"' if layered else ''
    if compact:
        extra+=' xmlns:xlink="http://www.w3.org/1999/xlink"'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg"{extra} viewBox="0 0 {w} {h}" '
           f'width="{num(w/105)}" height="{num(h/105)}" role="img" aria-labelledby="title desc">',
           f'<title id="title">{title}</title>',
           '<desc id="desc">Nine columns of equal, upright stars. The sequence 6, 5, 6 repeats three times.</desc>']
    def begin(name,label,attributes=''):
        attr = f' inkscape:groupmode="layer" inkscape:label="{label}"' if layered else ''
        out.append(f'<g id="{name}"{attr}{attributes}>')
    if outline:
        out += [f'<rect width="{W}" height="{H}" fill="{WHITE}"/>',
                '<g fill="none" stroke="#111111" stroke-width="135" stroke-linejoin="round">',
                f'<rect x="67.5" y="67.5" width="{W-135}" height="{H-135}"/>',
                f'<path d="M {U} 0 V {V} H 0"/>']
        out += [f'<path d="M {U if n<7 else 0} {S*n} H {W}"/>' for n in range(1,13)]
    else:
        if not is_canton:
            begin('stripes','01  Stripes')
            out.extend(stripes())
            out.append('</g>')
        if kind!='stars':
            begin('union','02  Canton')
            out.extend([f'<rect width="{U}" height="{V}" fill="{BLUE}"/>','</g>'])
    if compact:
        out.append('<defs>')
        out.append(f'<polygon id="s" fill="white" points="{points(star())}"/>')
        for name,start in [('six',1),('five',2)]:
            out.append(f'<g id="{name}">')
            out.extend(f'<use xlink:href="#s" y="{j*Q}"/>' for j in range(start,12,2))
            out.append('</g>')
        out.extend(['<g id="seventeen">',f'<use xlink:href="#six" x="{P}"/>',
                    f'<use xlink:href="#five" x="{2*P}"/>',f'<use xlink:href="#six" x="{3*P}"/>',
                    '</g>','</defs>'])
        out.extend(f'<use xlink:href="#seventeen" x="{3*b*P}"/>' for b in range(3))
    else:
        for b in range(3):
            begin(f'block-{b+1}',f'0{b+3}  Block {b+1}   6-5-6','' if outline else ' fill="#FFFFFF"')
            for c in range(3*b+1,3*b+4):
                out.append(f'<g id="column-{c}">')
                for n,(i,j,x,y) in enumerate(STARS,1):
                    if i==c:
                        out.append(f'  <polygon id="star-{n:02}" points="{points(star(x,y))}"/>')
                out.append('</g>')
            out.append('</g>')
    if outline:
        out.append('</g>')
    out.append('</svg>')
    write(ART/f'{kind}.svg',out)

def spec():
    rows=[]
    vertices=[]
    for n,(i,j,x,y) in enumerate(STARS,1):
        rows.append(dict(id=n,block=1+(i-1)//3,i=i,j=j,x=x,y=y,
                         x_over_H=str(Fraction(x,H)),y_over_H=str(Fraction(y,H)),
                         x_mm=num(x/PER_MM),y_mm=num(y/PER_MM)))
        for k,(vx,vy) in enumerate(star(x,y)):
            vertices.append(dict(id=n,k=k,kind='tip' if k%2==0 else 'valley',
                                 x=num(vx),y=num(vy),x_mm=num(vx/PER_MM),y_mm=num(vy/PER_MM)))
    for file,entries in [('centers',rows),('vertices',vertices)]:
        with (DATA/f'{file}.csv').open('w',encoding='utf-8',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(entries[0]),lineterminator='\n')
            writer.writeheader()
            writer.writerows(entries)
    payload={
      'title':TITLE,'status':'independent proposal','revision':2,
      'reference':{'source':'Executive Order 10834, attachment',
                   'url':'https://uscode.house.gov/us/usc/t4/s1/',
                   'scope':'Flag aspect ratio, stripe height, canton dimensions and star diameter',
                   'proposal':'51 star centers in three identical groups of 6, 5 and 6'},
      'proportions':{'flag_width':'19*H/10','stripe_height':'H/13','canton_width':'2*W/5',
                     'canton_height':'7*H/13','diameter':'77*H/1250',
                     'horizontal_step':'U/10','vertical_step':'V/12',
                     'normalized_centers':['i/10','j/12']},
      'coordinates':{'origin':'top left of the flag and canton','x':'right','y':'down',
                     'base_unit':'1/136500 of flag height','example_units_per_mm':PER_MM,
                     'mm_fields':'247 x 130 mm example, rounded to 9 decimal places',
                     'star_id_order':'columns from left to right, top to bottom within a column',
                     'dxf':'canton lower-left origin, x right, y up, millimeters'},
      'flag':{'width':W,'height':H,'stripes':13,'stripe_height':S,'red_stripes':[1,3,5,7,9,11,13]},
      'canton':{'width':U,'height':V,'columns':LAYOUT,'p':P,'q':Q,'grid_divisions':[10,12],
                'six_star_columns':[1,3,4,6,7,9],'five_star_columns':[2,5,8],
                'axes':{'x':U//2,'y':V//2},'count':len(rows)},
      'star':{'diameter':K,'outer_radius':R,'outer_exact':'77*H/2500','inner_radius':round(INNER,12),
              'inner_exact':'R*(3-sqrt(5))/2','k':'0..9 clockwise from the top',
              'rho':'R if k is even, r otherwise','vertex':'(x+rho*sin(k*pi/5), y-rho*cos(k*pi/5))',
              'orientation':'One point straight up. Every star has the same size.'},
      'sRGB':{'red':RED,'blue':BLUE,'white':WHITE},
      'centers':[{'id':a['id'],'block':a['block'],'i':a['i'],'j':a['j'],'x':a['x'],'y':a['y']} for a in rows]
    }
    (DATA/'flag.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def eps():
    k = 72/25.4/PER_MM
    lines=['%!PS-Adobe-3.0 EPSF-3.0',f'%%Title: {TITLE}',
           f'%%BoundingBox: 0 0 {ceil(k*W)} {ceil(k*H)}',
           f'%%HiResBoundingBox: 0 0 {num(k*W)} {num(k*H)}',
           '%%LanguageLevel: 2','%%Pages: 1','%%EndComments','gsave',
           f'0 {num(k*H)} translate',f'{k:.15f} {-k:.15f} scale']
    def color(h):
        lines.append(' '.join(num(int(h[t:t+2],16)/255) for t in (1,3,5))+' setrgbcolor')
    color(WHITE)
    lines.append(f'0 0 {W} {H} rectfill')
    color(RED)
    lines.extend(f'0 {n*S} {W} {S} rectfill' for n in range(0,13,2))
    color(BLUE)
    lines.append(f'0 0 {U} {V} rectfill')
    color(WHITE)
    lines.append('/star {newpath')
    for k,(x,y) in enumerate(star()):
        lines.append(f'{num(x)} {num(y)} '+('lineto' if k else 'moveto'))
    lines.append('closepath fill} bind def')
    lines.extend(f'gsave {x} {y} translate star grestore' for _,_,x,y in STARS)
    lines+=['grestore','showpage','%%EOF']
    write(ART/'flag.eps',lines)

def dxf():
    # A minimal R12 ASCII file. A separate registration frame can be turned off.
    items=[]
    def add(*values):
        items.extend(str(v) for v in values)
    add(0,'SECTION',2,'HEADER',9,'$ACADVER',1,'AC1009',9,'$EXTMIN',10,0,20,0,30,0,
        9,'$EXTMAX',10,num(U/PER_MM),20,num(V/PER_MM),30,0,0,'ENDSEC')
    add(0,'SECTION',2,'TABLES',0,'TABLE',2,'LTYPE',70,1,0,'LTYPE',2,'CONTINUOUS',70,0,
        3,'Solid line',72,65,73,0,40,0,0,'ENDTAB',0,'TABLE',2,'LAYER',70,3)
    for label,col in [('0',7),('FRAME_MM',5),('STARS_MM',7)]:
        add(0,'LAYER',2,label,70,0,62,col,6,'CONTINUOUS')
    add(0,'ENDTAB',0,'ENDSEC',0,'SECTION',2,'ENTITIES')
    def poly(layer,pts):
        add(0,'POLYLINE',8,layer,66,1,10,0,20,0,30,0,70,1)
        for x,y in pts:
            add(0,'VERTEX',8,layer,10,num(x/PER_MM),20,num((V-y)/PER_MM),30,0)
        add(0,'SEQEND',8,layer)
    poly('FRAME_MM',[(0,0),(U,0),(U,V),(0,V)])
    for _,_,x,y in STARS:
        poly('STARS_MM',star(x,y))
    add(0,'ENDSEC',0,'EOF')
    (ART/'canton-mm.dxf').write_bytes(('\r\n'.join(items)+'\r\n').encode('ascii'))

def flag_pdf():
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.lib.colors import HexColor
    from reportlab.lib.units import mm
    k=mm/PER_MM
    c=Canvas(str(ART/'flag.pdf'),pagesize=(W*k,H*k),pageCompression=1,invariant=1)
    c.setTitle(TITLE)
    c.setAuthor('ousinnu')
    c.setCreator('51-star-flag')
    c.setFillColor(HexColor(WHITE))
    c.rect(0,0,W*k,H*k,stroke=0,fill=1)
    c.setFillColor(HexColor(RED))
    for n in range(0,13,2):
        c.rect(0,n*S*k,W*k,S*k,stroke=0,fill=1)
    c.setFillColor(HexColor(BLUE))
    c.rect(0,(H-V)*k,U*k,V*k,stroke=0,fill=1)
    c.setFillColor(HexColor(WHITE))
    for _,_,cx,cy in STARS:
        path=c.beginPath()
        for n,(x,y) in enumerate(star(cx,cy)):
            (path.lineTo if n else path.moveTo)(k*x,k*(H-y))
        path.close()
        c.drawPath(path,stroke=0,fill=1)
    c.showPage()
    c.save()

def build(with_pdf=False):
    ART.mkdir(exist_ok=True)
    DATA.mkdir(exist_ok=True)
    for kind in ('flag','flag-layered','flag-compact','flag-outline','canton','stars'):
        svg(kind)
    eps()
    dxf()
    spec()
    if with_pdf:
        flag_pdf()

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf',action='store_true',help='Also create the 247 by 130 mm PDF using ReportLab.')
    build(parser.parse_args().pdf)
