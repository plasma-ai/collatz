"""Regression tests for the finite linear algebra in D. Standard library."""
from itertools import combinations,product
from math import prod
from random import Random
from flags import bounds
def rank(M,p):
    A=[list(x) for x in M]
    t=0
    for j in range(len(A[0])):
        u=next((i for i in range(t,len(A)) if A[i][j]%p),None)
        if u is None:continue
        A[t],A[u]=A[u],A[t]
        for i in range(t+1,len(A)):
            c=A[i][j]
            A[i]=[(a*A[t][j]-c*b)%p for a,b in zip(A[i],A[t])]
        t+=1
    return t
def compact():
    # Anchor coordinates are the standard basis. The remaining rows
    # are their nontrivial linear combinations in two disjoint groups.
    p=101
    k=6
    anchors=[[int(i==j) for j in range(k)] for i in range(k)]
    extra=[[1,t,t*t,0,0,0] for t in range(1,6)]
    extra+=[[0,0,0,1,t,t*t] for t in range(1,6)]
    A=anchors+extra
    assert all(rank(M,p)==3 for M in combinations(A,3))
    core=anchors+[extra[0],extra[5]]
    assert len(core)<=2*k-2
    # Nonzero coefficients on every row, annihilating all columns.
    c=[-sum(row[j] for row in extra)%p for j in range(k)]+[1]*len(extra)
    assert all(c)
    rng=Random(417)
    for trial in range(200):
        while True:
            b=[rng.randrange(1,p) for j in range(k)]
            v=[sum(x*y for x,y in zip(b,row))%p for row in A]
            if all(v):break
        a=[rng.randrange(1,p),rng.randrange(1,p)]
        u=[sum(x*y*a[j//3] for j,(x,y) in enumerate(zip(b,row)))%p for row in A]
        D=[z*pow(y,-1,p)%p for y,z in zip(v,u)]
        assert all(z==a[0 if any(row[:3]) else 1] for z,row in zip(D,A))
        for val in set(D):
            for j in range(k):
                assert sum(x*row[j] for row,x,z in zip(A,c,D) if z==val)%p==0
    # Exhaust all binary choices of anchor multipliers and test the
    # equivalence of diagonal preservation on the core and on all rows.
    for lam in product((1,2),repeat=k):
        def stable(rows):
            return all(len({x for x,y in zip(lam,row) if y})==1 for row in rows)
        assert stable(core)==stable(A)
    print('synthetic span: 200 paired states, 64 diagonal tests, 16 rows compressed to 8')
def plane():
    # Real local example from note C. We over-allow independent choices
    # of all next bits at rows 0,1,4,28. Exactly one projective successor.
    p=83
    q=8*pow(9,-1,p)%p
    rows=[0,1,4,28]
    v=[1]*4
    w=[pow(q,j+b,p) for j,b in zip(rows,[1,1,1,0])]
    assert len(set(w))==4
    valid=set()
    for bits in product((0,1),repeat=4):
        u=[x*pow(q,j+b,p)%p for j,b,x in zip(rows,bits,w)]
        if rank([v,w,u],p)==2:valid.add(tuple(x*pow(u[0],-1,p)%p for x in u))
    assert len(valid)==1
    print('plane: 16 raw transitions, 1 projective successor')
def codes():
    for r in range(2,6):
        for G in range(1,6):
            # Different lags have different tags.
            assert sum(len({tuple(x-min(z) for x in z) for z in product(range(g),repeat=r)})
                       for g in range(1,G+1))==G**r
    for s in range(4,9):
        T=[0,0,9,1584]
        for k,N,D,t in bounds(s):
            if k>=4:
                a=(1<<min(2*k-2,s))-1
                assert N==a**(k-1)*7*prod((T[r]-r)**r for r in range(3,k-1))
                assert t==T[k-1]*(N+1)
                T.append(t)
            assert D<t
    print('lag codes: 20 exact counts and stages through support 8 passed')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('run without -O')
    codes()
    compact()
    plane()
