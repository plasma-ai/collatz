"""First test of bounded-support/shift repairs for pure-unit terminal triangles.

All tests here are formal local words, not ordinary or rational coverage.
The three phase chambers of each triple are determined exactly.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter
import json
import sys

def require(ok, message):
    if not ok: raise ArithmeticError(message)

def lg(x):
    k=x.numerator.bit_length()-x.denominator.bit_length()
    return k-1 if x<F(2)**k else k

def unit(x):
    if not x:return False
    n,d=abs(x.numerator),x.denominator
    for p in (2,3):
        while n%p==0:n//=p
        while d%p==0:d//=p
    return n==d==1

blocks=[(1,1,1,1),(3,1,1,1),(1,3,1,1),(1,1,3,1),(1,1,1,3)]
M=int(sys.argv[1]) if len(sys.argv)>1 else 4
counts=Counter(); records=[]; roots=set(); maxroot=F(0); literal_examples=[]
for bbs in product(blocks,repeat=M):
    w=sum(bbs,()); L=len(w)
    mu=[F(1)];off=[F(0)]
    for e in w:
        mu.append(3*mu[-1]/2**e);off.append((3*off[-1]+1)/2**e)
    # Full-span triples test whether unit slopes force a bounded separation.
    for n in range(1,L):
        cuts=sorted({F(1),F(2),*(F(2)**(lg(mu[i])+1)/mu[i] for i in (n,L))})
        for lo,hi in zip(cuts,cuts[1:]):
            theta=(lo+hi)/2
            hs=[0,lg(theta*mu[n]),lg(theta*mu[L])]
            H=max(hs);ws=[2**(H-h) for h in hs]
            cf=[ws[1]-ws[2],ws[2]-ws[0],ws[0]-ws[1]]
            if not all(cf):continue
            div=gcd(gcd(*cf[:2]),cf[2]);cf=[c//div for c in cf]
            lam=sum(c*mu[i] for c,i in zip(cf,(0,n,L)))
            const=sum(c*off[i] for c,i in zip(cf,(0,n,L)))
            counts['genuine_phase_shapes']+=1
            if not unit(lam):continue
            counts['unit_slope_shapes']+=1
            root=-const/lam
            virtual=[m*root+b for m,b in zip(mu,off)]
            integers=[(i,int(x)) for i,x in enumerate(virtual) if x.denominator==1 and x.numerator%2]
            if integers:
                counts['with_odd_integer_shift']+=1
                roots.update(x for _,x in integers)
                size=max(abs(x) for _,x in integers)
                rec=dict(word=w,labels=[0,n,L],height=hs,coeff=cf,slope=str(lam),root=str(root),
                         integral=integers,phase=[str(lo),str(hi)])
                if size>maxroot:
                    maxroot=F(size);records.append(rec)
                if all(x.denominator==1 and x.numerator%2 for x in virtual):
                    counts['entire_virtual_word_literal']+=1
                    if root!=-1 and len(literal_examples)<5:literal_examples.append(rec)
print(json.dumps(dict(blocks=M,counts=counts,integer_shifts=sorted(roots),record_shapes=records,
                      nonfixed_entire_literal_examples=literal_examples),indent=2))
