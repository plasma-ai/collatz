"""Exact sparse predecessor construction for individual retained atoms.

For each actual prefix state x_a, enumerate guarded r-step predecessors
with r<a and r<=R. They reach the final state at clock H-a+r<H. Group
these original integers by their actual dyadic source bands and use one
clock per integer. Every unlisted comparator integer has clock zero.
Finite integer-root bounds certify capacities; no full band claim follows.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json,sys
D=Path(__file__).resolve().parents[1]/'output';D.mkdir(exist_ok=True);S=1<<80
R=int(sys.argv[1]) if len(sys.argv)>1 else 12
def check(p,msg):
    if not p:raise ArithmeticError(msg)
@lru_cache(None)
def bounds(n,d):
    r=isqrt(isqrt(n*S**4//d))
    check(r**4*d<=n*S**4<(r+1)**4*d,'root bound')
    return r,r+1
def walk(E,H):
    xs=[E];os=[0]
    for _ in range(H):
        x=xs[-1];os.append(os[-1]+(x&1));xs.append((3*x+1)//2 if x&1 else x//2)
    return xs,os
def preds(tree):
    out={}
    for y,o in tree.items():
        out[2*y]=o
        if y%3==2:out[(2*y-1)//3]=o+1
    return out
cases=[(13,85),(20,85),(27,85),(31,85),(63728127,275),
       (81809,187),(319804831,308),((1<<10)-1,10),
       ((1<<13)-1,13),((1<<26)-1,26),((1<<26)-1,51),
       ((1<<65)-1,65),((1<<65)-1,90)]
results=[];witnesses=[]
for E,H in cases:
    K=E.bit_length()-1;xs,os=walk(E,H);Y=xs[-1]
    chosen={}
    for a in range(1,H+1):
        tree={xs[a]:0}
        for r in range(min(R,a-1)+1):
            for z,o in tree.items():
                ratio4=F(2**a*3**o,2**r*3**os[a])
                prev=chosen.get(z)
                if prev is None or ratio4>prev[0]:
                    chosen[z]=(ratio4,H-a+r,a,r,o)
            if r<min(R,a-1):tree=preds(tree)
    groups=defaultdict(list)
    for z,v in chosen.items():groups[z.bit_length()-1].append((z,v))
    capacities=[]
    for J,items in groups.items():
        lo=0;hi=0
        for z,(v,c,a,r,o) in items:
            ll,hh=bounds(v.numerator,v.denominator);lo+=ll;hi+=hh
        factor=F(2**K,2**J*S)
        capacities.append((factor*lo,factor*hi,J,items))
    lo,hi,J,items=max(capacities,key=lambda v:v[0])
    # Coefficient covers only 2^-K delta_E at H, not the whole beta_K.
    coeff=F((10**8*lo.denominator+lo.numerator-1)//lo.numerator,10**8)
    original_prefix=sum(bounds(3**os[t],2**t)[1] for t in range(H))
    pre=F(original_prefix,S*2**K)
    # A safe complete price ignores the available positive comparator credit.
    safe_cost=pre+400*coeff
    rec={'E':E,'K':K,'H':H,'R':R,'endpoint':Y,'predecessors_found':len(chosen),
         'best_band':J,'selected_predecessors':len(items),'capacity_lower':str(lo),
         'capacity_lower_diagnostic':float(lo),'coefficient':str(coeff),
         'original_prefix_upper_diagnostic':float(pre),
         'price_upper_without_credit_diagnostic':float(safe_cost),
         'pays_single_atom_budget_400':safe_cost<400}
    results.append(rec);print(json.dumps(rec),flush=True)
    if E in (63728127,81809,319804831) and safe_cost<400:
        witnesses.append({'E':E,'K':K,'H':H,'J':J,'numerator':coeff.numerator,
                          'denominator':coeff.denominator,
                          'stops':[[z,v[1]]for z,v in sorted(items)]})
(D/f'shortcut_capacity_r{R}.json').write_text(json.dumps(results,indent=2)+'\n')
(D/f'shortcut_witnesses_r{R}.json').write_text(json.dumps(witnesses,separators=(',',':'))+'\n')
