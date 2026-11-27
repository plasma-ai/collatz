"""First test: a pd phase mask with randomness and arbitrarily long holes.

The written argument extends this finite fixture to infinitely many epochs.
Randomness inside bounded chunks prevents the long-hole repair from relying
on long periodic baseline blocks.  No infinite integer realization is claimed.
"""
from __future__ import annotations
import json
import math
import random
from pathlib import Path
from formal_selection import need, pd_mask, phase_hits, suffix_array


def gap_steps(g):
    small=[] if g%3==0 else ([2,2] if g%3==1 else [2])
    return small+[3]*((g-sum(small))//3)


def run():
    # If two mantissas lie in [7/5,141/100), their ratio lies strictly
    # between 140/141 and 141/140.  Check all possible short shift ratios.
    for d in range(1,84):
        for k in range(d+1):
            need(not (140*2**d<141*3**k and 140*3**k<141*2**d),
                 'no phase return before 84')
    N=60000
    hits=phase_hits(N)
    forced=[t for t in hits if 20000<=t<40000]
    edges=[0]+forced+[N]
    rng=random.Random(343)
    w=[1]*N
    first_diffs=[]; lengths=[]
    for a,b in zip(edges,edges[1:]):
        g=b-a
        need(g>=84,'forced separation')
        chunks=[84]*(g//84-1)+[84+g%84]
        t=a
        for L in chunks:
            lengths.append(L)
            # These two words first differ exactly two positions after t.
            first_diffs.append(t+2)
            steps=([2,3] if rng.getrandbits(1) else [3,2])+gap_steps(L-5)
            zeros=0
            for s in steps:
                if t<N: w[t]=0
                t+=s; zeros+=1
            need(3*zeros<=L+3,'per-chunk density')
        need(t==b,'all forced zeros paid')
    pd=set(pd_mask(w))
    visits=[t for t in hits if t in pd]
    need(not any(20000<=t<40000 for t in visits),'long phase hole')
    need(any(t<20000 for t in visits) and any(t>=40000 for t in visits),
         'pd phase visits outside hole')
    need(sum(w)*84>=55*N-84,'uniform expanding count bound')
    sa=suffix_array(w)
    rows=[]
    for J in (5000,20000,40000):
        inds=[i for i in sa if i<=J and w[i]]
        best=(0,0,0)
        for a,b in zip(inds,inds[1:]):
            l=0
            while max(a,b)+l<N and w[a+l]==w[b+l]: l+=1
            if l>best[0]: best=(l,min(a,b),max(a,b))
        rows.append(dict(J=J,max_lcp=best[0],pair=best[1:],
                    formal_log2_growth=sum(w[:J])*math.log2(3)-J))
    return dict(length=N,forcing_interval=[20000,40000],forced_zeros=len(forced),
                max_pd_gap=max(b-a for a,b in zip(sorted(pd),sorted(pd)[1:])),
                max_depth=2,odd_density=sum(w)/N,independent_coin_chunks=len(lengths),
                chunk_lengths=[min(lengths),max(lengths)],
                minimum_first_difference_gap=min(b-a for a,b in zip(first_diffs,first_diffs[1:])),
                rows=rows)
