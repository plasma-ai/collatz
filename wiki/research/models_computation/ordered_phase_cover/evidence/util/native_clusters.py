"""First tests of native single-bit separation and the cluster-extraction repair.

Uses exact integers for every conclusion. Translated windows below are deliberate
tests of a stronger proposed extraction step, not ordinary cyclic profiles.
"""
from __future__ import annotations

from fractions import Fraction as F

import numpy as np

from .joint_majorant import classes
from .core import require as req
from .residue_cubes import bounds


def tagged_cube(r,A,M,n,q,s0):
    Q2,Q3=2**M,3**n
    N=((M+1)*r+A-1)//A
    t=A-r
    b2=-pow(3,-1,Q2)
    left=[]
    for i in range(1,N):
        p=(q+i*A)//r+s0
        b2-=pow(3,-i-1,Q2)*pow(2,p,Q2)
        if 0<(q+i*A)%r<t and p-1<M:
            left.append((p-1,i+1,F(2**(p-1),3**(i+1))))
    b3=0
    right=[]
    for j in range(1,n+1):
        tden=-((q-j*A)//r)-s0
        c=3**(j-1)*pow(2,-tden,Q3)%Q3
        b3+=c
        if 0<(q-j*A)%r<t:
            right.append((j-1,tden+1,-F(3**(j-1),2**(tden+1))))
    def cube(base, terms, mod):
        vals=[(base%mod,0)]
        for j,(_,_,u) in enumerate(terms):
            d=u.numerator*pow(u.denominator,-1,mod)%mod
            vals += [((x+d)%mod,mask|(1<<j)) for x,mask in vals]
        req(len({x for x,_ in vals})==len(vals),'native cube labels unique')
        return sorted(vals)
    return left,right,cube(b2,left,Q2),cube(b3,right,Q3)


def separation(r,A,M,n,q,s0):
    Q2,Q3=2**M,3**n
    Q=Q2*Q3
    left,right,_,_=tagged_cube(r,A,M,n,q,s0)
    tested=0
    min_distance=None
    worst_ratio=None
    for p,i,u in left:
        req(0<=p<M and i>0,'nontrivial binary native coefficient')
        for qv,t,v in right:
            req(0<=qv<n and t>0,'nontrivial ternary native coefficient')
            g=2**p*3**qv
            for sign in [-1,1]:
                f=u.numerator*pow(u.denominator,-1,Q2)%Q2
                gmod=sign*v.numerator*pow(v.denominator,-1,Q3)%Q3
                z=f+Q2*((gmod-f)*pow(Q2,-1,Q3)%Q3)
                d=min(z,Q-z)
                req(d>0 and d%g==0,'forced exact prime valuations')
                # Each pure-prime numerator difference is nonzero and divisible
                # by the corresponding complete endpoint modulus.
                req(Q <= d*(d/u+1)*(d/abs(v)+1),'exact pure-prime separation')
                cubic=(1/u+1)*(1/abs(v)+1)*d**3
                req(Q<=cubic,'uniform cubic consequence')
                ratio=F(cubic,Q)
                if min_distance is None or d<min_distance['d']:
                    min_distance=dict(p=p,i=i,q=qv,t=t,sign=sign,d=d,
                                      u=str(u),v=str(v),g=g)
                if worst_ratio is None or ratio<worst_ratio:
                    worst_ratio=ratio
                tested+=1
    return dict(r=r,A=A,M=M,n=n,rank=q,s0=s0,pairs=tested,
                min_distance=min_distance,least_cubic_ratio=str(worst_ratio))


def cluster(r,A):
    low,hi=bounds(r,A)
    high=3*hi+1
    W=high-low
    M=high.bit_length()
    n=0
    while 3**n<=high:n+=1
    Q2,Q3=2**M,3**n
    Q=Q2*Q3
    # One deterministic largest class; no independent rank choice at the ends.
    best=max(classes(r,A,M,n),key=lambda z:(len(z[3])*len(z[4]),-z[0],-z[1]))
    q,s0,N,xs,ys=best
    req(N+n<r,'disjoint endpoint bits in this finite test')
    left,right,L,R=tagged_cube(r,A,M,n,q,s0)
    req(xs==[x for x,_ in L] and ys==[y for y,_ in R],'tagged and prior cube agree')
    inv=pow(Q2,-1,Q3)
    es=np.array([x*(1-Q2*inv)%Q for x in xs],dtype=np.uint64)
    vs=np.array([Q2*(y*inv%Q3) for y in ys],dtype=np.uint64)
    req(2*Q<2**64,'unsigned native CRT arithmetic has no overflow')
    flat=((es[:,None]+vs[None,:])%np.uint64(Q)).reshape(-1)
    order=np.argsort(flat)
    vals=flat[order]
    req(np.all(vals[1:]>vals[:-1]),'distinct complete CRT pairs')
    # No cyclic wrap can reach more than the points in the initial W interval.
    tail=vals[vals<=W]
    doubled=np.concatenate([vals,tail+np.uint64(Q)])
    ends=np.searchsorted(doubled,vals+np.uint64(W),side='right')
    counts=ends-np.arange(len(vals))
    k=int(np.argmax(counts))
    end=int(ends[k])
    selected=[]
    for idx in range(k,end):
        orig_idx=idx%len(vals)
        pair=int(order[orig_idx])
        li,ri=divmod(pair,len(ys))
        selected.append(dict(x=int(doubled[idx]),f=L[li][0],g=R[ri][0],
                             left_mask=L[li][1],right_mask=R[ri][1]))
    distances=[]
    for a in range(len(selected)):
        for b in range(a+1,len(selected)):
            x,y=selected[a],selected[b]
            distances.append(dict(i=a,j=b,delta=y['x']-x['x'],
                                  hamming_left=(x['left_mask']^y['left_mask']).bit_count(),
                                  hamming_right=(x['right_mask']^y['right_mask']).bit_count()))
    return dict(r=r,A=A,M=M,n=n,rank=q,s0=s0,W=W,Q=str(Q),
                E2=len(left),E3=len(right),CRT_points=len(flat),
                largest_translated_cluster=int(counts[k]),points=selected,
                pair_distances=distances,
                any_joint_one_bit_pair=any(d['hamming_left']==d['hamming_right']==1 for d in distances),
                separation=separation(r,A,M,n,q,s0))


def combinatorial_countermodels():
    E=12
    even=[x for x in range(1<<E) if x.bit_count()%2==0]
    req(len(even)==2**(E-1),'large parity subcube slice')
    # A one-bit flip reverses parity; this is checked by neighbors, not O(N^2).
    evenset=set(even)
    req(all((x^(1<<i)) not in evenset for x in even for i in range(E)),
        'no coordinate-one-bit pair')
    N=64
    base=2*N*N
    xs=[base*i+i*i for i in range(N)]
    pair_sums={}
    for i in range(N):
        for j in range(i,N):
            s=xs[i]+xs[j]
            req(s not in pair_sums,'Sidon pair sums distinct')
            pair_sums[s]=(i,j)
    req(N**16>xs[-1]+1,'many more than window to the one-sixteenth points')
    return dict(parity_bits=E,parity_points=len(even),one_bit_edges=0,
                sidon_N=N,sidon_window=xs[-1]+1,distinct_unordered_sums=len(pair_sums))
