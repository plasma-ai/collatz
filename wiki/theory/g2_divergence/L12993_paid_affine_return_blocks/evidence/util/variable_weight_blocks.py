"""Variable-cut two-edge repair with source-supported affine return weights.

The original and first planting at 71 remain fixed. All complete bank edges
at cuts 72..148 are allowed; terminal payment is at a later cut through 149.
The affine certificate may use any two past observed positive return centers
whose nonnative denominators divide 11, and arbitrary source-supported weight
numerators. Nonnative weight denominators divide 11. Freshness is not required.
With --full-support, also allow arbitrary denominator primes already present
in the actual difference support or the initial core, and powers of 11.
With --replant, keep q0 and its payment at 71 but choose the planting afresh
from the full paid bank, within the same affine certificate family.
"""
from fractions import Fraction as F
from math import gcd, isqrt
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
import support_bank as sb
from arithmetic_checks import core, need, pair

start=time.monotonic()
FULL_SUPPORT='--full-support' in sys.argv
REPLANT='--replant' in sys.argv
hs=sb.history(sb.N0,149)
P=[F(3**z['s'],2**z['t']) for z in hs]
data=json.loads((EV/'assets/pigeonhole_joint.json').read_text())
q0,q1=F(data['path'][0]['q_in']),F(data['path'][0]['q_out'])

def row(q):
    return q.denominator,q.numerator-sb.N0*q.denominator

def cc(q):
    return F(core(q.numerator),core(q.denominator))

returns={}
products=[core(q0.numerator)]
for j in range(1,149):
    prod=products[-1]
    for i in range(j):
        diff=hs[j]['x']-hs[i]['x']
        added=core(diff)
        while (g:=gcd(added,prod))>1:
            added//=g
        prod*=added
        q=F(diff)/(P[j]-P[i])
        if q>0 and 11%core(q.denominator)==0:
            returns.setdefault(q,dict(i=i,j=j))
    products.append(prod)
differences={qa:[(qb,wb,cc(qb-qa)) for qb,wb in returns.items() if qb!=qa]
             for qa in returns}

@lru_cache(None)
def supported(num,t):
    while num>1:
        g=gcd(num,products[t])
        if g==1:
            return False
        num//=g
    return True

@lru_cache(None)
def first_support(num):
    if not supported(num,148):
        return None
    lo,hi=0,148
    while lo<hi:
        mid=(lo+hi)//2
        if supported(num,mid):
            hi=mid
        else:
            lo=mid+1
    return lo

@lru_cache(None)
def outside(num):
    while num>1:
        g=gcd(num,products[148])
        if g==1:
            break
        num//=g
    return num

def outside_class(q):
    return F(outside(q.numerator),outside(q.denominator))

full_differences={}
if FULL_SUPPORT:
    need(supported(11,148),'11 belongs to final actual prime support')
    for qa,ds in differences.items():
        grouped={}
        for qb,wb,dc in ds:
            grouped.setdefault(outside_class(dc),[]).append((qb,wb,dc))
        full_differences[qa]=grouped

@lru_cache(None)
def certificate(q):
    best=None
    if q in returns:
        w=returns[q]
        best=dict(available=w['j'],a=w,qa=str(q),weight='0',weight_core=1)
    for qa,wa in returns.items():
        if q==qa:
            continue
        if best and wa['j']>=best['available']:
            continue
        tc=cc(q-qa)
        choices=(full_differences[qa].get(outside_class(tc),[]) if FULL_SUPPORT
                 else differences[qa])
        for qb,wb,dc in choices:
            if best and max(wa['j'],wb['j'])>=best['available']:
                continue
            wc=tc/dc
            if not FULL_SUPPORT and 11%wc.denominator:
                continue
            fs=first_support(wc.numerator)
            if fs is None:
                continue
            den=wc.denominator
            while den%11==0:
                den//=11
            fd=first_support(den)
            if fd is None:
                continue
            fs=max(fs,fd)
            available=max(wa['j'],wb['j'],fs)
            if best and available>=best['available']:
                continue
            lam=(q-qa)/(qb-qa)
            need(cc(lam)==wc and q==qa+lam*(qb-qa),'exact source-weight certificate')
            best=dict(available=available,a=wa,b=wb,qa=str(qa),qb=str(qb),
                      weight=str(lam),weight_core=wc.numerator,
                      weight_denominator_core=wc.denominator,weight_first_support=fs)
    return best

cuts={t:sb.Cut(hs[t]) for t in range(71,150)}
Xmin=min(c.X for c in cuts.values())
Hmax=max(2*c.cap*c.cap*c.X for c in cuts.values())
cap=isqrt((Hmax+2*Xmin-1)//(2*Xmin))+1
need(2*cap*cap*Xmin>=Hmax,'complete superset height')
triples=sb.triples(Xmin,cap)
idx=sb.index(triples)
plantings=[]
all_plantings=[]
raw_first=[]
if REPLANT:
    for e in sb.outgoing(cuts[71],q0,idx,('plant','exchange')):
        source_ok=supported(core(e['q'].numerator),71)
        cert=certificate(e['q']) if source_ok else None
        record=dict(t=71,R0=e['R0'],S0=e['S0'],q_in=str(q0),q_out=str(e['q']),
                    J_over_X=str(e['J']/hs[71]['x']),source_supported=source_ok,
                    certificate=cert)
        all_plantings.append(record)
        if cert is not None and cert['available']<=71:
            plantings.append(record)
    print('plantings certified',len(plantings),'of',len(all_plantings),
          'elapsed',round(time.monotonic()-start,2),flush=True)
    for seed in plantings:
        qs=F(seed['q_out'])
        for t in range(72,149):
            if not cuts[t].body(qs):
                continue
            for e in sb.outgoing(cuts[t],qs,idx,('exchange',)):
                raw_first.append(dict(t=t,R0=e['R0'],S0=e['S0'],q_in=str(qs),
                                      q_out=str(e['q']),J_over_X=str(e['J']/hs[t]['x']),
                                      planting=seed))
else:
    prior=json.loads((OUT/'variable_return_blocks.json').read_text())
    raw_first=[dict(**e,q_in=str(q1)) for e in prior['first_candidates']]
first=[]
states={}
first_certificates={}
print('raw first edges',len(raw_first),'unique outputs',len({e['q_out'] for e in raw_first}),
      'support product bits',products[148].bit_length(),flush=True)
for e in raw_first:
    q=F(e['q_out'])
    if REPLANT and not supported(core(q.numerator),e['t']):
        continue
    cert=certificate(q)
    new_target=str(q) not in first_certificates
    first_certificates[str(q)]=cert
    if REPLANT and new_target and len(first_certificates)%100==0:
        print('first targets checked',len(first_certificates),'elapsed',
              round(time.monotonic()-start,2),flush=True)
    if cert is None or cert['available']>e['t']:
        continue
    z=pair(hs[e['t']],row(F(e['q_in'])),row(q))
    need(z and z['paid'] and z['prototype'] and z['subquarter'],'first edge price')
    rec=dict(**e,certificate=cert)
    first.append(rec)
    if q not in states or rec['t']<states[q]['t']:
        states[q]=rec
print('first originals certified',len(states),'of',len(first_certificates),
      'edges',len(first),'elapsed',round(time.monotonic()-start,2),flush=True)

blocks=[]
second_count=0
second_originals=set()
for q,e in states.items():
    for u in range(e['t']+1,149):
        if not cuts[u].body(q):
            continue
        for f in sb.outgoing(cuts[u],q,idx,('exchange',)):
            second_count+=1
            qq=f['q']
            second_originals.add(qq)
            if REPLANT and not supported(core(qq.numerator),u):
                continue
            cert=certificate(qq)
            if cert is None or cert['available']>u:
                continue
            terminal=next((v for v in range(u+1,150) if cuts[v].body(qq)),None)
            if terminal is None:
                continue
            z=pair(hs[u],row(q),row(qq))
            need(z and z['paid'] and z['prototype'] and z['subquarter'],'second edge price')
            blocks.append(dict(first=e,second=dict(t=u,R0=f['R0'],S0=f['S0'],
                q_out=str(qq),J_over_X=str(z['J']/hs[u]['x']),certificate=cert,
                terminal=terminal)))
out=dict(source=sb.N0,initial=list(sb.INIT),initial_payment=71,
         full_support_weight_denominators=FULL_SUPPORT,
         replant_at_71=REPLANT,planting_candidates=len(all_plantings),
         certified_plantings=len(plantings),plantings=plantings,
         tuple_superset=len(triples),first_candidate_originals=len(first_certificates),
         first_certified_originals=len(states),first_certified_edges=len(first),
         second_candidate_edges=second_count,second_candidate_originals=len(second_originals),
         complete_two_edge_blocks=len(blocks),first_certificates=first_certificates,
         first=first,blocks=blocks,elapsed_seconds=round(time.monotonic()-start,3))
suffix=('_replant' if REPLANT else '')+('_full_support' if FULL_SUPPORT else '')
outfile=OUT/('variable_weight_blocks'+suffix+'.json')
outfile.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('first_certificates','first','blocks','plantings')},indent=2))
