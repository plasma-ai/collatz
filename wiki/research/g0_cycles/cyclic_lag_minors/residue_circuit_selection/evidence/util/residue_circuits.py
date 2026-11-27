"""Selected alternating circuits of the two-prime phase residue graph.

An edge is an actual shortcut phase. Its left endpoint is x mod 2^h and
right endpoint x mod 3^t. Every even graph circuit gives a signed sum of
actual labels divisible by M=2^h 3^t. We inspect a deterministic spanning
forest's entire fundamental circuit basis, in each declared precision pair.
This is not a complete search over all circuits or all integral combinations.

The rational value is only a cheap rejection filter. Successful certificates
are proved from local window residues, an independently binned root interval,
the exact actual-label affine form and integer-root avoidance. Common-denominator
source replay is used as a check, never as the height bound.
"""
from checks import require
import circuit_paths
import json
import math
import sys
import time
from fractions import Fraction as F
from pathlib import Path
from audit import source, ASSET, lb

HERE=circuit_paths.OUTPUT
UTIL=circuit_paths.CONTEXT_UTIL
sys.path.append(str(UTIL))
from refined_and_signed import mass_bins


def shortcut(w):
    return [b for a in w for b in [1]+[0]*(a-1)]


def data_source(w):
    D,odd=source(w)
    cut=min(range(len(w)),key=odd.__getitem__)
    wr=w[cut:]+w[:cut]
    D,odd=source(wr)
    bits=shortcut(wr); N=len(bits)
    ns=[]; n=odd[0]
    alphas=[]; p=1
    for i,bit in enumerate(bits):
        ns.append(n)
        alphas.append(p << (N-i))
        top=(3*n+D) if bit else n
        require(top % 2 == 0, 'residue_circuits.py: top % 2 == 0')
        n=top//2
        if bit:p*=3
    require(n == ns[0], 'residue_circuits.py: n == ns[0]')
    lo,hi=mass_bins(wr,16)
    require(lo < F(ns[0], D) < hi, 'residue_circuits.py: lo < F(ns[0], D) < hi')
    return wr,bits,D,ns,alphas,lo,hi,cut


def precision_graph(ns,D,h,t,prime=3,ordering=None):
    U,V=1<<h,prime**t
    iu,iv=pow(D,-1,U),pow(D,-1,V)
    vertices={}; edges=[]
    def vertex(key):
        if key not in vertices:vertices[key]=len(vertices)
        return vertices[key]
    for i,n in enumerate(ns):
        u=vertex((0,n*iu%U));v=vertex((1,n*iv%V))
        edges.append((u,v,i))
    count=len(vertices)
    par=list(range(count));size=[1]*count
    tree=[[] for _ in range(count)];extra=[]
    def find(v):
        while par[v]!=v:
            par[v]=par[par[v]];v=par[v]
        return v
    # A short-label spanning forest is a declared basis, not an optimization
    # theorem. Sorting is diagnostic; certificates justify their chosen rows.
    order_values=ns if ordering is None else ordering
    for u,v,i in sorted(edges,key=lambda edge:order_values[edge[2]]):
        a,b=find(u),find(v)
        if a==b:
            extra.append((u,v,i));continue
        if size[a]<size[b]:a,b=b,a
        par[b]=a;size[a]+=size[b]
        tree[u].append((v,i,1));tree[v].append((u,i,-1))
    parent=[-1]*count;depth=[0]*count;pe=[None]*count;pot=[0]*count
    for root in range(count):
        if parent[root]!=-1:continue
        parent[root]=root;stack=[root]
        while stack:
            u=stack.pop()
            for v,i,sign in tree[u]:
                if parent[v]!=-1:continue
                parent[v]=u;depth[v]=depth[u]+1;pe[v]=(i,-sign)
                pot[v]=pot[u]+sign*ns[i]
                stack.append(v)
    def cycle(u,v,i):
        coeff=[(i,1)]
        while u!=v:
            if depth[u]>=depth[v]:
                j,sign=pe[u];coeff.append((j,-sign));u=parent[u]
            else:
                j,sign=pe[v];coeff.append((j,sign));v=parent[v]
        return coeff
    return edges,extra,pot,cycle,len(vertices)


def local_check(bits,phase,h,t,res2,res3):
    N=len(bits)
    P,S=1,0
    for j in range(h):
        b=bits[(phase+j)%N]
        P*=3 if b else 1
        S=(3*S+(1<<j)) if b else S
    require(-S * pow(P, -1, 1 << h) % (1 << h) == res2, 'residue_circuits.py: -S * pow(P, -1, 1 << h) % (1 << h) == res2')
    steps=odds=0
    while odds<t:
        steps+=1;odds+=bits[(phase-steps)%N]
    S=0
    for j in range(steps):
        b=bits[(phase-steps+j)%N]
        S=(3*S+(1<<j)) if b else S
    require(S * pow(1 << steps, -1, 3 ** t) % 3 ** t == res3, 'residue_circuits.py: S * pow(1 << steps, -1, 3 ** t) % 3 ** t == res3')
    return [phase-steps,phase+h]
