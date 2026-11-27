"""Complete same-count rank minimization on the near cell (17,27).

Every minimal forcing b is retained. A fixed forcing b_s admits exactly
the words whose minimal forcing divides b_s. This is a construction on
the finite controls, not an ordinary-source existence theorem.
"""
import json
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from census import words, carry, numerators, period, canon, need

HERE=Path(__file__).resolve().parents[1] / "output"
K,A=17,27
D=2**A-3**K
need(2**(A*(K-1)) < 2*3**(K*(K-1)), 'near count cell')
mins={}
hist=Counter()
sources=0
for e in words(K,A):
    c=carry(e)
    E=gcd(c,D)
    hist[E]+=1
    # Minimal-forcing prime/control classes relevant to this test.
    if E==1 or canon(e)!=e:continue
    sources+=1
    ns=numerators(e)
    rank=(period(e),max(ns))
    if E not in mins or rank<(mins[E]['period'],mins[E]['max_carry']):
        mins[E]=dict(source=e,E=E,b=D//E,period=rank[0],min_carry=min(ns),max_carry=rank[1],
                     q=sum(2*x<max(ns) for x in ns),unitmin=str(F(min(ns),D)),unitmax=str(F(max(ns),D)))


def literal(e,b):
    ns=numerators(e)
    xs=[F(b*c,D) for c in ns]
    need(all(x.denominator==1 and x>0 and int(x)%2 for x in xs),'all positive odd states')
    need(all(3*x+b==(1<<a)*y for x,a,y in zip(xs,e,xs[1:]+xs[:1])),'all literal rows')
    return [int(x) for x in xs]


def bounded_align(e,v):
    xs=numerators(e)
    caps=[(max(xs)//x).bit_length()-1 for x in xs]
    outs=[]
    for j in range(K):
        rot=v[j:]+v[:j]
        r=[0]
        for a,z in zip(e[:-1],rot[:-1]):r.append(r[-1]+a-z)
        low=min(r);r=[z-low for z in r]
        good=all(0<=z<=cap for z,cap in zip(r,caps))
        if good:outs.append(j)
    return outs


rows=[]
for src in json.loads((HERE.parent/'assets/sinks.json').read_text())['hits']:
    e=tuple(src['source']);b=src['b'];E=D//gcd(D,b)
    eligible=[v for F0,v in mins.items() if F0%E==0]
    best=min(eligible,key=lambda v:(v['period'],v['max_carry']))
    v=tuple(best['source'])
    xs,ys=literal(e,b),literal(v,b)
    lower=(period(v),max(ys))<(period(e),max(xs))
    row=dict(source=e,b=b,E=E,source_values=xs,target=v,target_values=ys,
             target_minimal_forcing=best['b'],target_q=best['q'],
             source_rank=[period(e),max(xs)],target_rank=[period(v),max(ys)],
             lower=lower,bounded_height_alignments=bounded_align(e,v))
    rows.append(row)
    print(json.dumps(row),flush=True)

minimal=[]
for E,src in sorted(mins.items()):
    eligible=[v for F0,v in mins.items() if F0%E==0]
    best=min(eligible,key=lambda v:(v['period'],v['max_carry']))
    row=dict(forcing=src['b'],residual=E,best=best,values=literal(tuple(best['source']),src['b']))
    minimal.append(row)
    print('MINIMUM',json.dumps(row),flush=True)

(HERE/'strata.json').write_text(json.dumps(dict(K=K,A=A,D=D,word_count=sum(hist.values()),
    nontrivial_residual_necklaces=sources,hist=dict(hist),minimal=minimal,repairs=rows),indent=2)+'\n')
