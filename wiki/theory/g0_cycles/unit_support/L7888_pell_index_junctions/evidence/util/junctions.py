"""Exact necessary conditions for all-odd first-layer quotient dependence.

The vector census is a test of algebraic implications, not a census of
ordinary cycles or a claim that these vectors are realized by Pell factors.
"""
from itertools import product, combinations
from fractions import Fraction
from math import comb, isqrt


def require(ok, witness):
    if not ok:
        raise AssertionError(witness)


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def relation(N,U,V):
    rows=list(zip(V,(-x for x in U),(-x for x in N)))
    for a,b in combinations(rows,2):
        z=cross(a,b)
        if any(z):
            if all(sum(x*y for x,y in zip(row,z))==0 for row in rows):
                if z[0]<0:
                    z=tuple(-x for x in z)
                return z
            return None
    raise AssertionError(('unexpected rank below two',N,U,V))


def valuation(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e


def factor(n):
    out={}
    p=2
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,0)+1
            n//=p
        p+=1
    if n>1:
        out[n]=1
    return out


def full_index(t):
    f=factor(t*(t+1))
    d=1
    y=2
    for p,e in f.items():
        d*=p**(e%2)
        y*=p**(e//2)
    # The supplied small integer pair itself bounds this exact search.
    for v in range(1,y+1):
        u=isqrt(1+d*v*v)
        if u*u==1+d*v*v:
            break
    else:
        raise AssertionError(('missing unit',t,d,y))
    x,z,j=1,0,0
    while x<2*t+1:
        x,z=x*u+d*z*v,x*v+z*u
        j+=1
    require(x==2*t+1,(t,d,j,x))
    return j


def literal_tests():
    controls={
        'T1':(3,1,[1],[2]),
        'M5':(3,-1,[5,7],[1,2]),
        'M17':(3,-1,[17,25,37,55,41,61,91],[1,1,1,2,1,1,4]),
        'F13':(5,1,[13,33,83],[1,1,5]),
        'F17':(5,1,[17,43,27],[1,3,3]),
        'O47':(3,47,[65,121,205,331],[1,1,1,4]),
        'R47':(3,1,[Fraction(x,47) for x in [65,121,205,331]],[1,1,1,4]),
    }
    out={}
    for name,(m,c,ns,aa) in controls.items():
        require(all(m*n+c==2**a*ns[(i+1)%len(ns)]
                    for i,(n,a) in enumerate(zip(ns,aa))),name)
        if c in [-1,1] and all(isinstance(n,int) for n in ns):
            js=[full_index(m*n if c==1 else m*n-1) for n in ns]
            require(any(j==1 or j%2==0 for j in js),(name,js))
            out[name]=dict(states=ns,indices=js)
        else:
            out[name]=dict(states=[str(n) for n in ns],
                           exclusion='nonunit offset' if c==47 else 'nonintegral source')
    lifts=[]
    for j in [5,7,11,13,35,55,77]:
        r=(j-1)//2
        W=sum(comb(j,2*h+1)*22**(r-h)*21**h for h in range(r+1))
        V=sum(comb(j,2*h)*22**(r-h)*21**h for h in range(r+1))
        require(3*(7*W*W)+1==2*(11*V*V),(j,W,V))
        require(valuation(W,7)==valuation(j,7),(j,W))
        require(valuation(V,11)==valuation(j,11),(j,V))
        lifts.append(dict(j=j,v7_W=valuation(W,7),v11_V=valuation(V,11)))
    return dict(controls=out,lifts=lifts)


def run():
    counts=dict(tested=0,dependent=0,same_sign_equal=0,
                same_sign_unequal=0,opposite_sign=0)
    witnesses={}
    for N in product(range(1,6),repeat=3):
        if not any(e%2 for e in N):
            continue
        vectors=[U for U in product(*(range(e%2,e+1,2) for e in N))
                 if min(U)==0 and any(U)]
        for U in vectors:
            for V in vectors:
                counts['tested']+=1
                rel=relation(N,U,V)
                if rel is None:
                    continue
                L,R,K=rel
                require(L and R,(N,U,V,rel))
                counts['dependent']+=1
                # Exact lifting at retained primes. At a lost prime, no value
                # is asserted: assigning zero there is just a minimal pattern.
                ei=[(n-u)//2 if u else 0 for n,u in zip(N,U)]
                ep=[(n-v)//2 if v else 0 for n,v in zip(N,V)]
                odd=[i for i,n in enumerate(N) if n%2]
                if R>0:
                    require(K==0,(N,U,V,rel))
                    require(all(bool(u)==bool(v) for u,v in zip(U,V)),(N,U,V,rel))
                    require(all(L*v==R*u for u,v in zip(U,V)),(N,U,V,rel))
                    if L==R:
                        counts['same_sign_equal']+=1
                        require(U==V,(N,U,V,rel))
                    else:
                        counts['same_sign_unequal']+=1
                        require(all(ei[p]+ep[p]>0 for p in odd),(N,U,V,rel,ei,ep))
                        if L>R:
                            require(all(ep[p]>ei[p] for p in range(3) if U[p]),(N,U,V,rel,ei,ep))
                        else:
                            require(all(ei[p]>ep[p] for p in range(3) if U[p]),(N,U,V,rel,ei,ep))
                        witnesses.setdefault('same_sign_unequal',dict(N=N,U=U,V=V,relation=rel,index_previous=ep,index_current=ei))
                else:
                    counts['opposite_sign']+=1
                    require(K>0,(N,U,V,rel))
                    require(all(ep[p]>0 and ei[p]>0 for p in odd),(N,U,V,rel,ei,ep))
                    witnesses.setdefault('opposite_sign',dict(N=N,U=U,V=V,relation=rel,index_previous=ep,index_current=ei))
                # A full retained coordinate is the generalized anchor.
                if any(u==v==n for n,u,v in zip(N,U,V)):
                    require(L==R and K==0 and U==V,(N,U,V,rel))
    require(counts['same_sign_unequal']>0 and counts['opposite_sign']>0,counts)
    # The hard witness retained in the proof fits the intersection condition.
    N=(3,4,4);U=(1,4,0);V=(1,0,2)
    r=relation(N,U,V)
    require(r[0]*r[1]<0,(N,U,V,r))
    out=dict(counts=counts,witnesses=witnesses,
             retained_exception=dict(N=N,U=U,V=V,relation=r),
             literal=literal_tests())
    return out
