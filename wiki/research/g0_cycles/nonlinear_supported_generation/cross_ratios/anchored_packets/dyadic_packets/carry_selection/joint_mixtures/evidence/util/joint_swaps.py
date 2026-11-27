"""Joint nonparallel clock compensation, checked without a graph census."""
from itertools import combinations
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
from transports import data, carry, disc, canon, orbit, need, support

def test(name,w,q,k):
    D=abs(disc(w,q)); eff=D//gcd(D,k)
    xs=orbit(w,q,k)
    need(all(x.denominator==1 for x in xs),'native ordinary input')
    seen=set(); closed={}; joint={}; tried=0
    for r in range(len(w)):
        rw=w[r:]+w[:r]
        for i,j,h in combinations(range(1,len(w)),3):
            a,b,c,d=rw[:i],rw[i:j],rw[j:h],rw[h:]
            target=b+a+d+c
            cw=canon(target)
            if cw==canon(w):
                continue
            seen.add(cw)
            left=disc(b,q)*carry(a,q)-disc(a,q)*carry(b,q)
            right=disc(d,q)*carry(c,q)-disc(c,q)*carry(d,q)
            dl=q**(len(c)+len(d))*left
            dr=2**(sum(a)+sum(b))*right
            need(carry(target,q)-carry(rw,q)==dl+dr,'joint carry identity')
            need(carry(b+a+c+d,q)-carry(rw,q)==dl,'left carry identity')
            need(carry(a+b+d+c,q)-carry(rw,q)==dr,'right carry identity')
            tried+=1
            if (k*carry(target,q))%D:
                continue
            zs=orbit(target,q,k)
            need(all(x.denominator==1 for x in zs),'integral target')
            row=dict(rotation=r,cuts=[i,j,h],blocks=[a,b,c,d],target=target,
                     source_start=str(xs[r]),source_max=str(max(xs)),
                     target_start=str(zs[0]),target_max=str(max(zs)),
                     deltas=[dl,dr],residues=[dl%eff,dr%eff],
                     jointly_only=dl%eff!=0 and dr%eff!=0,
                     smaller=max(zs)<max(xs),new_support=sorted(support(zs)-support(xs)))
            closed[cw]=row
            if row['jointly_only']:
                joint[cw]=row
    result=dict(name=name,w=w,q=q,k=k,effective_conductor=eff,candidates=len(seen),
                tested_decompositions=tried,
                closed=len(closed),lower=sum(x['smaller'] for x in closed.values()),
                joint_only=len(joint),joint_lower=sum(x['smaller'] for x in joint.values()),
                examples=sorted(joint.values(),key=lambda x:(not x['smaller'],F(x['target_max'])))[:3])
    print(json.dumps(result),flush=True)
    return result

def equal_clock_test():
    checks=0
    for h in range(1,5):
        for B in range(h,4*h+1):
            X,Y=2**B,3**h
            # Exact largest carry for fixed positive-letter clock.
            hi=carry((B-h+1,)+(1,)*(h-1))
            lo=carry((1,)*(h-1)+(B-h+1,))
            need(4*hi<X*Y,'carry bound')
            for m in range(3,17):
                D=abs(X**m-Y**m)
                for distance in range(1,m):
                    g=gcd(m,distance)
                    common=abs(X**g-Y**g)
                    need(gcd(D,abs(X**distance-Y**distance))==common,'gcd identity')
                    Q=D//common
                    need(Q>hi-lo,'single transposition residual dominates')
                    checks+=1
    print('equal_clock_bound_checks',checks,flush=True)
    return checks

if __name__=='__main__':
    specs=[('M17',(1,1,1,2,1,1,4),3,-1),
           ('native13',(1,2,1,2,2),3,13),
           ('native233_source',(1,1,1,1,1,1,5,2),3,233),
           ('native233_target',(1,1,1,2,1,1,2,1,1,2,1,2,2,1,3,4),3,233),
           ('native497',(1,1,1,1,1,3,6,2,2,2),3,497)]
    result={'joint':[test(*s) for s in specs],'equal_clock_checks':equal_clock_test()}
    (Path(__file__).resolve().parents[1]/'output'/f'{Path(__file__).stem}.json').write_text(json.dumps(result,indent=2)+'\n')
