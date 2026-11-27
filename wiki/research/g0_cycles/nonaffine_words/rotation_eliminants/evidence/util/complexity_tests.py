"""Finite first test of literal two-block Christoffel complexity."""
from itertools import product
from math import gcd
from pathlib import Path
import json
import random

from rotation_tests import carry, need


def canon(w):
    w = tuple(w)
    return min(w[i:]+w[:i] for i in range(len(w)))


def primitive(w):
    return all(w != w[:i]*(len(w)//i)
               for i in range(1,len(w)) if len(w)%i == 0)


def complexity(w):
    w = tuple(w)
    k = len(w)
    # Singleton cycles have no two-nonempty-block presentation.
    if k == 1:
        return None
    rotations = [w[i:]+w[:i] for i in range(k)]
    for h in range(2,k+1):
        for k0 in range(1,h):
            k1 = h-k0
            for n0 in range(1,(k-k1)//k0+1):
                left = k-n0*k0
                if left <= 0 or left%k1:
                    continue
                n1 = left//k1
                if gcd(n0,n1) != 1:
                    continue
                n = n0+n1
                sig = [int((j*n1)%n >= n0) for j in range(n)]
                first1 = sig.index(1)*k0
                for r in rotations:
                    bs = (r[:k0],r[first1:first1+k1])
                    if tuple(e for b in sig for e in bs[b]) == r:
                        return dict(K=k,h=h,c=h/k,blocks=bs,
                                    multiplicities=(n0,n1),rotation=r)
    raise ValueError('trivial split must exist')


def literal_cycle(m,d,x):
    x0=x
    word,orbit=[],[]
    while True:
        orbit.append(x)
        y=m*x+d
        e=(y&-y).bit_length()-1
        x=y//2**e
        word.append(e)
        if x==x0:
            break
        need(len(word)<100,'known control closes')
    dd=2**sum(word)-m**len(word)
    need(x0*dd == d*carry(word,m),'literal fixed-point equation')
    return dict(m=m,d=d,orbit=orbit,word=word,
                conductor=abs(dd)//gcd(abs(dd),carry(word,m)),
                complexity=complexity(word))


def bound_checks():
    tested=0
    rng=random.Random(2718)
    for _ in range(5000):
        m=rng.choice((3,5))
        b0=tuple(rng.randint(1,8) for _ in range(rng.randint(1,9)))
        b1=tuple(rng.randint(1,8) for _ in range(rng.randint(1,9)))
        h,b=len(b0+b1),sum(b0+b1)
        c0,c1=carry(b0,m),carry(b1,m)
        d0,d1=2**sum(b0)-m**len(b0),2**sum(b1)-m**len(b1)
        delta=c1*d0-c0*d1
        need(delta==carry(b0+b1,m)-carry(b1+b0,m),'commutator identity')
        # The specialized bound is for the spread of carries at fixed (h,b),
        # not for the largest carry itself.
        if m==3:
            need(abs(delta)<2**(b-h+1)*3**(h-1), 'sharp carry-difference bound')
        tested+=1
    k=1636
    need(9*4**k>16*(2*k)**28*3**k,'exact repeated-both contradiction base')
    need(4*(k+1-28)>3*(k+1),'monotone ratio lower bound')
    return dict(commutator_tests=tested,
                exact_base_K=k,repeated_both_contradiction=True)


def main():
    controls={
        'ordinary':literal_cycle(3,1,1),
        'minus5':literal_cycle(3,-1,5),
        'minus17':literal_cycle(3,-1,17),
        'five13':literal_cycle(5,1,13),
        'five17':literal_cycle(5,1,17),
        'five1':literal_cycle(5,1,1),
        'negative5':literal_cycle(3,1,-5),
        'negative17':literal_cycle(3,1,-17),
    }
    pw=(1,)*12+(2,3,7)
    pd=2**sum(pw)-3**len(pw)
    controls['large_prime_source']=dict(word=pw,
        conductor=pd//gcd(pd,carry(pw)),complexity=complexity(pw))
    changed=(1,2,2,2,2,2,2)
    controls['forcing6005']=dict(word=changed,
        conductor=(2**sum(changed)-3**len(changed))//
        gcd(2**sum(changed)-3**len(changed),carry(changed)),
        complexity=complexity(changed))
    rows=[]
    seen=set()
    for k in range(2,10):
        for w in product((1,2),repeat=k):
            if not primitive(w) or sum(w)*2<=3*k:
                continue
            r=canon(w)
            if r in seen:
                continue
            seen.add(r)
            d=2**sum(r)-3**k
            if d<=0:
                continue
            q=d//gcd(d,carry(r))
            if q<=100:
                rows.append(dict(word=r,q=q,complexity=complexity(r)))
    summary={}
    for q in sorted(set(row['q'] for row in rows)):
        rs=[r for r in rows if r['q']==q]
        summary[q]=dict(count=len(rs),min_c=min(r['complexity']['c'] for r in rs),
                        max_c=max(r['complexity']['c'] for r in rs))
    result=dict(bounds=bound_checks(),controls=controls,native_rows=rows,
                summary=summary)
    return result
