"""Gaussian correction of an h-column corner, retaining every polynomial gcd.

This tests whether successive low-rank corner corrections preserve a quadratic
height budget.  It never substitutes the corner family for arbitrary words.
"""
import sys
import json
import math
from flint import fmpz_poly, fmpz_mat,ctx
from algebra import phi_table
def det(A):
    B=[r.copy() for r in A];n=len(B);prev=fmpz_poly([1]);sign=1
    for k in range(n-1):
        if not B[k][k]:
            j=next((j for j in range(k+1,n) if B[j][k]),None)
            if j is None:return fmpz_poly([])
            B[k],B[j]=B[j],B[k];sign=-sign
        p=B[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                v=B[i][j]*p-B[i][k]*B[k][j]
                q,r=divmod(v,prev)
                if r:raise RuntimeError('Bareiss nonexact')
                B[i][j]=q
            B[i][k]=fmpz_poly([])
        prev=p
    return sign*B[-1][-1]

from canonical import ceiling

ctx.threads=1
q=fmpz_poly([0,1]);zero=fmpz_poly([])


def gauss(n):
    a=[fmpz_poly([1])]
    for m in range(1,n+1):
        a=[(a[j] if j<len(a) else zero)+(q**(m-j)*a[j-1] if j else zero) for j in range(m+1)]
    return a


def run(n,h):
    N=2*n+1;w=[1]*h+[0]*(3*n-1-h)
    phi=phi_table(w,n)
    A=[[q**phi[i-k] for k in range(N)] for i in range(1,n+1)]
    G=gauss(n);v=[]
    for s in range(n+1):
        r=[zero for k in range(N)]
        for j in range(n+1):r[s+j]=(-1)**j*q**(s*(n-j))*G[j]
        v.append(r)
    g=gauss(n-h);U=[]
    for s in range(n-h+1,n+1):
        r=[zero for k in range(N)]
        for j in range(n-h+1):r[s+j]=(-1)**j*q**(max(0,s-h)*(n-h)+(h-s)*j)*g[j]
        U.append(r)
    C=[[sum((A[i][k]*u[k] for k in range(N)),zero) for u in U] for i in range(h)]
    dc=det(C)
    if not dc:raise RuntimeError('Corner auxiliary determinant')
    adj=[[((-1)**(i+j)*det([[C[a][b] for b in range(h) if b!=i] for a in range(h) if a!=j]) if h>1 else fmpz_poly([1])) for j in range(h)] for i in range(h)]
    family=v[:n-h+1];degrees=[]
    for r in v[n-h+1:]:
        b=[sum((A[i][k]*r[k] for k in range(N)),zero) for i in range(h)]
        c=[sum((adj[i][j]*b[j] for j in range(h)),zero) for i in range(h)]
        rr=[dc*r[k]-sum((c[i]*U[i][k] for i in range(h)),zero) for k in range(N)]
        gg=zero
        for f in rr:gg=gg.gcd(f)
        nr=[]
        for f in rr:
            a,remainder=divmod(f,gg)
            if remainder:raise RuntimeError('Primitive division')
            nr.append(a)
        family.append(nr)
    rows=[]
    for r in family:
        for row in A:
            if sum((a*b for a,b in zip(row,r)),zero):raise RuntimeError('Corner residual')
        D=max(x.degree() for x in r);degrees.append(D)
        weights=[8**j*9**(D-j) for j in range(D+1)]
        rows.append([sum(int(c)*weights[j] for j,c in enumerate(f)) for f in r])
    if fmpz_mat(rows).rank()!=n+1:raise RuntimeError('Independent corner family')
    height=max(abs(x) for r in rows for x in r)
    return dict(n=n,h=h,word=''.join(map(str,w)),degrees=degrees,last_bits=math.log2(height),margin=ceiling(n)-math.log2(height), paid_integer_test=5*height*3**(68*n*n+46*n)<2**(120*n*n+75*n+7))
