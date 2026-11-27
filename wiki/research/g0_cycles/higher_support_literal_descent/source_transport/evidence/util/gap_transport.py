"""Gap-level repair of parity transport, with exact conductor and rank tests."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import json

from fold_checks import check, phases, primitive, canon, carry, parity
from literal import compositions

HERE=Path(__file__).resolve().parent


def transported(w,ss,m=3,b=1):
    v=tuple(e+ss[(i+1)%len(w)]-ss[i] for i,e in enumerate(w))
    check(min(v)>=1,'positive exponents')
    xs,ys=phases(w,m,b),phases(v,m,b)
    D=2**sum(w)-m**len(w)
    C=carry(parity(w),m)
    T=[m**(len(w)-1-j)*2**sum(w[:j]) for j in range(len(w))]
    U=sum(t for t,s in zip(T,ss) if s)
    check(ys[0]==F(b*(C+U),2**ss[0]*D),'full target root from source carry')
    for i,e in enumerate(v):
        check(2**e*ys[(i+1)%len(w)]==m*ys[i]+b,'every literal target row')
    return dict(w=w,v=v,m=m,b=b,shifts=ss,D=D,C=C,U=U,
                source_Q=xs[0].denominator,target_Q=ys[0].denominator,
                full_zero=U%abs(D)==0,
                native_transfer=xs[0].denominator%ys[0].denominator==0,
                same_cycle=canon(w)==canon(v),
                source_max=str(max(xs)),target_max=str(max(ys)),
                source_min=str(min(xs)),target_min=str(min(ys)),
                down=max(ys)<max(xs),source_phases=list(map(str,xs)),target_phases=list(map(str,ys)))


def shift(w):
    # Each disjoint 12 in the gap word becomes 21.
    return tuple(int(e==2 and w[j-1]==1) for j,e in enumerate(w))


def all_subsets(w,m=3,b=1):
    eligible=[j for j,e in enumerate(w) if e>=2]
    stats=dict(subsets=0,changed=0,down=0,full_zero=0,native=0,full_down=0,native_down=0)
    witnesses={}
    for mask in range(1,2**len(eligible)):
        ss=[0]*len(w)
        for i,j in enumerate(eligible):ss[j]=(mask>>i)&1
        r=transported(w,ss,m,b);stats['subsets']+=1
        if r['same_cycle']:continue
        stats['changed']+=1;stats['down']+=r['down']
        stats['full_zero']+=r['full_zero'];stats['native']+=r['native_transfer']
        stats['full_down']+=r['full_zero'] and r['down']
        stats['native_down']+=r['native_transfer'] and r['down']
        for key,hit in [('down',r['down']),('up',not r['down']),
                        ('full_down',r['full_zero'] and r['down']),
                        ('native_failure_down',not r['native_transfer'] and r['down'])]:
            if hit and key not in witnesses:witnesses[key]=r
    return dict(w=w,m=m,b=b,stats=stats,witnesses=witnesses)


def main():
    counts=dict(words=0,changed=0,down=0,up=0,equal=0,full_zero=0,native=0)
    witnesses={}
    # Complete binary gap words K <= 17, positive nontrivial count band.
    for K in range(2,18):
        for t in range(1,K):
            A=K+t
            if 2**A<=3**K:continue
            for pos in combinations(range(K),t):
                w=tuple(1+int(j in pos) for j in range(K))
                if canon(w)!=w or primitive(w)!=w:continue
                r=transported(w,shift(w));counts['words']+=1
                if r['same_cycle']:continue
                counts['changed']+=1
                direction='down' if r['down'] else ('equal' if r['target_max']==r['source_max'] else 'up')
                counts[direction]+=1;counts['full_zero']+=r['full_zero'];counts['native']+=r['native_transfer']
                for key,hit in [(direction,True),('native_failure',not r['native_transfer']),
                                ('full_down',r['full_zero'] and r['down'])]:
                    if hit and key not in witnesses:witnesses[key]=r
    tests=[('retained',(1,)*12+(2,3,7),3,1),
           ('three_atom',(1,1,3,1,2),3,1),
           ('eight',(1,1,3,1,1,2,1,3),3,233),
           ('minus5',(1,2),3,-1),('minus17',(1,1,1,2,1,1,4),3,-1),
           ('five13',(1,1,5),5,1),('five17',(1,3,3),5,1),('fiveleast',(1,4),5,1),
           ('negative5',(1,2),3,1),('negative17',(1,1,1,2,1,1,4),3,1),
           ('offset59raw',(1,1,1,3,1,3),3,59),
           ('offset59least',(1,2,1,2,1,3),3,59),
           ('offset59eleven',(1,3,2,1,1,2,5,1,1,4,7),3,59)]
    subsets=[dict(name=name,**all_subsets(w,m,b)) for name,w,m,b in tests]
    out=dict(counts=counts,witnesses=witnesses,subsets=subsets)
    return out
