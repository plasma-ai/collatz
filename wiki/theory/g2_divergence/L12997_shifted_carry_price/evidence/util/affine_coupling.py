"""Exact coupled residual/core prices for the retained unchanged-root blocks."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

def need(p,msg):
    if not p:
        raise ArithmeticError(msg)

def core(z):
    for p in (2,3):
        while z % p == 0:
            z //= p
    return z

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
asset=ROOT/'wiki/theory/g2_divergence/L12993_paid_affine_return_blocks/evidence/assets/affine_blocks.json'
data=json.loads(asset.read_text())
n=data['source']
xs=[n]
ps=[F(1)]
for t in range(149):
    x=xs[-1]
    xs.append((3*x+1)//2 if x%2 else x//2)
    ps.append(ps[-1]*F(3 if x%2 else 1,2))
out=[]
for schedule in data['schedules']:
    qs=[F(A*n+B,A) for A,B in schedule['originals']]
    for i,t in enumerate(schedule['cuts']):
        ratio=qs[i+1]/qs[i]
        R,S=ratio.numerator,ratio.denominator
        D=abs(R-S)
        need(gcd(D,6)==1,'near defect has no native factor')
        gap=ps[t]*abs(qs[i+1]-qs[i])
        I=core(R)*core(S)
        J=ps[t]*qs[i]*F(core(R)*core(S)*core(D),S)
        need(J==gap*I,'exact coupled price')
        need(J**16<=xs[t]**15,'fixed eta price')
        out.append(dict(t=t,ratio=str(ratio),relative_gap=str(gap/xs[t]),
                        core_product=I,relative_price=str(J/xs[t])))
(OUT/'affine_coupling.json').write_text(json.dumps(out,indent=2)+'\n')
print('All six edge occurrences pass the exact coupled residual/core price.')
print([(r['t'],r['core_product']) for r in out])
