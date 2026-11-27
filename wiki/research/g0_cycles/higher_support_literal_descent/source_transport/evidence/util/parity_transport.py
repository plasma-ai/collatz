"""Exact first tests of simultaneous source-conditioned parity transport."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from fold_checks import check, phases, primitive, canon, carry, parity
from literal import compositions

HERE = Path(__file__).resolve().parent


def move(w, mode="right"):
    if mode == "right":
        shifts = [int(e > 1) for e in w]
    else:
        shifts = [-int(w[j-1] > 1) for j in range(len(w))]
    v = tuple(e + shifts[(j+1) % len(w)] - shifts[j]
              for j, e in enumerate(w))
    check(min(v) >= 1 and sum(v) == sum(w), "legal simultaneous transport")
    return v, shifts


def one(w, m=3, b=1, mode="right"):
    v, shifts = move(w, mode)
    xs, ys = phases(w, m, b), phases(v, m, b)
    zs = [x * F(2)**(-s) for x, s in zip(xs, shifts)]
    for j, e in enumerate(v):
        check(2**e*zs[(j+1) % len(w)] == m*zs[j] + b*F(2)**(-shifts[j]),
              "actual source with transported forcing")
    if m == 3 and b > 0 and 2**sum(w) > 3**len(w) and mode == "right":
        check(all(y/2 <= z <= y for y,z in zip(ys,zs)), "forcing comparison")
        check(all(y <= x for x,y,s in zip(xs,ys,shifts) if s), "moved phases contract")
    D = 2**sum(w)-m**len(w)
    C, Cv = carry(parity(w),m), carry(parity(v),m)
    # Choose the old time origin before moving its first odd symbol.
    delta = F(2)**shifts[0]*Cv-C
    return dict(w=w,v=v,m=m,b=b,shifts=shifts,D=D,
                source_Q=xs[0].denominator,target_Q=ys[0].denominator,
                source_min=str(min(xs)),source_max=str(max(xs)),
                target_min=str(min(ys)),target_max=str(max(ys)),
                delta=str(delta),full_D_zero=(delta/D).denominator==1,
                native_transfer=(xs[0].denominator % ys[0].denominator==0),
                same_cycle=canon(w)==canon(v),
                comparison=(max(ys)>max(xs))-(max(ys)<max(xs)),
                source_phases=list(map(str,xs)),target_phases=list(map(str,ys)))


def main():
    counts = {mode:dict(words=0,changed=0,down=0,up=0,equal=0,full=0,native=0,
                       full_down=0,native_down=0) for mode in ("right","left")}
    witnesses={}
    for K in range(2,11):
        for A in range(K,2*K):
            if gcd(K,A)!=1 or 2**A<=3**K:
                continue
            for w in compositions(A,K):
                if canon(w)!=w:
                    continue
                for mode in counts:
                    r=one(w,mode=mode);c=counts[mode];c['words']+=1
                    if r['same_cycle']:
                        continue
                    c['changed']+=1
                    direction=['down','equal','up'][r['comparison']+1]
                    c[direction]+=1
                    c['full']+=r['full_D_zero'];c['native']+=r['native_transfer']
                    if r['comparison']<0:
                        c['full_down']+=r['full_D_zero'];c['native_down']+=r['native_transfer']
                    for key,hit in ((direction,True),('native_down',r['native_transfer'] and r['comparison']<0),
                                    ('full_down',r['full_D_zero'] and r['comparison']<0)):
                        if hit and mode+'_'+key not in witnesses:witnesses[mode+'_'+key]=r
    specs=[('retained',(1,)*12+(2,3,7),3,1),
           ('three_atom',(1,1,3,1,2),3,1),
           ('eight',(1,1,3,1,1,2,1,3),3,233),
           ('minus5',(1,2),3,-1),('minus17',(1,1,1,2,1,1,4),3,-1),
           ('five13',(1,1,5),5,1),('five17',(1,3,3),5,1),('fiveleast',(1,4),5,1),
           ('negative5',(1,2),3,1),('negative17',(1,1,1,2,1,1,4),3,1),
           ('offset59raw',(1,1,1,3,1,3),3,59),
           ('offset59least',(1,2,1,2,1,3),3,59),
           ('offset59eleven',(1,3,2,1,1,2,5,1,1,4,7),3,59)]
    controls=[dict(name=name,mode=mode,**one(w,m,b,mode)) for name,w,m,b in specs for mode in counts]
    out=dict(counts=counts,witnesses=witnesses,controls=controls)
    return out
