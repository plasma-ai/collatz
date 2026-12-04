"""Exact raw-representation decoder and SCC path-ambiguity classifier."""
import numpy as np
from functools import lru_cache

def tensor(A,B):return np.kron(A,B)

@lru_cache(None)
def representation(nm):
    if nm[0] in ['LM','MM']:
        aa,ab,ac=representation(('L' if nm[0]=='LM' else 'M',nm[1]));ba,bb,bc=representation(('M',nm[2]))
        return (np.kron(aa,ba),[tensor(x,y) for x,y in zip(ab,bb)],np.kron(ac,bc))
    k=nm[1]
    if nm[0]=='F1':
        if k==0:return (np.array([1,0],dtype=object),[np.array([[1,1],[0,1]],dtype=object)]*2,np.array([0,1],dtype=object))
        if k>=8193:return (np.array([1],dtype=object),[np.array([[1]],dtype=object)]*2,np.array([1],dtype=object))
        pair,out=divmod(k-1,2);c0,c1=divmod(pair,64);radix=2;order='L'
    else:
        out,pair=divmod(k,729*729);c0,c1=divmod(pair,729);radix=3;order=nm[0]
    ff=[]
    for code in [c0,c1]:
        a,b,c,d,e,f=[code//radix**i%radix for i in range(6)]
        ff.append(np.array([[a,b,e],[c,d,f],[0,0,1]],dtype=object))
    seed=np.array([1,0,1],dtype=object);output=np.array([int(i==out) for i in range(3)],dtype=object)
    return (seed,[F.T for F in ff],output) if order=='L' else (output,ff,seed)

def closure(start,adj):
    seen=set(start);todo=list(start)
    for i in todo:
        for j in adj[i]:
            if j not in seen:seen.add(j);todo.append(j)
    return seen

def polynomial(rep):
    aa,bb,cc=rep;d=len(aa)
    edges=[[j for j in range(d) if any(b[i,j] for b in bb)] for i in range(d)]
    rev=[[j for j in range(d) if i in edges[j]] for i in range(d)]
    live=closure([i for i in range(d) if aa[i]],edges)&closure([i for i in range(d) if cc[i]],rev)
    reaches={i:closure([i],edges) for i in live};todo=set(live)
    while todo:
        p=min(todo);comp={j for j in live if j in reaches[p] and p in reaches[j]};todo-=comp
        if any(b[i,j]>1 for b in bb for i in comp for j in comp):return False
        start=[(i,i,False) for i in comp];seen=set(start)
        for i,j,changed in start:
            for b in bb:
                for ii in comp:
                    if not b[i,ii]:continue
                    for jj in comp:
                        if not b[j,jj]:continue
                        nxt=(ii,jj,changed or ii!=jj)
                        if nxt[2] and ii==jj:return False
                        if nxt not in seen:seen.add(nxt);start.append(nxt)
    return True
