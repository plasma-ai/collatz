"""Exact small alphabet obstruction for three-row relations in L11447."""
from itertools import product,permutations
from math import gcd
from functools import cache
from collections import Counter

letters=sorted({(b-a,c-a) for a,b,c in product(range(2),repeat=3)})
@cache
def cycles(d):
    return [w for w in permutations(letters,d) if w[0]==min(w)]

def det(A):
    if len(A)==1:return A[0][0]
    # Fraction-free elimination
    A=[row[:] for row in A]
    prev=sign=1
    for i in range(len(A)-1):
        if not A[i][i]:
            j=next((j for j in range(i+1,len(A)) if A[j][i]),None)
            if j is None:return 0
            A[i],A[j]=A[j],A[i]
            sign=-sign
        for row in A[i+1:]:
            for j in range(i+1,len(A)):
                row[j],r=divmod(A[i][i]*row[j]-row[i]*A[i][j],prev)
                if r:raise ArithmeticError
        prev=A[i][i]
    return sign*A[-1][-1]

def ratio(e):
    return 8**max(e,0)*9**max(-e,0)
def mul(M,N):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*N)] for row in M]
@cache
def norm(d,u,v,h,a,b):
    # Z^d=q^-h. X=Z^u, Y=Z^v.
    # If h=0, reduce modulo the primitive cyclotomic polynomial.
    f=([-ratio(-h)]+[0]*(d-1)+[ratio(h)] if h else
       {5:[1]*5,6:[1,-1,1],7:[1]*7}[d])
    m=len(f)-1
    # T acts by f_m Z
    T=[[(-f[i] if j==m-1 else f[m] if i==j+1 else 0) for j in range(m)] for i in range(m)]
    mats=[[[int(i==j) for j in range(m)] for i in range(m)]]
    for j in range(2*v+u):mats.append(mul(T,mats[-1]))
    # det of (1,1,1), (1,A,B), (1,AA',BB')
    x,y=a
    z,t=b
    terms=[(1,u+2*v,x+y+t),(-1,2*u+v,x+y+z),(1,2*u,x+z),(-1,2*v,y+t),(1,v,y),(-1,u,x)]
    M=[[sum(s*f[m]**(2*v+u-k)*8**(e+3)*9**(3-e)*mats[k][i][j] for s,k,e in terms)
        for j in range(m)] for i in range(m)]
    return abs(det(M))

def cases():
    for d in [5,6,7]:
        for w in cycles(d):
            a,b=map(sum,zip(*w))
            for u in range(1,(d+1)//2):
                for v in range(u+1,(d+1)//2):
                    if (v*a-u*b)%d:continue
                    assert v*a==u*b and (a==b==0 or (d==5 and b==2*a and abs(a)==1))
                    yield d,u,v,a,w

def run():
    count=Counter()
    residual=Counter()
    supports=Counter()
    for d,u,v,h,w in cases():
        count[d,u,v,h]+=1
        g=0
        for a,b in zip(w,w[1:]+w[:1]):g=gcd(g,norm(d,u,v,h,a,b))
        if not g:raise ArithmeticError('vanishing norms')
        while (z:=gcd(g,6))>1:g//=z
        supports[g]+=1
        for p in [7,11,19,31]:
            if g%p:continue
            while g%p==0:g//=p
            q=8*pow(9,-1,p)%p
            R=next(k for k in range(1,p) if pow(q,k,p)==1)
            if R>10 and (u*R-h)%d==0 and (v*R-2*h)%d==0:residual[p]+=1
        if g!=1:raise ArithmeticError(g)
    print('counts',count)
    print('gcd away from 2,3',sorted(supports.items()))
    print('remaining',sum(residual.values()))
    if residual or sum(count.values())!=2400:raise ArithmeticError('cases')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    run()
