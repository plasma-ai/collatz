"""Integer implementation of stationary_fold; exhaustive physical cuts at n=3.

The positive unnormalized weights are monomials. A single common monomial
clears all denominators. The exact target numerator test is N divisible by
J*R, with J=D/D_root, R=sum weights and N=sum weights*phase numerator.
"""
from shared import ROOT, OUT
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from stationary_fold import phase_numerators
from mixing_test_lib import decode


def valuation(v,p):
    if v==0:
        return 100000
    k=0
    while v%p==0:
        v//=p;k+=1
    return k


def scan(name,w,n,physical=True,ordinary_word=False,uniform15=True,general_phases=False):
    h=[];starts=[]
    if ordinary_word:
        h=list(w);starts=list(range(len(h)))
    else:
        for a in w:
            starts.append(len(h));h += [1]*(a+3)+[5]
    m=len(h);E=sum(h)
    if m%n or E%n:
        return dict(name=name,n=n,incompatible_counts=True)
    D,ns=phase_numerators(h)
    L,S=m//n,E//n; Dh=2**S-3**L;J=D//Dh
    if J*Dh!=D:
        raise ArithmeticError('root determinant division')
    pref=[0]
    for e in h:
        pref.append(pref[-1]+e)
    places=list(range(m)) if physical else starts
    aa=min(pref[t]-i*S for i in range(n) for t in range(m))
    bb=min(i*L-t for i in range(n) for t in range(m))
    ws=[[2**(pref[t]-i*S-aa)*3**(i*L-t-bb) for t in range(m)] for i in range(n)]
    vs=[[ws[i][t]*ns[t] for t in range(m)] for i in range(n)]
    counts=Counter();examples=[];integral_examples=[];fail_examples=[];targets={}
    for cuts in combinations(places,n):
        raw=[ws[i][t] for i,t in enumerate(cuts)]
        R=sum(raw);N=sum(vs[i][t] for i,t in enumerate(cuts))
        rr,rem=divmod(N,J*R)
        counts['tested']+=1
        if rem:
            counts['numerator']+=1
            continue
        if general_phases:
            from coupled_exact import segment_bits,odd_word
            bits=segment_bits(rr,L,S)
            target=odd_word(bits) if bits is not None else None
        else:
            target=decode(rr,L,S)
        if target is None:
            counts['literal']+=1
            if len(fail_examples)<4:
                fail_examples.append(dict(cuts=list(cuts),rho=str(rr)))
            continue
        counts['literal_target']+=1
        M=R//gcd(*raw)
        adm=(gcd(M,Dh)==1 or (uniform15 and 15%M==0))
        unit=adm and valuation(rr,43)>=valuation(Dh,43)
        counts['source_admitted']+=adm;counts['unit_target']+=unit
        item=dict(cuts=list(cuts),root=target,rho=str(rr),M=str(M),
                  source_admitted=adm,unit=unit)
        key=min(tuple(target[i:]+target[:i]) for i in range(len(target)))
        if key not in targets or (adm and not targets[key]['source_admitted']):
            targets[key]=item
        if len(examples)<6:
            examples.append(item)
        if adm and len(integral_examples)<4:
            integral_examples.append(item)
    result=dict(name=name,n=n,m=m,E=E,D_root=str(Dh),physical_cuts=physical,
                general_phases=general_phases,
                counts=dict(counts),examples=examples,admitted_examples=integral_examples,
                failed_literal_examples=fail_examples,targets=list(targets.values()))
    print(name,n,'physical',physical,dict(counts),flush=True)
    return result


if __name__=='__main__':
    base=ROOT/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence/assets/words.json'
    data=json.loads(base.read_text())
    ans=[scan('run_zeros_39',data['run_zeros_39'],2),
         scan('run_zeros_39',data['run_zeros_39'],3,False),
         scan('run_zeros_39',data['run_zeros_39'],3)]
    (OUT/'stationary_fast.json').write_text(json.dumps(ans,indent=2))
