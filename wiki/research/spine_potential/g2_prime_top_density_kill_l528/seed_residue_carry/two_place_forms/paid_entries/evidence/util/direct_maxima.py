"""Compute full ancestor maxima for specified small, completely convergent domains."""
from fractions import Fraction as F
import json

def T(x): return (3*x+1)//2 if x%2 else x//2
def maximum(target):
    # Q>=1 implies y<=target; every such source is explicitly resolved here.
    memo={1:None, target:F(1)}
    best=(F(1),target)
    for y in range(1,target+1):
        x=y; todo=[]
        while x not in memo:
            todo.append(x);x=T(x)
            if len(todo)>10000: raise RuntimeError('unresolved trajectory')
        q=memo[x]
        for v in reversed(todo):
            if q is not None:q*=F(3 if v%2 else 1,2)
            memo[v]=q
        q=memo[y]
        if q is not None and q>best[0]:best=(q,y)
    return dict(Q=str(best[0]),source=best[1],tested=target,cache=len(memo))

out=[]
for m in (18,87,146,215,343,727,1042,1879):
    n=36*m+31;x=n
    for _ in range(7):x=T(x)
    left=maximum(n);right=maximum(x)
    excess=F(right['Q'])/(F(243,128)*F(left['Q']))
    out.append(dict(m=m,n=n,x=x,origin=left,later=right,excess=str(excess)))
print(json.dumps(out,indent=2))
