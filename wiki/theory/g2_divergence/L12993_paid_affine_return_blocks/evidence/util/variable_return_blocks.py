"""Complete variable-cut test for native-scaled observed return-center rows.

Fixed original/planting at 71. First and second consuming edges may use any
strictly increasing cuts from 72 through 148; the last row must pay at some
strictly later cut through 149. No freshness restriction is imposed. A single
exact superset bank covers all cuts; actual bodies and prices filter it.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import sys
import time

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV=ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0,str(EV/'util'))
import support_bank as sb
from arithmetic_checks import core, pair, need

data=json.loads((EV/'assets/pigeonhole_joint.json').read_text())
n=data['source']
hs=sb.history(n,149)
q0=F(data['path'][0]['q_in'])
q1=F(data['path'][0]['q_out'])
cuts={t:sb.Cut(hs[t]) for t in range(72,150)}
P=[F(3**z['s'],2**z['t']) for z in hs]


def cls(q):
    return core(q.numerator),core(q.denominator)


def row(q):
    return q.denominator,q.numerator-n*q.denominator


def check(t,q,qq):
    z=pair(hs[t],row(q),row(qq))
    need(z and z['paid'] and z['prototype'] and z['subquarter'],'complete edge replay')
    return str(z['J']/hs[t]['x'])


first_available={}
centers={}
for j in range(1,149):
    for i in range(j):
        q=F(hs[j]['x']-hs[i]['x'])/(P[j]-P[i])
        if q<=0:
            continue
        cc=cls(q)
        if 11%cc[1]:
            continue
        if cc not in first_available:
            first_available[cc]=j
            centers[cc]=(i,j,q)

Xmin=min(c.X for c in cuts.values())
Hmax=max(2*c.cap*c.cap*c.X for c in cuts.values())
supcap=isqrt((Hmax+2*Xmin-1)//(2*Xmin))+1
need(2*supcap*supcap*Xmin>=Hmax,'height superset')
start=time.monotonic()
triples=sb.triples(Xmin,supcap)
idx=sb.index(triples)
print('superset built',len(triples),round(time.monotonic()-start,2),flush=True)

first=[]
all_first=[]
states={}
for t in range(72,149):
    if not cuts[t].body(q1):
        continue
    for e in sb.outgoing(cuts[t],q1,idx,('exchange',)):
        cc=cls(e['q'])
        rec=dict(t=t,R0=e['R0'],S0=e['S0'],q_out=str(e['q']),
                 J_over_X=check(t,q1,e['q']))
        all_first.append(rec)
        if cc not in first_available or first_available[cc]>t:
            continue
        i,j,qr=centers[cc]
        h=e['q']/qr
        need(cls(h)==(1,1),'native scaling')
        need(abs(hs[j]['x']-hs[i]['x'])%cc[0]==0,'whole numerator core source dividend')
        rec.update(return_i=i,return_j=j,native_multiplier=str(h))
        first.append(rec)
        states.setdefault(e['q'],rec)

blocks=[]
for q,first_edge in states.items():
    for u in range(first_edge['t']+1,149):
        if not cuts[u].body(q):
            continue
        for e in sb.outgoing(cuts[u],q,idx,('exchange',)):
            cc=cls(e['q'])
            if cc not in first_available or first_available[cc]>u:
                continue
            deadline=next((v for v in range(u+1,150) if cuts[v].body(e['q'])),None)
            if deadline is None:
                continue
            i,j,qr=centers[cc]
            need(cls(e['q']/qr)==(1,1),'second native scaling')
            need(abs(hs[j]['x']-hs[i]['x'])%cc[0]==0,'second whole core source dividend')
            blocks.append(dict(first=first_edge,second=dict(t=u,R0=e['R0'],S0=e['S0'],
                q_out=str(e['q']),J_over_X=check(u,q,e['q']),return_i=i,return_j=j,
                native_multiplier=str(e['q']/qr),deadline=deadline)))

out=dict(source=n,initial=list(data['originals'][0]),initial_payment=71,
         superset_tuples=len(triples),first_candidate_edges=len(all_first),
         first_candidate_originals=len({e['q_out'] for e in all_first}),
         first_return_edges=len(first),first_return_originals=len(states),
         complete_two_edge_blocks=len(blocks),first=first,blocks=blocks,
         first_candidates=all_first)
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('first','blocks','first_candidates')},indent=2))
print('elapsed',round(time.monotonic()-start,2),flush=True)
