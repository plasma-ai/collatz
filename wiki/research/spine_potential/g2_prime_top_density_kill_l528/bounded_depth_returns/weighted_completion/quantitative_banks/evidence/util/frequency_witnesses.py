"""Exact low-frequency countertest for a pairwise-separation shortcut."""

import json
from pathlib import Path


def run(M):
    kk=[]
    for s in range(M+1):
        k=0
        while 3**k<2**s:
            k+=1
        kk.append(k)
    nn=[3**k*2**(M-s) for s,k in enumerate(kk)]
    sums=[(0,0)]
    for s,n in enumerate(nn):
        sums += [(v+n,b|(1<<s)) for v,b in sums]
    sums.sort()
    delta,i=min((b[0]-a[0],j) for j,(a,b) in enumerate(zip(sums,sums[1:])))
    a,b=sums[i],sums[i+1]
    cc=[((b[1]>>s)&1)-((a[1]>>s)&1) for s in range(M+1)]
    if sum(c*n for c,n in zip(cc,nn)) != delta or delta<=0:
        raise AssertionError('signed frequency identity')
    pairmin=min(abs(x-y) for i,x in enumerate(nn) for y in nn[:i])
    return dict(M=M,frequencies=nn,minimum_pair_separation=pairmin,
                signed_sum=delta,coefficients=cc,
                support=sum(c!=0 for c in cc),
                all_coefficients_in_minus_one_zero_one=True,
                no_probability_or_source_gain_claimed=True)
