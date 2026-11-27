"""Arithmetic past collisions for the 10/110 test class, with same-seed lifts.

For z=(q-2)x+sign, a depth-d block 1^d0 is
z' = q^d z/2^(d+1) + sign/2.  At block endpoints z=sign/2 mod q.
Different last depths 1 and 2 differ exactly at the next q-adic digit.
"""
from __future__ import annotations
import json
import math
import random
from pathlib import Path


def need(c,m):
    if not c: raise SystemExit('FAILED: '+m)


def valuation(x,q):
    if not x: return None
    x=abs(x); k=0
    while x%q==0: x//=q; k+=1
    return k


def test(q,sign):
    rng=random.Random(931)
    ds=[1 if rng.randrange(5)==0 else 2 for _ in range(240)]
    word=[b for d in ds for b in [1]*d+[0]]
    P=1; E=0
    for t,b in enumerate(word):
        if b: P*=q; E*=q
        else: E+=sign*2**t
    mod=2**len(word)
    z0=(-E*pow(P,-1,mod))%mod
    while z0<q+2 or (z0-sign)%(q-2): z0+=mod
    x=(z0-sign)//(q-2)
    z=z0; ends=[z]
    for d in ds:
        for b in [1]*d+[0]:
            need(x%2==b and z==(q-2)*x+sign, 'fixed original source')
            x=(q*x+sign)//2 if b else x//2
            z=q*z//2 if b else (z+sign)//2
            need(x>0, 'positive original finite history')
        need((2*z-sign)%q==0, 'common endpoint q-adic residue')
        ends.append(z)
    checked=0; max_common=0
    for i in range(2,len(ends)):
        for j in range(i+1,len(ends)):
            k=0; odds=0
            while i-k>1 and ds[i-k-1]==ds[j-k-1]:
                odds+=ds[i-k-1]; k+=1
            # Both predecessor endpoints must be after the first block.
            if i-k<=1 or ds[i-k-1]==ds[j-k-1]: continue
            actual=valuation(ends[j]-ends[i],q)
            need(actual==1+odds, 'exact arithmetic collision equals suffix code')
            checked+=1; max_common=max(max_common,k)
    return dict(q=q,sign=sign,original_seed_bits=((z0-sign)//(q-2)).bit_length(),
                letters=len(word),checked_pairs=checked,max_common_suffix=max_common,
                no_unpaid_q_adic_excess=True)



def run():
    return [test(q, sign) for q, sign in ((3,1),(3,-1),(5,1))]
