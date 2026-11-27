"""Exact height-one successor profiles and the matched-binomial selector.

Each s-chain has an initial string of ones. The chain from zero is zero.
All wrapping rises of size at most one are admissible. No sampled profile
is claimed to exhaust a larger class.
"""
import sys
from itertools import product
from math import gcd
import json,time
import flint
from common import word_data
from member_tests import canonical,norm
from norm_divisibility_branch import best_division
from target_cells import minimum_numerator


def profiles(k,e):
    s=e-k
    chains=[list(range(a,k,s)) for a in range(1,s)]
    for lens in product(*(range(len(ch)+1) for ch in chains)):
        p=[0]*k
        for ch,n in zip(chains,lens):
            for r in ch[:n]:p[r]=1
        yield p


def word(p,e):
    k=len(p);s=e-k
    return tuple(1+int(j*e%k>=k-s)+p[j*e%k]-p[(j+1)*e%k] for j in range(k))


def polynomial(p):
    # 2H=2-2(1-alpha^-1) sum_Z alpha^-r, multiplied by alpha.
    # alpha^K=2, r>0; this has the same norm core as canonical(w).
    k=len(p);v=[0]*k;v[1]=2
    for r in range(1,k):
        if p[r]:
            v[k-r]+=1
            if r==1:v[0]-=2
            else:v[k-r+1]-=1
    return v


def run(k,e):
    if gcd(k,e)!=1 or not k<e<2*k or 2**e<=3**k:raise ValueError('cell')
    if 2**e*5**k>16**k:raise ValueError('mean cap')
    D=2**e-3**k;f=flint.fmpz_poly([-2]+[0]*(k-1)+[1])
    t0=time.monotonic();count=0;eligible=0;branches=[];checks=0
    for p in profiles(k,e):
        count+=1;v=polynomial(p);N=norm(v,f)
        if count<=10:
            w=word(p,e)
            if min(w)<1 or sum(w)!=e or norm(canonical(w),f)!=N:
                raise RuntimeError(('profile identity',p,w,N,norm(canonical(w),f)))
            checks+=1
        if N%D:continue
        w=word(p,e);C=word_data(w)[4]
        if minimum_numerator(w,C,D)<5*D:continue
        eligible+=1
        branches.append(dict(word=w,profile=p,G=gcd(C,D),norm=N,
                             best=best_division(v,k,e,D,f)))
    return dict(K=k,E=e,D=D,profiles=count,identity_checks=checks,
                eligible_norm_branches=eligible,branches=branches,
                seconds=round(time.monotonic()-t0,3))


if __name__=='__main__':
    for cell in sys.argv[1:]:
        print(json.dumps(run(*map(int,cell.split(',')))),flush=True)
