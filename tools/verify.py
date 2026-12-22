"""Check the delivered paths and tables independently of the generator. Python 3.9+."""
from collections import Counter
from itertools import combinations
import csv
from fractions import Fraction
import json
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path
import re
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
ART=ROOT/'artwork'
DATA=ROOT/'data'
W,H,U,V,S,R=259350,136500,103740,73500,10500,4204.2
P,Q=10374,6125
EPS=1e-7

def table(name):
    with (DATA/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))

def poly(element):
    return [tuple(map(float,t.split(','))) for t in element.get('points').split()]

def coords(points,ref,tolerance=EPS):
    assert len(points)==len(ref)
    for (x,y),(a,b) in zip(points,ref):
        assert hypot(x-a,y-b)<tolerance,(x,y,a,b)

def check():
    if not __debug__:
        raise RuntimeError('Run without Python optimization to enable assertions.')
    spec=json.loads((DATA/'flag.json').read_text(encoding='utf-8'))
    assert spec['flag']==dict(width=W,height=H,stripes=13,stripe_height=S,red_stripes=list(range(1,14,2)))
    assert spec['star']['outer_radius']==R and abs(spec['star']['inner_radius']-R*cos(2*pi/5)/cos(pi/5))<EPS
    assert spec['sRGB']=={'red':'#B32134','blue':'#3B3B6D','white':'#FFFFFF'}
    c=spec['canton']
    assert [c[key] for key in ['width','height','p','q','count']]==[U,V,P,Q,51]
    assert c['columns']==[6,5,6]*3
    assert W*10==19*H and U*5==W*2 and V==7*S and 13*S==H
    assert Fraction(str(spec['star']['diameter']))/H == Fraction(77,1250)
    assert Fraction(str(R))*2/H == Fraction(77,1250)
    assert spec['star']['outer_exact']=='77*H/2500'
    assert U==10*P and V==12*Q
    rows=table('centers.csv')
    verts=table('vertices.csv')
    assert len(rows)==len(spec['centers'])==51 and len(verts)==510
    assert [int(r['id']) for r in rows]==list(range(1,52))
    seen=set()
    polygons=[]
    for n,(row,js) in enumerate(zip(rows,spec['centers'])):
        assert {k:int(row[k]) for k in ('id','block','i','j','x','y')}==js
        i,j,x,y=[js[k] for k in ('i','j','x','y')]
        assert js['block']==n//17+1==(i-1)//3+1
        assert 0<i<10 and 0<j<12 and j%2==(i%3!=2)
        assert x==i*P and y==j*Q
        assert Fraction(row['x_over_H'])==Fraction(x,H)
        assert Fraction(row['y_over_H'])==Fraction(y,H)
        assert abs(float(row['x_mm'])-x/1050)<1e-9 and abs(float(row['y_mm'])-y/1050)<1e-9
        assert min(x,y,U-x,V-y)>R
        seen.add((x,y))
        vs=verts[n*10:n*10+10]
        vsxy=[]
        for k,v in enumerate(vs):
            assert int(v['id'])==n+1 and int(v['k'])==k
            assert v['kind']==('valley' if k%2 else 'tip')
            X,Y=float(v['x']),float(v['y'])
            r=R*cos(2*pi/5)/cos(pi/5) if k%2 else R
            coords([(X,Y)],[(x+r*sin(k*pi/5),y-r*cos(k*pi/5))])
            coords([(float(v['x_mm']),float(v['y_mm']))],[(X/1050,Y/1050)],1e-9)
            vsxy.append((X,Y))
        polygons.append(vsxy)
    assert len(seen)==51 and (U//2,V//2) in seen
    assert seen=={(U-x,y) for x,y in seen}=={(x,V-y) for x,y in seen}
    assert [Counter(x for x,y in seen)[i*P] for i in range(1,10)]==[6,5,6]*3
    assert min(hypot(x-u,y-v) for (x,y),(u,v) in combinations(seen,2))==P>2*R
    for name in ('flag','flag-layered','flag-outline','canton','stars'):
        svg=ET.parse(ART/(name+'.svg')).getroot()
        assert svg.get('viewBox')==('0 0 103740 73500' if name in ('canton','stars') else '0 0 259350 136500')
        stars=svg.findall('.//{*}polygon')
        assert len(stars)==51
        for k,(pg,ref) in enumerate(zip(stars,polygons)):
            assert pg.get('id')==f'star-{k+1:02}'
            coords(poly(pg),ref)
    for name in ('flag','flag-layered','flag-compact'):
        root=ET.parse(ART/(name+'.svg'))
        bands=root.findall('.//{*}rect[@fill="#B32134"]')
        assert [(int(t.get('y')),int(t.get('height')),int(t.get('width'))) for t in bands]==[(s*S,S,W) for s in range(0,13,2)]
        blue=root.findall('.//{*}rect[@fill="#3B3B6D"]')
        assert len(blue)==1 and int(blue[0].get('width'))==U and int(blue[0].get('height'))==V
    compact=ET.parse(ART/'flag-compact.svg').getroot()
    ids={a.get('id'):a for a in compact.iter() if a.get('id')}
    def expand(a,x,y):
        if a.tag.endswith('}use'):
            ref=a.get('{http://www.w3.org/1999/xlink}href')[1:]
            yield from expand(ids[ref],x+int(a.get('x',0)),y+int(a.get('y',0)))
        elif a.tag.endswith('}polygon'):
            yield [(u+x,v+y) for u,v in poly(a)]
        elif not a.tag.endswith('}defs'):
            for child in a:
                yield from expand(child,x,y)
    expanded=list(expand(compact,0,0))
    assert len(expanded)==51
    for one,other in zip(expanded,polygons):coords(one,other)
    eps=(ART/'flag.eps').read_text(encoding='ascii')
    assert len(re.findall('translate star grestore',eps))==51
    dxf=(ART/'canton-mm.dxf').read_text(encoding='ascii').splitlines()
    polylines=[]
    for code,value in zip(dxf[::2],dxf[1::2]):
        if code=='0':
            if value=='POLYLINE':polylines.append([])
            state=value
        if state=='POLYLINE' and code=='70':assert value=='1'
        if state=='VERTEX':
            if code=='10':xx=float(value)
            elif code=='20':polylines[-1].append((xx,float(value)))
    assert len(polylines)==52 and len(polylines[0])==4
    for path,ref in zip(polylines[1:],polygons):coords(path,[(x/1050,(V-y)/1050) for x,y in ref],1e-9)
    plates=sorted((ROOT/'drawings').glob('*.svg'))
    assert len(plates)==3
    for plate in plates:
        svg=ET.parse(plate).getroot()
        assert svg.get('viewBox')=='0 0 1188 840'
        labels=[t.text for t in svg.findall('.//{*}text')]
        assert all(not re.search(r'(?<![a-z])mm\b',t,re.I) for t in labels),plate
        if '02-layout' in plate.name:
            centers=svg.findall('.//{*}circle[@fill="#B32134"]')
            observed=[(float(e.get('cx')),float(e.get('cy'))) for e in centers]
            expected=[(85+711.36*int(row['x'])/U,183+504*int(row['y'])/V) for row in rows]
            coords(observed,expected)
            assert 'p = U / 10 = 19H / 250' in labels and 'q = V / 12 = 7H / 156' in labels
            stars=svg.findall('.//{*}polygon[@fill="#FFFFFF"]')
            assert len(stars)==len(expected)
            for shape,(x,y) in zip(stars,expected):
                assert abs(y-poly(shape)[0][1]-R*504/V)<EPS
    for md in ROOT.rglob('*.md'):
        if set(md.parts)&{'.git','.venv'}:continue
        for link in re.findall(r'\]\(([^)]+)\)',md.read_text(encoding='utf-8')):
            if not link.startswith(('https://','http://','#')):
                assert (md.parent/link.split('#')[0]).is_file(),link
    print('OK: 51 centers, two symmetry axes, 510 vertices, 13 stripes, 0.0616H star diameter, SVG, EPS, DXF, drawing grids and local links.')

if __name__=='__main__':
    check()
