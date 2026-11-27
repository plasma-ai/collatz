"""Test both adjacent native lattice points in return-word refinement."""
from collections import deque, Counter
from fractions import Fraction as F
from math import gcd
import json
from word_order import numerators
from arc_refinement import decode


def neighbors(z,q):
    h=(z*q).__floor__()
    if h%2 == 0:
        h-=1
    return tuple(F(j,q) for j in (h,h+2) if j>0)


def search(w,m,b):
    D,ns=numerators(w,m)
    q=F(b*ns[0],D).denominator
    out=[]
    for d in range(2,len(w)):
        starts=set()
        for i in range(len(w)):
            u=tuple(w[(i+j)%len(w)] for j in range(d))
            du,nu=numerators(u,m)
            z=F(b*nu[0],du)
            if z>0:
                starts.update(neighbors(z,gcd(q,abs(du))))
        paths={x:[x] for x in starts};todo=deque(sorted(starts));visited=set();counts=Counter()
        success=None
        while todo and len(visited)<1000:
            x=todo.popleft()
            if x in visited:
                continue
            visited.add(x)
            if x>10**8:
                counts['height_cap']+=1;continue
            y,v,xs=decode(x,d,m,b)
            if y is None:
                counts['invalid']+=1;continue
            if y==x:
                period=next((i for i in range(1,d) if xs[i]==x),d)
                if period>1:
                    success=dict(seed=str(x),word=v[:period],values=[str(z) for z in xs[:period]],
                                 path=[str(z) for z in paths[x]])
                    break
                counts['fixed_point']+=1;continue
            dv,nv=numerators(v,m);z=F(b*nv[0],dv)
            if z<=0:
                counts['wrong_sign_root']+=1;continue
            qn=gcd(x.denominator,abs(dv))
            for new in neighbors(z,qn):
                if new not in paths:
                    paths[new]=paths[x]+[new]
                    todo.append(new)
        out.append(dict(length=d,starts=len(starts),visited=len(visited),pending=len(todo),
                        complete=not todo and success is None,counts=dict(counts),success=success))
    return out
