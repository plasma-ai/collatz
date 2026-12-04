"""Test the weighted mechanical cover by exact two-end propagation.

For the band M<=3h+1, k is 0 or 1 and b is the mechanical word.
One specified original minimum h determines the forward path (including all
scale labels); the backward equations have at most one native predecessor
at each prescribed mechanical letter while k stays in {0,1}. This script
tests this uniqueness and the complete period, not independent phase choices.
"""

import math
from collections import Counter
from .core import numerators, require as check



def propagate(h,b,reverse=False):
    x,k=h,0
    r=len(b)
    xs,ks,letters=[],[],[]
    for j in range(r):
        bj=b[-1-j] if reverse else b[j]
        if not reverse:
            n=3*x+1
            a=(n & -n).bit_length()-1
            y=n>>a
            kn=k+bj-a
            reason = None
            if kn not in (0,1): reason="scale"
            elif not (h*(1<<kn)<=y<2*h*(1<<kn)): reason="phase_order_band"
            elif y>3*h+1: reason="original_height"
            elif y==h and j<r-1: reason="earlier_return"
            if reason: return j,reason
            xs.append(x);ks.append(k);letters.append(a)
            x,k=y,kn
        else:
            candidates=[]
            for kp in (0,1):
                a=bj+kp-k
                if a<1: continue
                n=(x<<a)-1
                if n%3: continue
                xp=n//3
                if xp%2==0 or xp<1: continue
                check((3*xp+1)>>a==x, "backward native predecessor")
                candidates.append((xp,kp))
            check(len(candidates)<=1, ("two predecessors at fixed b",x,k,bj,candidates))
            if not candidates:return j,"no_predecessor"
            y,kn=candidates[0]
            if not (h*(1<<kn)<=y<2*h*(1<<kn)):return j,"phase_order_band"
            if y>3*h+1:return j,"original_height"
            if y==h and j<r-1:return j,"earlier_return"
            x,k=y,kn
    check(x!=h or k==0,"same phase, wrong scale")
    return r,"closed" if x==h else "open_endpoint"


def one(r,A):
    check(math.gcd(r,A)==1,"coprime mechanical pair")
    b=tuple((j+1)*A//r-j*A//r for j in range(r))
    D,C=numerators(b)
    check(D>0,"positive determinant")
    # With k0=0 and all inputs 2^-ki<=1, h<=C_base/D.
    bound=C[0]//D
    f=Counter();rev=Counter();both=Counter(); examples=[]
    for h in range(3,bound+1,2):
        nf,rf=propagate(h,b)
        nb,rb=propagate(h,b,True)
        f[(nf,rf)]+=1;rev[(nb,rb)]+=1
        both[min(nf,nb)]+=1
        if rf=="closed" or rb=="closed": examples.append(h)
    return {"r":r,"A":A,"D":str(D),"ordinary_minimum_bound":bound,
            "starts":sum(f.values()),"closed":examples,
            "forward_longest":max(n for n,s in f),"backward_longest":max(n for n,s in rev),
            "both_longest":max(both),
            "forward":[[n,s,c] for (n,s),c in sorted(f.items())],
            "backward":[[n,s,c] for (n,s),c in sorted(rev.items())],
            "both":dict(sorted(both.items()))}
