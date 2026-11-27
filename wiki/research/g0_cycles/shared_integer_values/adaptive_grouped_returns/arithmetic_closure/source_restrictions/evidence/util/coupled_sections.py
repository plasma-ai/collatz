"""Intersect actual cross-content path sections with the same word's prefix.

The prefix is exactly the four specified returns, with ordinary candidate
M modulo 2**45. No content or congruence from a different source is used.
"""
import argparse
import json
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
REPO = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').exists())
BASE = Path(__file__).resolve().parents[1]
OUT = BASE/'output'
OUT.mkdir(exist_ok=True)
MATCHED = REPO/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence'

parser=argparse.ArgumentParser()
parser.add_argument('--stem',default='coprime_tail')
args=parser.parse_args()
root=OUT
source=json.loads((root/(args.stem+'.json')).read_text())
rows=json.loads((root/(args.stem+'_sections.json')).read_text())['large']
M=source['candidate']
L0=2**45


def need(ok,label):
    if not ok:raise ArithmeticError(label)


def crt(a,m,b,n):
    g=gcd(m,n)
    if (b-a)%g:return None
    step=lcm(m,n)
    k=((b-a)//g)*pow(m//g,-1,n//g)%(n//g)
    return ((a+m*k)%step,step)


out=[]
combined=(M,L0)
for row in rows:
    if row['kind']!='line':
        out.append(dict(j=row['j'],edge=row['edge'],prime=row['prime'],kind=row['kind']))
        combined=None
        continue
    x,y=row['base'];dx,dy=row['direction']
    h,dh=row['image']
    H=F(row['H'])
    need((M-x)%dx!=0,'candidate fails this actual cross section')
    need(2*abs(H)<abs(F(dh,dx))*L0,'strict prefix margin')
    refined=crt(x,dx,M,L0)
    if refined is None:
        out.append(dict(j=row['j'],edge=row['edge'],prime=row['prime'],kind='empty'))
        combined=None
        continue
    bx,dd=refined
    need((bx-x)%dx==0 and dd%dx==0,'integer section refinement')
    by=y+dy*((bx-x)//dx)
    ddy=dy*(dd//dx)
    hh=h+dh*((bx-x)//dx)
    ddh=dh*(dd//dx)
    rho=hh%abs(ddh)
    gap=min(rho,abs(ddh)-rho) if rho else abs(ddh)
    need(rho!=0 and abs(H)<gap,'strict nonzero image certificate')
    need(bx>source['U_floor'],'refined least ordinary residue exceeds U')
    out.append(dict(j=row['j'],edge=row['edge'],prime=row['prime'],kind='line',
                    base=[bx,by],direction=[dd,ddy],image=[hh,ddh],gap=gap,
                    H=str(H),strict=True))
    if combined is not None:combined=crt(*combined,x,dx)
result=dict(word=source['word'],candidate=M,prefix_modulus=L0,
            U_floor=source['U_floor'],refined_sections=out,
            combined_class=combined)
(root/(args.stem+'_coupled.json')).write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
