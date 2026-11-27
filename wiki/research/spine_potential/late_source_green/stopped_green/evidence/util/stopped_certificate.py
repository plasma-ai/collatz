"""Exact author check of the stopped-reference Green boundary witnesses.

Only rational weights and explicit integer stopping clocks are read. Every
reference original is kept, even if its boundary is irrelevant to the cover.
All prefix prices and quarter-powers are reconstructed with integer bounds.
No floating solver output, SciPy, convergence assumption or killed tail enters.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json
D=Path(__file__).resolve().parents[1]/'assets';S=1<<100;GAMMA=F(400)
def check(p,msg):
    if not p:raise ArithmeticError(msg)
@lru_cache(None)
def root(o,t):
    n=3**o;d=1<<t;r=isqrt(isqrt(n*S**4//d))
    check(r**4*d<=n*S**4<(r+1)**4*d,'fourth-root enclosure')
    return r
@lru_cache(None)
def paths(J,H):
    x=list(range(1<<J,1<<(J+1)));o=[0]*len(x);p=[0]*len(x)
    rows=[]
    for t in range(H+1):
        w=[root(v,t) for v in o]
        rows.append((x.copy(),w,p.copy()))
        if t<H:
            for i,y in enumerate(x):
                p[i]+=w[i];o[i]+=y&1;x[i]=(3*y+1)//2 if y&1 else y//2
    return rows
def bad_source(x):
    if x%2==0:return False
    n=0;y=x+1
    while y%2==0:n+=1;y//=2
    return ((3 if n%2 else 1)*y)%4==3
def law(J,taus,H,upper,source_kind='full'):
    saved=paths(J,H);den=S*(1<<J);mass=defaultdict(int);pref=0
    for i,t in enumerate(taus):
        if source_kind=='bad' and not bad_source((1<<J)+i):continue
        x,w,p=saved[t]
        mass[x[i]]+=w[i]+int(upper)
        pref+=p[i]+t*int(upper)
    return {x:F(w,den) for x,w in mass.items()},F(pref,den)
out=[]
manifest=json.loads((D/'stopped_witnesses.json').read_text())
for filename in manifest['files']:
    row=json.loads((D/filename).read_text())
    K,H=row['K'],row['H'];check(row['Gamma']==400,'Gamma')
    source_kind=row.get('source_kind','full');budget=F(row.get('budget',400))
    check(source_kind in ('full','bad'),'source kind')
    check(budget==(128 if source_kind=='bad' else 400),'source allocation')
    original,pre=law(K,[H]*(1<<K),H,True,source_kind)
    cover=defaultdict(F);cost=pre;csum=F(0);stopped_rows=[]
    for col in row['coefficients']:
        J=col['J'];a=F(col['numerator'],col['denominator'])
        check(a>0,'positive coefficient')
        tau=col['tau'] if 'tau' in col else [col['c']]*(1<<J)
        check(len(tau)==1<<J,'every unchanged comparator original is present')
        check(all(isinstance(c,int) and 0<=c<H for c in tau),'strictly earlier comparator clock')
        nu,pref=law(J,tau,H,False)
        # Prefix upper differs from lower by the exact number of summands/S.
        pref_hi=pref+F(sum(tau),S*(1<<J))
        check(pref_hi<=GAMMA,'finite comparator prefix fits Gamma')
        cost+=a*(GAMMA-pref);csum+=a
        for x,w in nu.items():cover[x]+=a*w
        stopped_rows.append({'J':J,'a':str(a),'prefix_lower':str(pref),
                             'distinct_clocks':len(set(tau)),'max_clock':max(tau)})
    check(pre<=budget,'complete original window')
    check(cost<=budget,'full source-paid Green cost')
    for x,w in original.items():check(w<=cover[x],f'unpaid boundary state {x}')
    endpoints=[x for i,x in enumerate(paths(K,H)[H][0])
               if source_kind=='full' or bad_source((1<<K)+i)]
    check(any(x>=1<<K for x in endpoints),'before all-source descent control')
    rec={'K':K,'H':H,'Gamma':400,'source_kind':source_kind,'budget':str(budget),
         'prefix_upper':str(pre),'cost_upper':str(cost),
         'prefix_upper_diagnostic':float(pre),'cost_upper_diagnostic':float(cost),
         'coefficient_sum':str(csum),'boundary_states':len(original),
         'min_cover_ratio_diagnostic':float(min(cover[x]/w for x,w in original.items())),
         'sources_at_or_above_birth_band':sum(x>=1<<K for x in endpoints),
         'sources_outside_cycle':sum(x>2 for x in endpoints),'max_state':max(endpoints),
         'columns':stopped_rows}
    out.append(rec)
    print(json.dumps({k:v for k,v in rec.items() if k not in ('prefix_upper','cost_upper','columns')}),flush=True)
print(json.dumps(out))
