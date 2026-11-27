"""Exact boundary-content selector, separate from a monic representation."""
from pathlib import Path
from math import gcd
from functools import reduce
import sys, json
from flint import fmpz_mat

ROOT=Path(__file__).resolve().parents[1]/"output"
from codewords import codes
A,B,d=3**40,2**63,3**19
delta=(A-B)*d

def need(v,msg):
    if not v: raise RuntimeError(msg)

def valuation(x):
    x=abs(x)
    return (x & -x).bit_length()-1 if x else None

def analyze(bits,w,N):
    V=fmpz_mat([bits[m:m+w] for m in range(N)])
    H,T=V.hnf(transform=True)
    need(T*V==H and abs(int(T.det()))==1,'saturated kernel transform')
    rows=[[int(T[i,j]) for j in range(N)] for i in range(N)
          if all(H[i,j]==0 for j in range(w))]
    K=fmpz_mat(rows).lll()
    rows=[[int(x) for x in row] for row in K.tolist()]
    need(all(sum(c[m]*bits[m+j] for m in range(N))==0
             for c in rows for j in range(w)), 'kernel contact')
    tails=[[sum(c[m]*bits[m+w+j] for m in range(N)) for j in range(w)]
           for c in rows]
    content=reduce(gcd,(abs(t[0]) for t in tails),0)
    candidates=[]
    for c,tail in zip(rows,tails):
        Tcarry=0
        for u,bj in enumerate(tail,1):
            Tcarry=A*Tcarry+B**(u-1)*bj
            s=valuation(Tcarry)
            if s is not None and s<63*u:
                D=max(i for i,x in enumerate(c) if x)
                norm=sum(abs(x) for x in c)
                candidates.append({'coefficients':c,'D':D,'norm':norm,'lookahead':u,
                                   'residuals':tail[:u],'carry':str(Tcarry),'s':s})
                break
    chosen=min(candidates,key=lambda x:(x['norm'].bit_length()+x['D'],x['lookahead'])) if candidates else None
    return {'w':w,'N':N,'rank':V.rank(),'content':content,'content_v2':valuation(content),
            'dimension':len(rows),'candidate_count':len(candidates),'selected':chosen,
            'prefix':bits[:N+2*w-1]}
