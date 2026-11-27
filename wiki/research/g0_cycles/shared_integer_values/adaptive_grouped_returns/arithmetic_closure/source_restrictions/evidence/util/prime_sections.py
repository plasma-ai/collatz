"""Exact image sections using certified prime divisors of actual contents."""
import argparse
import json
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path
REPO = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').exists())
BASE = Path(__file__).resolve().parents[1]
OUT = BASE/'output'
OUT.mkdir(exist_ok=True)
MATCHED = REPO/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence'
import gmpy2 as gp
sys.path.insert(0,str(MATCHED))
from util.images import image_modulus,section
from util.sources import physical,Table,need

parser=argparse.ArgumentParser()
parser.add_argument('--stem',default='compressed_test')
args=parser.parse_args()


def image_section(match,inc,gs,path,M,Y):
    lat=image_modulus((F(2),F(1)),match,inc,gs)
    if lat['inconsistent']:
        return dict(kind='empty_endpoint')
    p,t,c=path
    bx,by=lat['base'];a,b,d,e=lat['matrix']
    u,v=-p*a+t*d,-p*b+t*e
    rhs=c+p*bx-t*by
    h,ss,zz=map(int,gp.gcdext(u,v))
    if rhs%h:
        return dict(kind='empty_path')
    n=rhs//h
    x0,y0=bx+(a*ss+b*zz)*n,by+(d*ss+e*zz)*n
    dx,dy=(a*v-b*u)//h,(d*v-e*u)//h
    if dx<0:dx,dy=-dx,-dy
    sh=x0//dx;x0-=sh*dx;y0-=sh*dy
    aa,bb,cc=map(F,lat['form'])
    h0,dh=aa*x0+bb*y0+cc,aa*dx+bb*dy
    need(h0.denominator==dh.denominator==1,'integral image')
    h0,dh=int(h0),int(dh)
    residue=h0%abs(dh) if dh else h0
    gap=(min(residue,abs(dh)-residue) if residue else abs(dh)) if dh else abs(h0)
    H=aa*M+bb*Y+cc
    need(-p*x0+t*y0==c and -p*dx+t*dy==0,'complete path line')
    return dict(kind='line',base=[x0,y0],direction=[dx,dy],image=[h0,dh],
                gap=gap,zero_allowed=residue==0,H=str(H),
                strict=abs(H)<gap and (H!=0 or residue!=0))


es=[];opp=[];matches=[]
for b,a in enumerate((3,5,4,0)):
    es += [1]*a+([3,1,2,1] if b%2==0 else [1,2,1,5])
    opp += [1]*a+([1,2,1,5] if b%2==0 else [3,1,2,1])
    ms=[(F(2),F(1))]*(a+1)+[(F(8),F(1)),(F(4),F(-1)),(F(8),F(-3))]
    if b%2:ms=[(1/u,-v/u) for u,v in ms]
    matches+=ms
matches.append((F(2),F(1)))
M=6718442632655
paths=[(1,1,0)];xs=[M]
for f in es:
    p,t,c=paths[-1]
    paths.append((3*p,t*2**f,3*c+t))
    xs.append((3*xs[-1]+1)>>f)
hits=json.loads((OUT/(args.stem+'.json')).read_text())['cross_divisor_hits']
large=[]
for hit in hits:
    j,prime=hit['j'],hit['prime']
    gs=[1,1,1,1]
    gs[hit['edge']-1]=prime
    inc=(1,es[j-1]%2,1,opp[j-1]%2)
    rec=image_section(matches[j],inc,tuple(gs),paths[j],M,xs[j])
    rec.update(j=j,edge=hit['edge'],prime=prime,contents=gs,D_mod_p=hit['D_mod_p'])
    large.append(rec)

words=json.loads((MATCHED/'assets/words.json').read_text())
t=Table(physical(words['coprime_contents_61']))
t.rotate(min(range(t.m),key=lambda i:t.ns[i]))
small=section(t,0,5)
aa,bb,cc=map(F,small['old']['image']['form'])
need(aa*1487+bb*2825+cc==F(58872,7),'retained-source prime-seven value')
small_out=dict(contents=small['old']['contents'],base=small['base'],direction=small['direction'],
               image=small['image'],gap=small['gap'],candidate=1487,Y=2825,H='58872/7')
out=dict(large=large,retained_61=small_out)
(OUT/(args.stem+'_sections.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
