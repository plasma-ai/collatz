"""Exact full-price failure of the specified depth-12 sparse shortcut family.

Target is only the retained atom 63728127 at age 275. The finite family
chooses every predecessor merging into a source prefix in at most 12 steps,
with a strictly earlier total clock; all other reference originals stop at
clock zero. This is not the complete stopped-reference cone.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json
E=63728127;K=25;H=275;R=12;S=1<<100
def check(p,msg):
    if not p:raise ArithmeticError(msg)
def step(x):return (3*x+1)//2 if x&1 else x//2
@lru_cache(None)
def root(o,t):
    num=3**o;den=2**t;r=isqrt(isqrt(num*S**4//den))
    check(r**4*den<=num*S**4<(r+1)**4*den,'root enclosure')
    return r,r+1
xs=[E];os=[0]
for _ in range(H):os.append(os[-1]+(xs[-1]&1));xs.append(step(xs[-1]))
Y=xs[-1];chosen={}
for a in range(1,H+1):
    tree={xs[a]:0}
    for r in range(min(R,a-1)+1):
        for z,o in tree.items():
            relative4=F(2**a*3**o,2**r*3**os[a]);c=H-a+r
            if z not in chosen or relative4>chosen[z][0]:chosen[z]=(relative4,c)
        if r<min(R,a-1):
            nxt={}
            for y,o in tree.items():
                nxt[2*y]=o
                if y%3==2:nxt[(2*y-1)//3]=o+1
            tree=nxt
groups=defaultdict(list)
for z,(_,c) in chosen.items():groups[z.bit_length()-1].append((z,c))
target_lo=F(root(os[-1],H)[0],S*2**K)
prefix_lo=F(sum(root(os[t],t)[0] for t in range(H)),S*2**K)
rows=[]
for J,items in groups.items():
    mass_hi=0;prefix_hi=0
    for z,c in items:
        x=z;o=0
        for t in range(c):
            prefix_hi+=root(o,t)[1];o+=x&1;x=step(x)
        check(x==Y and c<H,'actual guarded retarded predecessor')
        mass_hi+=root(o,c)[1]
    mass_hi=F(mass_hi,S*2**J);prefix_hi=F(prefix_hi,S*2**J)
    check(prefix_hi<1,'every specified sparse-column prefix credit is below one')
    lower=prefix_lo+target_lo*(400-prefix_hi)/mass_hi
    rows.append({'J':J,'sources':len(items),'prefix_upper':str(prefix_hi),
                 'full_cost_lower':str(lower),'full_cost_lower_diagnostic':float(lower)})
best=min(rows,key=lambda r:F(r['full_cost_lower']))
check(F(best['full_cost_lower'])>824,'no positive mixture of this finite column family pays 400 or 128')
out={'E':E,'H':H,'R':R,'endpoint':Y,'candidate_integers':len(chosen),
     'best_lower_bound':best,'columns':rows,
     'scope':'this sparse finite family only; no assertion about all stopped clocks or deeper mergers'}
print(json.dumps({k:v for k,v in out.items()if k!='columns'}))
