"""Source-paid minimal-predecessor projection and exact near-graph first test."""
from __future__ import annotations
import bisect
import json
import math
from fractions import Fraction
from quotient_graph_probe import HERE, OUTPUT, source, require


def valuation(n):
    return (abs(n) & -abs(n)).bit_length()-1


def step(x,c=1,multiplier=3):
    z=multiplier*x+c
    e=valuation(z)
    return z//2**e,e


def retract(x,c=1):
    y,e=step(x,c)
    a=1 if e%2 else 2
    k=(e-a)//2
    r=(2**a*y-c)//3
    require(3*r+c==2**a*y,'paid predecessor')
    require(r%2==1,'odd predecessor')
    require(x==4**k*r+c*(4**k-1)//3,'full inverse level')
    return r,a,k


def inspect(w):
    c,xs,D=source(w)
    rs=[];as_=[];ks=[]
    for x in xs:
        r,a,k=retract(x,c)
        require(step(r,c)[0]==step(x,c)[0],'same immediate successor')
        rs.append(r);as_.append(a);ks.append(k)
    for i,r in enumerate(rs):
        next_r=retract(step(r,c)[0],c)[0]
        require(next_r==rs[(i+1)%len(rs)],'induced cycle')
    ordered=sorted(xs)
    sep=min(b-a for a,b in zip(ordered,ordered[1:]))
    off=[]
    for i,r in enumerate(rs):
        if ks[i]:
            j=bisect.bisect_left(ordered,r)
            near=min(abs(ordered[q]-r) for q in [j-1,j] if 0<=q<len(ordered))
            off.append(dict(phase=i,r_ratio=str(Fraction(r,c)),nearest_source_gap=str(Fraction(near,c)),a=as_[i],k=ks[i]))
    return dict(word=w,K=len(w),A=sum(w),G=D//c,c=c,
                min_source=str(Fraction(min(xs),c)),min_seed=str(Fraction(min(rs),c)),
                phase_separation=str(Fraction(sep,c)),off_cycle=off,
                seed_count=len(set(rs)),minimum_source=min(xs),minimum_seed=min(rs))
