"""Refine the already retained native arithmetic/harmonic seeds.

No target word is supplied. The graph is exhausted using the proved root
bound, and every admitted target is read from an actual repeated state.
This is a first test on declared sources, not an ordinary-source supplier.
"""
from collections import Counter, deque
from fractions import Fraction as F
from math import gcd
import json

from word_order import numerators
from arc_refinement import decode
from neighbor_refinement import neighbors
from finite_graph import maximum_root


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def seeds(w,m,b):
    D,N=numerators(w,m)
    xs=[F(b*n,D) for n in N]
    K,A,q=len(w),sum(w),xs[0].denominator
    starts={}
    count=0
    for div in divisors(gcd(K,A)):
        k,a=K//div,A//div
        dv=2**a-m**k
        Q=gcd(q,abs(dv))
        h=abs(b)*Q//gcd(abs(b)*Q,abs(dv))
        groups=[tuple(range(K))] if div==1 else [tuple(root+t*k for t in range(div)) for root in range(k)]
        for group in groups:
            values=[xs[i] for i in group]
            means=[('arithmetic',sum(values,F(0))/len(values)),
                   ('harmonic',F(len(values))/sum((1/x for x in values),F(0)))]
            for method,center in means:
                for corr in (-1,0,1):
                    for multiple in neighbors(Q*(center+corr)/h,1):
                        y=F(h*multiple,Q)
                        if y<=0:
                            continue
                        count+=1
                        starts.setdefault(k,{}).setdefault(y,dict(divisor=div,group=group,method=method,
                                                                center=str(center),correction=corr,seed=str(y)))
    return xs,starts,count


def early_cycle(xs,endpoint):
    seen={}
    for j,x in enumerate(xs+[endpoint]):
        if x in seen:
            i=seen[x]
            return i,j,tuple(xs[i:j])
        seen[x]=j
    return None


def refine_graph(initial,d,m,b,source_rank,native_q=None):
    todo=deque(sorted(initial));paths={x:[x] for x in initial};origins={x:x for x in initial}
    visited=set();counts=Counter();hits={};max_root=maximum_root(d,m,b)
    while todo:
        x=todo.popleft()
        if x in visited:
            continue
        visited.add(x)
        y,w,xs=decode(x,d,m,b)
        if y is None:
            counts['invalid']+=1;continue
        cycle=early_cycle(xs,y)
        if cycle:
            i,j,target=cycle
            rank=(j-i,max(target))
            if rank[0]>1 and rank<source_rank:
                canonical=min(target[t:]+target[:t] for t in range(len(target)))
                if canonical not in hits:
                    hits[canonical]=dict(start=initial[origins[x]],path=list(map(str,paths[x])),
                        terminal_seed=str(x),transient=i,word=w[i:j],values=list(map(str,target)),
                        period=rank[0],maximum=str(rank[1]),conductor=target[0].denominator)
                counts['lower_return']+=1
            else:
                counts['fixed_point' if rank[0]==1 else 'rank_failure']+=1
            continue
        D,N=numerators(w,m)
        z=F(b*N[0],D)
        if z<=0:
            counts['wrong_sign_root']+=1;continue
        if z>max_root:
            raise AssertionError('root bound')
        q=gcd(x.denominator if native_q is None else native_q,abs(D))
        counts['refine']+=1
        for nxt in neighbors(z,q):
            base_q=x.denominator if native_q is None else native_q
            if nxt>max_root+2 or base_q%nxt.denominator:
                raise AssertionError('finite native graph')
            if nxt not in paths:
                paths[nxt]=paths[x]+[nxt];origins[nxt]=origins[x];todo.append(nxt)
    return dict(length=d,initial=len(initial),visited=len(visited),complete=True,
                counts=dict(counts),hits=list(hits.values()))


def source_case(w,m=3,b=1,restore_source_grid=False):
    xs,starts,count=seeds(w,m,b)
    rank=(len(set(xs)),max(xs))
    return dict(word=w,m=m,b=b,source_q=xs[0].denominator,source_period=rank[0],source_max=str(rank[1]),
                original_attempts=count,restore_source_grid=restore_source_grid,
                refinements=[refine_graph(s,k,m,b,rank,xs[0].denominator if restore_source_grid else None)
                             for k,s in sorted(starts.items())])
