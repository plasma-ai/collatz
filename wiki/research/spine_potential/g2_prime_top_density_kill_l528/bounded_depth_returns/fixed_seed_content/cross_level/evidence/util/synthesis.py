"""Shortest nontrivial arithmetic return F_w(0)=0 modulo 3^r.

This is finite residue synthesis, never a positive-integer occurrence claim.
Leading ones leave F_w(0) unchanged and can make the complete multiplier >1.
"""
from collections import deque
from math import gcd
from pathlib import Path
import json
from .content import word_data, require


def shortest(r):
    m=3**r
    inv2=(m+1)//2
    source=inv2
    parents={source:(None,'0')}
    q=deque([source])
    last=None
    while q:
        x=q.popleft()
        # Stopping on the zero edge distinguishes a vanishing all-ones form.
        nxt=((x+1)*inv2)%m
        if nxt==0:
            last=(x,'0')
            break
        if nxt not in parents:
            parents[nxt]=(x,'0');q.append(nxt)
        nxt=3*x*inv2%m
        # A zero through branch 1 is also useful, but choose the final zero
        # case here; reaching zero would reset to the source on next branch 0.
        if nxt!=0 and nxt not in parents:
            parents[nxt]=(x,'1');q.append(nxt)
    require(last is not None,'zero-return existence')
    x,bit=last
    bits=[bit]
    while x is not None:
        prev,bit=parents[x];bits.append(bit);x=prev
    w=''.join(reversed(bits))
    a,b,e,A,g,k,n=word_data(w)
    require(e%m==0 and e!=0,'nonzero deposit divisible by 3^r')
    leading=0
    while a<=b:
        a*=3;b*=2;leading+=1
    expanded='1'*leading+w
    a,b,e,A,g,k,n=word_data(expanded)
    require(A>0 and e%m==0,'expanding contact')
    valuation=0;ee=e
    while ee%3==0:valuation+=1;ee//=3
    return dict(r=r,residue_states=len(parents),word=w,length=len(w),
                odd_count=w.count('1'),zero_run=max(map(len,w.split('1'))),
                leading_ones=leading,expanded_length=len(expanded),valuation=valuation,
                g=g)
