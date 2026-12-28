"""Independent verification using nonadjacent columns and polynomial elimination."""
from fractions import Fraction as F
from math import gcd,prod
from itertools import permutations,combinations,product
from collections import Counter
from functools import cache

q=F(8,9)
alphabet=[(0,0),(1,1),(-1,-1),(1,0),(0,1),(-1,0),(0,-1)]

def trim(a):
    while a and not a[-1]:a.pop()
    return a

def sub(a,b):
    c=a+[F(0)]*max(len(b)-len(a),0)
    for j,x in enumerate(b):c[j]-=x
    return trim(c)

def mult(a,b):
    c=[F(0)]*(len(a)+len(b))
    for j,x in enumerate(a):
        if x:
            for k,y in enumerate(b):
                if y:c[j+k]+=x*y
    return trim(c)

def normint(a):
    # Clear denominators by units away from 2 and 3.
    den=prod(t.denominator for t in a)
    return [int(x*den) for x in a]

@cache
def elim(f,g):
    # Pseudo-remainder, without dividing out contents. A common
    # root mod p remains a root of each polynomial in the chain.
    a,b=list(f),trim(list(g))
    while b:
        if len(a)<len(b):a,b=b,a
        if len(b)==1:return abs(b[0])
        while a and len(a)>=len(b):
            a=trim(sub([i*b[-1] for i in a],[0]*(len(a)-len(b))+[i*a[-1] for i in b]))
        a,b=b,a
    return abs(a[0]) if len(a)==1 else 0

@cache
def constraint(d,i,j,h,s,t,k,a,b):
    if h==0:
        f={5:(1,)*5,6:(1,-1,1),7:(1,)*7}[d]
    else:f=tuple(normint([-q**(-h)]+[F(0)]*(d-1)+[F(1)]))
    def minusone(power,e):
        return [F(-1)]+[F(0)]*(power-1)+[q**e]
    D=sub(mult(minusone(i,s),minusone(k*j,b)),mult(minusone(j,t),minusone(k*i,a)))
    # Evaluate at the unknown root via the defining relation first.
    while len(D)>=len(f):
        D=trim(sub(D,[0]*(len(D)-len(f))+[D[-1]*x/f[-1] for x in f]))
    return elim(f,tuple(normint(D)))

def verify():
    cases=0
    residual=Counter()
    for d in (5,6,7):
        for w in permutations(alphabet,d):
            if w[0]!=max(w):continue
            A=sum(x for x,y in w)
            B=sum(y for x,y in w)
            for i,j in combinations(range(1,(d+1)//2),2):
                ok=[R for R in range(d) if (R*i-A)%d==0 and (R*j-B)%d==0]
                if not ok:continue
                assert (A==B==0 and ok==[0]) or (i==1 and j==2 and B==2*A and abs(A)==1 and d==5)
                cases+=1
                g=0
                # For each rotation use columns 0,1,k with k descending.
                for l in range(d):
                    a=w[l:]+w[:l]
                    for k in range(d-1,1,-1):
                        x=sum(s for s,t in a[:k])
                        y=sum(t for s,t in a[:k])
                        z=constraint(d,i,j,A,*a[0],k,x,y)
                        if z:
                            while (c:=gcd(z,6))>1:z//=c
                        g=gcd(g,z)
                        if g==1:break
                    if g==1:break
                assert g
                if g!=1:
                    residual[g]+=1
                    # Split residual independently. For every surviving prime
                    # test all admissible orders and the return congruences.
                    factor=2
                    while g>1:
                        if factor*factor>g:factor=g
                        if g%factor==0:
                            p=factor
                            while g%p==0:g//=p
                            R=1
                            while pow(8,R,p)!=pow(9,R,p):R+=1
                            assert R<=10 or R%d not in ok
                        factor+=1
    print('cycle cases',cases,'residuals',sorted(residual.items()))
    assert cases==2400
    return residual

def small():
    for n in (2,3,4):
        P=6*prod(9**i-8**i for i in range(1,2*n+1))
        perms=[(p,(-1)**sum(i>j for i,j in combinations(p,2))) for p in permutations(range(n))]
        for w in product(range(2),repeat=3*n-3):
            # Original h-coordinate increments, no central normalization needed.
            e=[0]
            for t,x in enumerate(w):e.append(e[-1]+1-2*n+t+x)
            a=[8**(v-min(e))*9**(max(e)-v) for v in e]
            g=0
            for cols in combinations(range(2*n-1),n):
                D=sum(s*prod(a[i+cols[j]] for i,j in enumerate(p)) for p,s in perms)
                g=gcd(g,D)
                if g:
                    while (z:=gcd(g,P))>1:g//=z
                if g==1:break
            assert g==1
        print('small n',n,'words',2**(3*n-3))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    verify()
    small()
