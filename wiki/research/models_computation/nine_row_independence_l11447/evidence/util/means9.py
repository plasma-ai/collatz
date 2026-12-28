"""Directed upper envelope for the nine-point search, Python 3.10+."""
import math,sys
from fractions import Fraction as F
Q=80000
S=1000000
J=1
def grid(end):
    # G's Machin bounds. K > log(9/8)/2, eps > (9/8)*log(9/8)^2/48
    K=F(58892,1000000)
    assert sum((2*K)**j/math.factorial(j) for j in range(7))>F(9,8)
    assert F(326,1000000)>F(9,8)*(2*K)**2/48
    R=[[28*S]*(Q//2+1) for j in range(J)]
    for i in range(1,Q//2):
        a=58892*Q
        b=2000000*i
        num=fac=1
        for j in range(12,1,-1):
            fac*=j*b
            num=num*a+fac
        num*=a
        den=fac*b
        yy=(a*100000)**2
        zz=(314159*b)**2
        t,u=(31416*(i+1))**2,(10000*Q)**2
        sd=5040*u**3
        sn=sd-840*t*u**2+42*t*t*u-t**3
        U=yy*(num+2*den)
        V=(yy+zz)*num
        L=J*J*(yy+zz)
        base=U*1000000
        bot=V*L*1000000*sn**2
        for j in range(J):
            top=(base*(L-end*zz)+326*V*L)*sd**2
            v=(top*10**10+bot-1)//bot
            # 280/3 * (h+.8 - 2*sqrt(.4*h+.16)), rounded upward
            root=math.isqrt(4000000000*v+16*10**18)
            R[j][i]=min(28*S,(280*(v+8000000000-2*root)+29999)//30000)
    for j,L in enumerate(R):
        L[-1]=L[-2]
        for i in range(Q//2-1,-1,-1):L[i]=max(L[i],L[i+1])
        if j:assert all(x<=y for x,y in zip(L,R[j-1]))
    print('integral scaled up',math.ceil(2*sum(R[0][:-1])/Q))
    assert 2*sum(R[0][:-1])<Q*720000
    return R[0]

from math import prod, gcd
from pathlib import Path
import json
def orders():
    # cutoff 610 for ordinary discrepancy
    ps=[2,3,5,7,11,13,17]
    assert prod(p-1 for p in ps)>=128*610
    limit=610*64*prod(ps[:-1])//prod(p-1 for p in ps[:-1])
    phi=list(range(limit+1))
    d=[1]*(limit+1)
    for p in range(2,limit+1):
        if phi[p]==p:
            for n in range(p,limit+1,p):
                phi[n]-=phi[n]//p
                d[n]*=2
    return [n for n in range(2,limit+1) if phi[n]<610*d[n]]
def make():
    A=grid(0);B=grid(1)
    for i,v in enumerate(A):
        if v==28000000:B[i]=v
        assert B[i]<=v
    assert sum(A[:-1])<=40000*702000 and sum(B[:-1])<=40000*307000
    assert 610*(68500000-84*702000-16*307000)>2800000000
    return A,B
if __name__=='__main__':
    assert __debug__
    A,B=make()
    O=orders()
    print('exception count and largest order',len(O),max(O),flush=True)
    V={}
    for n in O:
        a=b=count=0
        for i in range(1,n//2+1):
            if gcd(i,n)==1:
                t=80000*i//n
                a+=A[t];b+=B[t];count+=1
        V[n]=[(a+count-1)//count,(b+count-1)//count]
    Path('means9.json').write_text(json.dumps(V,separators=(',',':')))
    print('peak',max((v[0],n) for n,v in V.items()))
    bad=[n for n,v in V.items() if v[0]*36>=28000000]
    print(len(bad),'ordinary orders at threshold',bad)
    print('minimal divisors',[n for n in bad if not any(n>j and n%j==0 for j in bad)])
