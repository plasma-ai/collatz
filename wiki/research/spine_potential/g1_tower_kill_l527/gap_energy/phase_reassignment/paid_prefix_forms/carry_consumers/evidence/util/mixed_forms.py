"""First test of product/dense mixtures, keeping all primitive prices."""
from support import pc, require
from fractions import Fraction as F
import json
import sys
from pathlib import Path
sys.set_int_max_str_digits(0)


def mul(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]+=x*y
    return r


def mixed(m,n,extra,t,placement='spread'):
    odds=[s for s in range(m,m+n) if s%2]
    evens=[s for s in range(m,m+n) if not s%2]
    if placement=='first':chosen=odds[:extra]
    elif placement=='last':chosen=odds[len(odds)-extra:] if extra else []
    else:chosen=[odds[j*len(odds)//extra] for j in range(extra)] if extra else []
    unfilled=[s for s in odds if s not in chosen]
    psi=[F(1)]
    for s in evens:psi=mul(psi,[F(1),-t**(s//2)])
    for s in chosen:psi=mul(psi,[F(1),F(0),-t**s])
    # L_s(Psi) from the complete convolution identity; integer exponents.
    def fun(s,shift):
        return sum((x*t**(-((s*(j+shift))//2)) for j,x in enumerate(psi)),F(0))
    k=len(unfilled)
    if k:
        M=[[fun(s,j) for j in range(1,k+1)] for s in unfilled]
        rhs=[-fun(s,0) for s in unfilled]
        sol,rank=pc.rational_solution(M,rhs)
        require(sol is not None and rank==k, 'sol is not None and rank==k')
        psi=mul(psi,[F(1)]+sol)
    Q=[x*t**(-(j*j//4)) for j,x in enumerate(psi)]
    require(len(Q)-1<=m, 'len(Q)-1<=m')
    return Q
