"""Widen native affine weights to arbitrary source-supported numerators.

All pairs of positive observed return centers through 148 are considered.
The weight may have any numerator whose prime support is in the initial
core or actual pair differences observed by the target cut, with arbitrary
powers. Its nonnative denominator must divide 11. Auxiliary body costs and
future return availability are ignored for the global absence test.
"""
from fractions import Fraction as F
from math import gcd
from functools import lru_cache
from pathlib import Path
import json
import sys
import time

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV=ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0,str(EV/'util'))
from arithmetic_checks import core, need, orbit, pair
from support_bank import N0, INIT

start=time.monotonic()
hs=orbit(N0,149)
P=[F(3**z['s'],2**z['t']) for z in hs]
A0,B0=INIT
q0=F(A0*N0+B0,A0)
returns={}
for j in range(1,149):
    for i in range(j):
        q=F(hs[j]['x']-hs[i]['x'])/(P[j]-P[i])
        if q>0 and 11%core(q.denominator)==0:
            returns.setdefault(q,dict(i=i,j=j))

def cc(q):
    return F(core(q.numerator),core(q.denominator))

def row(q):
    return q.denominator,q.numerator-N0*q.denominator

targets={}
blocks=json.loads((OUT/'common_content.json').read_text())['blocks']
for b in blocks:
    for e in b:
        q,qq=F(e['q_in']),F(e['q_out'])
        z=pair(hs[e['t']],row(q),row(qq))
        need(z and z['paid'] and z['prototype'] and z['subquarter'],'paid output replay')
        targets.setdefault(qq,dict(t=e['t'],R0=e['R0'],S0=e['S0']))

pools={}
for t in {m['t'] for m in targets.values()}:
    pools[t]=tuple({core(q0.numerator)}|{
        core(hs[j]['x']-hs[i]['x']) for j in range(1,t+1) for i in range(j)})

@lru_cache(None)
def remaining(num,t):
    for d in pools[t]:
        while (g:=gcd(num,d))>1:
            num//=g
        if num==1:
            break
    return num

candidates={q:[] for q in targets}
weights=set()
for qa,wa in returns.items():
    ds=[(qb,wb,cc(qb-qa)) for qb,wb in returns.items() if qb!=qa]
    for q,meta in targets.items():
        if q==qa:
            continue
        tc=cc(q-qa)
        for qb,wb,dc in ds:
            wc=tc/dc
            if 11%wc.denominator:
                continue
            candidates[q].append((qa,wa,qb,wb,wc))
            weights.add((wc.numerator,meta['t']))
print('denominator-allowed candidate weights',len(weights),'representations',
      sum(map(len,candidates.values())),round(time.monotonic()-start,2),flush=True)
supported={(num,t) for num,t in weights if remaining(num,t)==1}
matches=[]
for q,cs in candidates.items():
    ms=[]
    t=targets[q]['t']
    for qa,wa,qb,wb,wc in cs:
        if (wc.numerator,t) not in supported:
            continue
        lam=(q-qa)/(qb-qa)
        need(core(lam.numerator)==wc.numerator and core(lam.denominator)==wc.denominator,'weight class')
        need(q==qa+lam*(qb-qa),'exact supported affine formula')
        ms.append(dict(a=wa,b=wb,qa=str(qa),qb=str(qb),weight=str(lam),
                       available=max(wa['j'],wb['j'])<=t))
    if ms:
        matches.append(dict(q=str(q),**targets[q],matches=ms))
out=dict(source=N0,initial=list(INIT),initial_payment=71,return_originals=len(returns),
         targets=len(targets),allowed_representations=sum(map(len,candidates.values())),
         allowed_weight_core_numerators=len(weights),supported_weights=len(supported),
         globally_supported_affine_targets=len(matches),
         causally_supported_affine_targets=sum(any(m['available'] for m in x['matches']) for x in matches),
         matches=matches,elapsed_seconds=round(time.monotonic()-start,3))
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='matches'},indent=2))
