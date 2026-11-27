"""Exact unit-word arithmetic and two-path mixing at actual R_B phases.

The identity is M*rho(f)=a*rho(e)+(M-a)*rho(rot e). Literal decoding is
tested on complete rational sources; their integrality is not assumed.
"""
import json, sys, itertools, random
from fractions import Fraction as F
from pathlib import Path
def rho(B):
    r=0;S=0
    for b in B: r=3*r+(1<<S); S+=b
    return r
def v2(t): return (t&-t).bit_length()-1
def decode(r,l,s):
    out=[]
    while l>1:
        t=r-3**(l-1)
        if t<=0: return None
        b=v2(t)
        if b<1 or b>s-(l-1): return None
        out.append(b); r=t>>b; s-=b; l-=1
    if l==1:
        return out+[s] if (r==1 and s>=1) else None
    return out if (r==0 and s==0) else None
def mono(x):
    """x=3^a/2^b with a,b>=0 -> (a,b) else None"""
    n,d=x.numerator,x.denominator
    if d&(d-1): return None
    a=0
    while n%3==0: n//=3;a+=1
    return (a,d.bit_length()-1) if n==1 else None
def mix(W,U,V,r):
    s=1-r
    u=F(3**len(U),2**sum(U)); b=F(rho(U),2**sum(U))
    v=F(3**len(V),2**sum(V)); d=F(rho(V),2**sum(V))
    q=r*v+s*u; mq=mono(q)
    if mq is None: return 'slope'
    p=u*v/q; mp=mono(p)
    if mp is None: return 'slope'
    j=r*d+s*b; h=(r*v*b+s*u*d)/q
    rq=j*2**mq[1]; rp=h*2**mp[1]
    if rq.denominator!=1 or rp.denominator!=1: return 'nonintegral'
    Q=decode(int(rq),*mq); P=decode(int(rp),*mp)
    if Q is None or P is None: return 'decode'
    return list(W)+P+list(W)+Q


def physical_word(w):
    es=[]
    for blk in range(2*len(w)):
        a=w[blk%len(w)]
        es+=[1]*a+([3,1,2,1] if blk%2==0 else [1,2,1,5])
    return es
def is_rotation(f,e):
    if len(f)!=len(e): return False
    s=','.join(map(str,e+e))+','; t=','.join(map(str,f))+','
    return (','+t) in (','+s)
