"""Exact periodic quotient obstruction and odd-normal completion.

Exact projection and finite positive completion helpers. The asymptotic
barrier is proved in L11325. Every native realizer is finite and changes
with the word/window.
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,lcm,log2
import json,random
from flint import fmpz_mat,fmpq_mat

from common import OUT,check
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def rank2(rows):
    basis={}
    for row in rows:
        n=sum((int(x)%2)<<i for i,x in enumerate(row))
        while n:
            i=n.bit_length()-1
            if i in basis:n^=basis[i]
            else:basis[i]=n;break
    return len(basis)
def bezout(a,b):
    r0,r1=abs(a),abs(b);s0,s1=1,0;t0,t1=0,1
    while r1:
        q=r0//r1;r0,r1=r1,r0-q*r1;s0,s1=s1,s0-q*s1;t0,t1=t1,t0-q*t1
    return r0,s0*(1 if a>=0 else -1),t0*(1 if b>=0 else -1)
def vector_bezout(m):
    g=0;out=[]
    for v in m:
        ng,a,b=bezout(g,v);out=[a*x for x in out]+[b];g=ng
    check(g==1 and dot(m,out)==1,'primitive Bezout dual')
    return out
def primitive(base):
    d=len(base);C=[[base[(i+j)%d] for j in range(d)] for i in range(d)]
    inv=fmpq_mat(C).inv()
    vec=[F(str(inv[i,d-1])) for i in range(d)]
    D=lcm(*(v.denominator for v in vec));v=[int(D*x) for x in vec];g=gcd(*v)
    v=[x//g for x in v]
    check(all(dot(v,[C[i][j] for i in range(d)])==0 for j in range(d-1)),'cyclic cofactor relation')
    return v,C
def analyze(base,m,N):
    d=len(base);k=d-1
    counts=[sum(j%d==i for j in range(N)) for i in range(d)]
    check(min(counts)>0,'all residue groups represented')
    h2=sum(F(x*x,t) for x,t in zip(m,counts))
    a=vector_bezout(m)
    z=[a[j%d] for j in range(N)]
    project=[F(m[j%d],counts[j%d])/h2 for j in range(N)]
    check(sum(x*x for x in project)==1/h2,'exact projection norm')
    check(all(dot(project,[base[(j+i)%d] for j in range(N)])==0 for i in range(k)),'projection lies in kernel')
    # On the group-zero part, z-project is automatically orthogonal.
    # Pair it with the aggregate m lift to test the last kernel direction.
    lift=m+[0]*(N-d)
    check(dot([F(x)-v for x,v in zip(z,project)],lift)==0,'orthogonal projection onto all of kernel')
    return dict(k=k,N=N,base=''.join(map(str,base)),primitive_cofactor=m,
                group_sizes=counts,bezout=a,integer_z=z,projection=project,
                distance_squared=1/h2,last_minimum_squared_lower=h2,
                log2_required_polynomial_factor=.5*(log2(h2.numerator)-log2(h2.denominator))-k)
def native_completion(base,N,p=9,q=8):
    d=len(base);k=d-1;length=2*N-1
    C=[[base[(i+j)%d] for j in range(d)] for i in range(d)]
    check(rank2(C)==d,'odd initial cyclic determinant')
    word=[base[i%d] for i in range(length)]
    defect=N+d-1;word[defect]^=1
    check(defect>=N+k-1,'normal completion does not change contact window')
    M=[[word[i+j] for j in range(N)] for i in range(N)]
    check(rank2(M)==N,'completed Hankel determinant is odd')
    modulus=q**length;c=p-q
    source=-c*sum(e*q**i*pow(p,-i-1,modulus) for i,e in enumerate(word))%modulus
    if source<3:source+=modulus
    ys=[source]
    for e in word:
        a=p*ys[-1]+c*e
        check(a%q==0,'all ordinary native endpoints')
        ys.append(a//q)
    # The period-d difference is already useful, although a full spanning
    # set has the enormous cofactor direction from analyze().
    row=[-1]+[0]*(d-1)+[1]+[0]*(N-d-1)
    check(all(dot(row,word[j:j+N])==0 for j in range(k)),'norm-two useful exact contacts')
    value=ys[d]-ys[0]
    check(value>0 and value%q**k==0,'same-source nonzero integer value')
    R=N-1
    alpha=sum(row[j]*p**j*q**(R-j) for j in range(N))
    carry=sum(row[j]*(q**j*ys[j]-p**j*source)*q**(R-j) for j in range(N))
    original=2*source-5;pair=[alpha,5*alpha+2*carry];g=gcd(*pair)
    check(dot(pair,[original,1])==2*q**R*value,'complete original pullback')
    bill=2*q**R*(ys[0]+ys[d])
    return dict(N=N,k=k,defect_index=defect,word=''.join(map(str,word)),
                source=source,original=original,endpoint=ys[-1],positive_row=row,
                full_pair=pair,full_gcd=g,primitive_pair=[x//g for x in pair],
                primitive_value=dot(pair,[original,1])//g,primitive_bill=F(bill,g),
                actual_K=(abs(dot(pair,[original,1])//g)&-abs(dot(pair,[original,1])//g)).bit_length()-1,
                native_ambient_K=3*(R+k)+1)
