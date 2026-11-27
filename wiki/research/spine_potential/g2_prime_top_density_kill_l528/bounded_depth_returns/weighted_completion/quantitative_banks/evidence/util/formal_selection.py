"""Exact first tests for source-paid selection and two-sided agreement.

Finite formal words and their positive integer lifts are kept distinct.  The
mathematical almost-sure and infinite masking arguments are in attack.md.
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path


def need(c,m):
    if not c:
        raise SystemExit('FAILED: '+m)


def phase_hits(n):
    """Exact 7/5 <= 3^ceil(t log_3 2)/2^t < 141/100."""
    p=1
    hits=[]
    for t in range(n):
        q=2**t
        while p<q:
            p*=3
        if 5*p>=7*q and 100*p<141*q:
            hits.append(t)
    return hits


def word_from_forced_zeros(N, forced):
    zeros=[0]+list(forced)+[N]
    need(all(b-a>=2 for a,b in zip(zeros,zeros[1:])), 'forced zeros separated')
    w=[1]*(N+1)
    for a,b in zip(zeros,zeros[1:]):
        w[a]=0
        gap=b-a
        small=[] if gap%3==0 else ([2,2] if gap%3==1 else [2])
        steps=small+[3]*((gap-sum(small))//3)
        t=a
        for d in steps:
            t+=d
            w[t]=0
        need(t==b, 'exact zero bridge')
    return w[:-1]


def pd_mask(w):
    # Append a fixed period with bounded runs; the scored prefix then has its
    # genuine infinite formal pd labels, not labels inferred from a truncation.
    ww=w+[0,1,1,0,1,1,0,1,1,0]
    depth=[0]*len(ww)
    for t in range(len(ww)-2,-1,-1):
        depth[t]=depth[t+1]+1 if ww[t] else 0
    pd=[]
    top=-10**20
    for t in range(len(ww)-1,-1,-1):
        s=3*depth[t]-2*t
        if s>=top:
            if t<len(w): pd.append(t)
            top=s
    pd.reverse()
    need(max(depth)<=2, 'odd runs at most two')
    need(pd==[i for i,b in enumerate(w) if b], 'pd exactly odd positions')
    return pd


def positive_lift(w):
    E=0; P=1
    for t,b in enumerate(w):
        if b:
            P*=3; E*=3
        else:
            E+=2**t
    mod=2**len(w)
    z0=(-E*pow(P,-1,mod))%mod
    if z0<2: z0+=mod
    x=z0-1
    for b in w:
        need(x%2==b, 'literal same seed branch')
        x=(3*x+1)//2 if b else x//2
    need(mod*(x+1)==P*z0+E, 'whole original prefix')
    return dict(seed_bits=z0.bit_length(), log2_seed=math.log2(z0),
                endpoint_bits=(x+1).bit_length(),
                formal_multiplier_log2=math.log2(P)-len(w),
                global_pd_not_claimed=True)


def masking():
    N=12000
    hits=phase_hits(N)
    need(min(b-a for a,b in zip(hits,hits[1:]))>=20, 'phase hits separated')
    forced=[t for t in hits if 4000<=t<8000]
    w=word_from_forced_zeros(N,forced)
    pd=set(pd_mask(w))
    visits=[t for t in hits if t in pd]
    need(not any(4000<=t<8000 for t in visits), '4000-step pd arc avoidance')
    need(any(t<4000 for t in visits) and any(t>=8000 for t in visits),
         'same arc seen on either side')
    need(sum(w)/N>math.log(2)/math.log(3), 'expanding formal density')
    lifts=[]
    for n in (600,1200,2400):
        ff=[t for t in phase_hits(n) if n//3<=t<2*n//3]
        ww=word_from_forced_zeros(n,ff)
        lifts.append(dict(length=n,forced=len(ff),**positive_lift(ww)))
    return dict(length=N,forced=len(forced),min_hit_gap=min(b-a for a,b in zip(hits,hits[1:])),
                pd_count=len(pd),max_pd_gap=max(b-a for a,b in zip(sorted(pd),sorted(pd)[1:])),
                pd_arc_visits=len(visits),empty_pd_arc_interval=[4000,8000],
                odd_density=sum(w)/N,positive_lifts=lifts)


def suffix_array(w):
    n=len(w)
    sa=list(range(n)); rank=w[:]; step=1
    while step<n:
        sa.sort(key=lambda i:(rank[i],rank[i+step] if i+step<n else -1))
        new=[0]*n
        for a,b in zip(sa,sa[1:]):
            new[b]=new[a]+((rank[a],rank[a+step] if a+step<n else -1)
                         !=(rank[b],rank[b+step] if b+step<n else -1))
        rank=new
        if rank[sa[-1]]==n-1: break
        step*=2
    return sa


def iid_exact(p, seed):
    rng=random.Random(seed)
    w=[]
    for _ in range(14000):
        w.extend([1,0] if rng.random()<p else [1,1,0])
    sa=suffix_array(w)
    ans=[]
    for J in (1000,4000,16000):
        selected=[i for i in sa if i<=J and w[i]]
        best=(0,0,0)
        for i,j in zip(selected,selected[1:]):
            l=0
            while max(i,j)+l<len(w) and w[i+l]==w[j+l]: l+=1
            if l>best[0]: best=(l,min(i,j),max(i,j))
        ans.append(dict(J=J,max_lcp=best[0],pair=best[1:],
                    growth=sum(w[:J])*math.log2(3)-J))
    return dict(p=p,letters=len(w),rows=ans)



def run():
    return dict(masking=masking(), iid=[iid_exact(.1,31), iid_exact(.2,32)])
