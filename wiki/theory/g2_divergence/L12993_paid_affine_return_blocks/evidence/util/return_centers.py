"""Exact native-equivalence test for observed local return-center originals.

The block originals are witness inputs from the freshly rebuilt common-content
test. Their prices are recomputed here. All observed positive return centers
are enumerated, without a template or native-exponent cutoff.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV=ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0,str(EV/'util'))
from arithmetic_checks import core, orbit, pair, need
from support_bank import N0, INIT

hs=orbit(N0,149)
P=[F(3**z['s'],2**z['t']) for z in hs]
A,B=INIT
q0=F(A*N0+B,A)
seed=(F(hs[60]['x']-hs[56]['x'])/(P[60]-P[56]))
need(seed==q0,'seed is exactly the observed 56--60 return center')
seed_word=''.join(str(hs[t]['x']%2) for t in range(56,60))


def cls(q):
    return core(q.numerator),core(q.denominator)


def row(q):
    return q.denominator,q.numerator-N0*q.denominator


tables={}
for t in (71,104,109,112,148):
    positive=[]
    allowed=[]
    classes={}
    exact_seed=[]
    for j in range(1,t+1):
        for i in range(j):
            q=F(hs[j]['x']-hs[i]['x'])/(P[j]-P[i])
            if q<=0:
                continue
            positive.append((i,j,q))
            cc=cls(q)
            if 11%cc[1]==0:
                allowed.append((i,j,q))
            classes.setdefault(cc,[]).append((i,j,q))
            if q==q0:
                exact_seed.append((i,j))
    tables[t]=(classes,dict(positive_returns=len(positive),
                           no_new_denominator_returns=len(allowed),
                           no_new_denominator_classes=len({cls(q) for i,j,q in allowed}),
                           exact_seed_returns=exact_seed))

blocks=json.loads((OUT/'common_content.json').read_text())['blocks']
seen={}
for block in blocks:
    for e in block:
        key=(e['t'],e['q_in'],e['q_out'])
        if key in seen:
            continue
        q,qq=F(e['q_in']),F(e['q_out'])
        z=pair(hs[e['t']],row(q),row(qq))
        need(z and z['paid'] and z['prototype'] and z['subquarter'],'witness full price replay')
        matches=[]
        for i,j,qr in tables[e['t']][0].get(cls(qq),[]):
            h=qq/qr
            need(cls(h)==(1,1),'exact native scaling')
            matches.append(dict(i=i,j=j,return_original=str(qr),native_multiplier=str(h)))
        seen[key]=dict(t=e['t'],R0=e['R0'],S0=e['S0'],q_out=str(qq),
                       matches=matches)
out=dict(source=N0,initial=list(INIT),seed_identity=dict(i=56,j=60,word=seed_word,q=str(seed)),
         return_counts={t:v[1] for t,v in tables.items()},
         distinct_edges=len(seen),matched_edges=sum(bool(e['matches']) for e in seen.values()),
         edges=list(seen.values()))
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='edges'},indent=2))
