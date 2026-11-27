# Variable-order affine Hankel pricing on P12: exact margin decomposition.
# m = v2(T) - log2 H_inf - log2 H_3 + kappa, kappa = log2 of common content coprime to 6.
from fractions import Fraction as F
from math import comb
def v(n,p):
    if n == 0:
        raise ArithmeticError('finite valuation requires a nonzero integer')
    n=abs(n); e=0
    while n%p==0: n//=p; e+=1
    return e
def stage(i): return F(3**(5*i+8),2**(6*i+13)), (F(2)-F(3,2)*F(3,4)**i)/2**(4*i+12)
def zs(J):  # z_i = p_i C + q_i, i=1..J
    out={1:(F(1,2**12),F(0))}
    for i in range(1,J):
        a,b=stage(i); p,qq=out[i]; out[i+1]=(a*p,a*qq+b)
    return out
def det(M):
    M=[r[:] for r in M]; n=len(M); d=F(1)
    for c in range(n):
        piv=next((r for r in range(c,n) if M[r][c]!=0),None)
        if piv is None: return F(0)
        if piv!=c: M[c],M[piv]=M[piv],M[c]; d=-d
        d*=M[c][c]; inv=1/M[c][c]
        for r in range(c+1,n):
            f=M[r][c]*inv
            if f:
                for k in range(c,n): M[r][k]-=f*M[c][k]
    return d
q=F(243,64)
def form(j,h,Z):
    g=[q**comb(l,2) for l in range(2*h-1)]
    M0=[[Z[j+r+s][1]/g[r+s] for s in range(h)] for r in range(h)]
    M1=[[(Z[j+r+s][0]+Z[j+r+s][1])/g[r+s] for s in range(h)] for r in range(h)]
    B=det(M0); A=det(M1)-B
    return A,B
