"""Test the proper-short-span repair against finite rational recurrences.

Enumerate normal binary prefixes of length 2h, extend their unique rational
order-h recurrence while binary, and evaluate the source-zero boundary at
the actual rational multipliers. This is not an ordinary-source exclusion.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm
import json
import sys
import time
from flint import fmpz_mat

HERE = Path(__file__).resolve().parents[1] / "output"
from common import require


def boundary(word,f,p,q):
    h=len(f)-1
    rho=F(p,q)
    aa=[rho**r for r in range(h+1)]
    bb=[F(0)]
    for e in word[:h]:bb.append((p*bb[-1]+(p-q)*e)/q)
    alpha=sum(v*a for v,a in zip(f,aa))
    eta=sum(v*b for v,b in zip(f,bb))
    if alpha==0:return None
    y0=-eta/alpha
    if y0<=0:return None
    ys=[y0]
    for e in word:ys.append((p*ys[-1]+(p-q)*e)/q)
    require(sum(f[r]*ys[r] for r in range(h+1))==0,'positive rational zero')
    require(all(sum(f[r]*ys[j+r] for r in range(h+1))==0
                for j in range(len(word)-h+1)),'whole zero-source recurrence')
    D=y0.denominator
    odd_path=all(y.denominator%2 for y in ys)
    return dict(p=p,q=q,y0=str(y0),y0_ge_1=y0>=1,denominator_odd=D%2==1,
                all_endpoints_odd_denominator=odd_path,ordinary_all=all(y.denominator==1 for y in ys),
                alpha=str(alpha),eta=str(eta))


first=int(sys.argv[1]) if len(sys.argv)>1 else 1
last=int(sys.argv[2]) if len(sys.argv)>2 else 8
destination='normal_recurrences.json' if (first,last)==(1,8) else f'normal_recurrences_{first}_{last}.json'
out=[]
for h in range(first,last+1):
    started=time.monotonic()
    stats=dict(h=h,normal=0,binary_through_3h=0,nonperiodic_continuation=0,
               positive_boundaries=0,positive_ge_1=0,odd_endpoint_boundaries=0,
               ordinary_boundaries=0,examples=[])
    for mask in range(1<<(2*h)):
        word=[(mask>>i)&1 for i in range(2*h)]
        H=fmpz_mat([[word[i+j] for j in range(h)] for i in range(h)])
        if H.det()==0:continue
        stats['normal']+=1
        sol=H.solve(fmpz_mat([[-word[i+h]] for i in range(h)]))
        coeff=[F(str(sol[i,0])) for i in range(h)]+[F(1)]
        D=1
        for a in coeff:D=lcm(D,a.denominator)
        f=[int(D*a) for a in coeff]
        g=0
        for a in f:g=gcd(g,a)
        f=[a//g for a in f]
        failed=False
        # Record long binary paths separately from those which soon leave.
        while len(word)<3*h:
            v=-sum(coeff[j]*word[len(word)-h+j] for j in range(h))
            if v not in [0,1]:failed=True;break
            word.append(int(v))
        if failed:continue
        stats['binary_through_3h']+=1
        seen={tuple(word[i:i+h]) for i in range(len(word)-h)}
        extended=word[:]
        eventually_periodic=False
        while len(extended)<h*h+3*h+10:
            state=tuple(extended[-h:])
            if state in seen:eventually_periodic=True;break
            seen.add(state)
            v=-sum(coeff[j]*extended[len(extended)-h+j] for j in range(h))
            if v not in [0,1]:break
            extended.append(int(v))
        if not eventually_periodic:stats['nonperiodic_continuation']+=1
        for p,q in [(9,8),(243,128),(2187,2048),(3,2)]:
            b=boundary(word,f,p,q)
            if b is None:continue
            stats['positive_boundaries']+=1
            stats['positive_ge_1']+=b['y0_ge_1']
            stats['odd_endpoint_boundaries']+=b['all_endpoints_odd_denominator']
            stats['ordinary_boundaries']+=b['ordinary_all']
            if len(stats['examples'])<12 or b['y0_ge_1']:
                stats['examples'].append(dict(word=''.join(map(str,word)),polynomial=f,
                                               binary_extension=len(extended),boundary=b))
    stats['seconds']=round(time.monotonic()-started,3)
    out.append(stats)
    (HERE/destination).write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in stats.items() if k!='examples'}),flush=True)
