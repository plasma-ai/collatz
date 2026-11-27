"""Exact signed-difference graph for two-slot covers of separation t.

3d+(2^t-1)=sign*2^b*d_next. Negative sign is allowed only for b>=t+1.
Any odd-sign cycle must contain an odd d in (-(2^t-1)/3,0).
Reachable graph closure is certified only if neither bound is reached.
"""
from collections import deque
import json,time,sys


def graph(t,cap=300000,bits=256):
    B=2**t-1;seeds=[-d for d in range(1,(B-1)//3+1,2)]
    edges={};queue=deque(seeds);queued=set(seeds);cut=[]
    while queue:
        d=queue.popleft();v=3*d+B
        if not v:edges[d]=[];continue
        b=(abs(v)&-abs(v)).bit_length()-1;y=v//2**b
        out=[(y,0,b)]
        if b>=t+1:out.append((-y,1,b))
        edges[d]=out
        for yy,sign,_ in out:
            if yy in queued:continue
            if abs(yy).bit_length()>bits or len(queued)>=cap:
                cut.append(yy);continue
            queued.add(yy);queue.append(yy)
    return seeds,edges,cut


def components(edges):
    visited=set();order=[]
    for x in edges:
        if x in visited:continue
        visited.add(x);stack=[(x,iter(edges[x]))]
        while stack:
            x,it=stack[-1]
            try:y,_,_=next(it)
            except StopIteration:
                order.append(x);stack.pop();continue
            if y not in edges or y in visited:continue
            visited.add(y);stack.append((y,iter(edges[y])))
    rev={x:[] for x in edges}
    for x,outs in edges.items():
        for y,_,_ in outs:
            if y in rev:rev[y].append(x)
    assigned=set();out=[]
    for x in reversed(order):
        if x in assigned:continue
        assigned.add(x);comp={x};stack=[x]
        while stack:
            y=stack.pop()
            for z in rev[y]:
                if z not in assigned:assigned.add(z);comp.add(z);stack.append(z)
        out.append(comp)
    return out


def odd_cycle(comp,edges,start):
    source=(start,0);target=(start,1);parents={source:None};queue=deque([source])
    while queue:
        x,p=queue.popleft()
        for y,sgn,b in edges[x]:
            z=(y,p^sgn)
            if y not in comp or z in parents:continue
            parents[z]=((x,p),sgn,b)
            if z==target:
                rows=[]
                while z!=source:
                    prev,s,bb=parents[z];rows.append((prev[0],z[0],s,bb));z=prev
                return list(reversed(rows))
            queue.append(z)
    return None


def run(t):
    t0=time.monotonic();seeds,edges,cut=graph(t);seedset=set(seeds);witness=None
    comps=components(edges)
    for comp in comps:
        critical=comp&seedset
        if not critical:continue
        witness=odd_cycle(comp,edges,max(critical))
        if witness:break
    if witness:
        if sum(s for x,y,s,b in witness)%2!=1:raise RuntimeError('sign parity')
        for x,y,s,b in witness:
            if 3*x+2**t-1!=(-1)**s*2**b*y or (s and b<t+1):
                raise RuntimeError('literal difference edge')
    return dict(t=t,B=2**t-1,seeds=len(seeds),vertices=len(edges),cuts=len(cut),
                closed=not cut,components=len(comps),witness=witness,
                seconds=round(time.monotonic()-t0,3))


if __name__=='__main__':
    for t in map(int,sys.argv[1:]):
        print(json.dumps(run(t)),flush=True)
