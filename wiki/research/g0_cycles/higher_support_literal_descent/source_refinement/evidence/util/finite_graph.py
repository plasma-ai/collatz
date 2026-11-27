"""Exact bounded return-root graph: test trapping and closed components.

Every node is an ordinary positive odd integer. A graph edge is a root
projection, not an actual Collatz iterate. A return is checked by actual
iteration. The maximum positive root is derived independently of the graph.
"""
from fractions import Fraction as F
from collections import Counter
import json
from word_order import numerators
from arc_refinement import decode
from neighbor_refinement import neighbors


def maximum_root(d,m=3,b=1):
    a=(m**d).bit_length()
    if b<0:
        a-=1
    if a<d:
        return None
    D,N=numerators((a-d+1,)+(1,)*(d-1),m)
    return F(b*N[0],D)


def components(graph):
    """Iterative Kosaraju; no dependency or recursion limit."""
    reverse={v:[] for v in graph}
    for v,targets in graph.items():
        for u in targets:
            reverse[u].append(v)
    seen=set();finish=[]
    for v in graph:
        if v in seen:
            continue
        seen.add(v);stack=[(v,iter(graph[v]))]
        while stack:
            u,it=stack[-1]
            try:
                t=next(it)
            except StopIteration:
                finish.append(u);stack.pop();continue
            if t not in seen:
                seen.add(t);stack.append((t,iter(graph[t])))
    assigned=set();out=[]
    for v in reversed(finish):
        if v in assigned:
            continue
        assigned.add(v);todo=[v];part=[]
        while todo:
            u=todo.pop();part.append(u)
            for t in reverse[u]:
                if t not in assigned:
                    assigned.add(t);todo.append(t)
        out.append(sorted(part))
    return out


def analyze(d,m=3,b=1,with_graph=False,early_return=False):
    h=maximum_root(d,m,b)
    bound=int(h+2)
    vertices=list(range(1,bound+1,2))
    vertex_set=set(vertices)
    graph={};types={};roots={};words={}
    for n in vertices:
        y,w,xs=decode(F(n),d,m,b)
        words[n]=w
        if y is None:
            graph[n]=[];types[n]='invalid';continue
        if y==n or (early_return and len(set(xs+[y]))<len(xs)+1):
            graph[n]=[];types[n]='return';continue
        D,N=numerators(w,m)
        z=F(b*N[0],D)
        if z<=0:
            graph[n]=[];types[n]='wrong_sign';continue
        if z>h:
            raise AssertionError('root bound')
        ns=list(map(int,neighbors(z,1)))
        if any(t not in vertex_set for t in ns):
            raise AssertionError('projection bound')
        graph[n]=ns;types[n]='refine';roots[n]=str(z)
    parts=components(graph)
    cyclic=[p for p in parts if len(p)>1 or p[0] in graph[p[0]]]
    closed=[p for p in cyclic if all(t in p for n in p for t in graph[n])]
    sample=[]
    for p in cyclic[:4]:
        sample.append(dict(vertices=p,closed=p in closed,
                           rows=[dict(n=n,targets=graph[n],word=words[n],root=roots[n]) for n in p[:20]]))
    result=dict(length=d,m=m,b=b,early_return=early_return,max_root=str(h),bound=bound,states=len(graph),
                types=dict(Counter(types.values())),cyclic_components=len(cyclic),
                closed_nonreturn_components=len(closed),samples=sample)
    if with_graph:
        result['graph']=graph
    return result
