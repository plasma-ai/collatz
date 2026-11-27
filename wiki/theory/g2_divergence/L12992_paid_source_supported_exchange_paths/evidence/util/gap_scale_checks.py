"""First test of native normalization of positive returns above one source.

The initial gap row is fixed at cut 71.  At 104 search the complete
ratio bank, then test whether the outgoing nonnative numerator is a divisor
of an actual new gap X_tau-n, 72 <= tau <= 104.  This weakens equality of
cores and does not impose freshness or monotonicity.  Both cuts and the
109 transport cost are paid.  No factoring or arbitrary exponent box.
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd, prod
import json

import support_bank as chain
from arithmetic_checks import orbit, core, need


def supported(U, product):
    while (shared:=gcd(U,product))>1:
        U//=shared
    return U==1


def main():
    hs=orbit(chain.N0,149)
    cuts,idx=chain.build(chain.CUTS,hs)
    t0,t1,t2=71,104,109
    q0=F(2**t0*(hs[t0]['x']-chain.N0),3**hs[t0]['s'])
    need(cuts[t0].body(q0) and cuts[t1].body(q0),'initial gap and transport paid')
    xs={t:hs[t]['x']-chain.N0 for t in range(t0+1,t1+1)}
    candidates=chain.outgoing(cuts[t1],q0,idx[t1],('plant','exchange'))
    future=[r for r in candidates if cuts[t2].body(r['q'])]
    exact=[]
    divisors=[]
    for r in future:
        U=core(r['q'].numerator)
        hit=[t for t,gap in xs.items() if gap%U==0]
        if hit:
            item={k:str(v) for k,v in r.items()}
            item['gap_indices']=hit
            divisors.append(item)
            if any(U==core(xs[t]) for t in hit):
                exact.append(item)
    initial_bank={F(2**t*(hs[t]['x']-chain.N0),3**hs[t]['s']):t
                  for t in range(1,t0+1) if hs[t]['x']>chain.N0}
    initial_bank={q:t for q,t in initial_bank.items()
                  if cuts[t0].body(q) and cuts[t1].body(q)}
    joint=[]
    semigroup=[]
    cumulative=[]
    new_product=prod(xs.values())
    cumulative_product=chain.N0*(chain.N0+1)*prod(hs[t]['x']-chain.N0 for t in range(1,105))
    raw=transport=0
    for q,tau0 in initial_bank.items():
        for r in chain.outgoing(cuts[t1],q,idx[t1],('plant','exchange')):
            raw+=1
            if not cuts[t2].body(r['q']):
                continue
            transport+=1
            U=core(r['q'].numerator)
            if supported(U,new_product):
                semigroup.append(dict(initial_index=tau0,ratio=str(r['ratio']),q=str(r['q']),
                                      core=U,source_consumption=r['S0']))
            if r['S0']>1 and supported(U,cumulative_product):
                cumulative.append(dict(initial_index=tau0,initial_q=str(q),ratio=str(r['ratio']),
                                       q=str(r['q']),core=U,source_consumption=r['S0'],
                                       J_over_X=str(r['J']/cuts[t1].X)))
            hits=[t for t,gap in xs.items() if gap%U==0]
            if not hits:
                continue
            joint.append(dict(initial_index=tau0,ratio=str(r['ratio']),q=str(r['q']),
                              core=U,gap_indices=hits,source_consumption=r['S0']))
    second=[]
    for j in joint:
        q=F(j['q'])
        for r in chain.outgoing(cuts[t2],q,idx[t2],('plant','exchange')):
            if not cuts[112].body(r['q']):
                continue
            U=core(r['q'].numerator)
            hits=[t for t in range(105,110) if (hs[t]['x']-chain.N0)%U==0]
            if hits:
                second.append(dict(previous=j,ratio=str(r['ratio']),q=str(r['q']),
                                   core=U,gap_indices=hits,source_consumption=r['S0']))
    cumulative.sort(key=lambda j:(j['initial_index'],F(j['J_over_X']),F(j['q'])))
    cumulative_product2=cumulative_product*prod(hs[t]['x']-chain.N0 for t in range(105,110))
    cumulative_second=None
    for j in cumulative:
        for r in chain.outgoing(cuts[t2],F(j['q']),idx[t2],('exchange',)):
            if cuts[112].body(r['q']) and supported(core(r['q'].numerator),cumulative_product2):
                cumulative_second=dict(previous=j,ratio=str(r['ratio']),q=str(r['q']),
                                       core=core(r['q'].numerator),source_consumption=r['S0'],
                                       J_over_X=str(r['J']/cuts[t2].X))
                break
        if cumulative_second:
            break
    data=dict(source=chain.N0,initial_cut=t0,edge_cut=t1,deadline=t2,q0=str(q0),
              source_gap_core=core(q0.numerator),candidates=len(candidates),
              transport=len(future),exact_cores=exact,divisor_cores=divisors,
              joint_initial_bank=len(initial_bank),joint_raw=raw,joint_transport=transport,
              joint_first=joint,joint_second=second,
              arbitrary_products_of_new_gap_divisors=semigroup,
              cumulative_support_first_count=len(cumulative),
              cumulative_support_two_exchange_witness=cumulative_second)
    return data
