"""First tests of bounded-complexity supply and backward arithmetic contact."""
from math import gcd, log2
from pathlib import Path
import json
import random

from .content import word_data, signed_budget, require


def v3(x):
    if not x:
        return None
    r=0
    while x%3==0:
        r+=1;x//=3
    return r


def no_suffix_contact():
    rows=[]
    for r in range(1,8):
        k=2*3**(r-1)
        p='1'*r
        w='1'*(2*k)+'0'*k
        a,b,e,A,g,kk,nn=word_data(w)
        require(A>0,'expanding counterexample')
        require(p[-1]!=w[-1],'no common suffix')
        c=min(r,v3(2**r*nn))
        require(c==r,'unbounded arithmetic backward contact')
        rows.append(dict(r=r,length=len(w),common_suffix=0,c=c,g_bits=g.bit_length()))
    return rows


def short_arithmetic_contacts():
    rng=random.Random(4303)
    best={}
    for trial in range(30000):
        # Both single and double zero gaps; bounded runs of ones.
        w=''.join(rng.choice(('10','110','1110','1110','1110','1110','1110','100','10000')) for _ in range(25))
        a,b,e,A,g,k,n=word_data(w)
        if A<=0:continue
        r=v3(e)
        if r and (r not in best or len(w)<len(best[r]['word'])):
            best[r]=dict(word=w,valuation=r,L=len(w),O=w.count('1'),g=g)
    return dict(trials=30000,examples=list(best.values()))


def fibonacci_supply():
    a,b='0','01'
    while len(b)<3000:a,b=b,b+a
    tape=''.join('110' if c=='0' else '1110' for c in b)
    rows=[]
    gamma=3*log2(3)/4-1
    for n in (16,32,64,128,256,512,1024):
        seen={}
        for s in range(len(tape)-n):
            key=tape[s:s+n]
            if key in seen:
                t=seen[key]
                row=signed_budget(tape,t,s)
                if row is not None:
                    require(row['M']>=s+n,'repeated block precision')
                    rows.append(dict(n=n,t=t,s=s,M=row['M'],
                                     surplus=row['surplus'],surplus_floor=n-gamma*s,
                                     measured_complexity=len({tape[j:j+n] for j in range(len(tape)-n)})))
                    break
            else:seen[key]=s
    return rows


def high_complexity():
    from . import fixtures as old
    rows=[]
    for k in (3,4,5,6,7,8):
        cycle=old.growing.de_bruijn(k)
        macro=cycle+cycle[:k+2]
        blocks=['110' if c==0 else '1110' for c in macro]
        tape=''.join(blocks)
        starts=[0]
        for w in blocks:starts.append(starts[-1]+len(w))
        factors={tape[t:t+4*k] for t in starts[:2**k]}
        require(all(len(tape[t:t+4*k])==4*k for t in starts[:2**k]),'enough suffix')
        require(len(factors)==2**k,'binary factor lower bound')
        rows.append(dict(k=k,binary_length=4*k,distinct_factors=len(factors)))
    return rows
