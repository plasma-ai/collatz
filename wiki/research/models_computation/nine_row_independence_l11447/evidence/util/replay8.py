"""Separate verifier. Uses the common kernel file, rechecks it with rational arithmetic.
Requires NumPy. Run after the primary programs. No machine floating point in comparisons.
"""
import numpy as np
from math import gcd,lcm,prod,factorial,comb
from fractions import Fraction as F
from functools import cache
from itertools import combinations,combinations_with_replacement
from collections import Counter
from pathlib import Path
assert __debug__
E=np.loadtxt('costs.txt',dtype=np.int64)
Q=40000
C=28000000
assert E.shape==(32,20001) and E.min()>0 and E.max()==C
def kernel():
    assert np.all(E[:,1:]<=E[:,:-1]) and np.all(E[:,0]==C)
    assert np.all(E[1:]<=E[:-1]) and 2*sum(map(int,E[0,:-1]))<752000*Q
    for i in range(1,20000):
        x=F(31416*(i+1),10000*Q)
        z=F(58892*Q,2*10**6*i)
        y2=(z*100000/314159)**2
        sinc=sum((-x*x)**j/factorial(2*j+1) for j in range(4))
        coth=1+2/sum(z**j/factorial(j) for j in range(1,13))
        u=(y2*coth/(1+y2)+F(326,10**6))/sinc**2
        v=y2*coth/(1+y2)**2/sinc**2/1024
        # Check the exact inequality, independently of how the rounding guess was made.
        den=lcm(u.denominator,v.denominator)
        a,b=int(u*den),int(v*den)
        D=den**17
        R=30352000**10
        for j,t in enumerate(E[:,i]):
            if t<C:assert int(t)**10*D>=R*(a-b*j*j)**17
    print('kernel verified on all 32 rows')

def ordinary():
    hits={}
    for n in range(2,80081):
        # Alternative tail via squarefree divisors.
        x=n; phi=n; count=1; p=2
        while p*p<=x:
            if x%p==0:
                phi-=phi//p;count*=2
                while x%p==0:x//=p
            p+=1
        if x>1:phi-=phi//x;count*=2
        if 148000*phi>C*count:continue
        idx=np.arange(n,dtype=np.int64)
        idx=idx[np.gcd(idx,n)==1]
        assert len(idx)==phi
        s=int(E[0,np.minimum(idx,n-idx)*Q//n].sum())
        if s>900000*phi:hits[n]=(s+phi-1)//phi
    assert max(hits.values())*2+900000<3000000
    mx=0
    for i,j,k in combinations_with_replacement(hits,3):
        d=lcm(i,j,k)
        if d!=lcm(i,j) or d!=lcm(i,k) or d!=lcm(j,k):continue
        if d%2==0 and (d//i)*(d//j)*(d//k)%2:continue
        mx=max(mx,hits[i]+hits[j]+hits[k])
    assert mx<3000000
    print('ordinary triangle bound',mx)

def run(m,side):
    b=24 if m in (12,36) else 8
    a=1 if side==1 else 3
    if m==4:
        laws=[(a,(5,11,13,17),2),(a,(9,11,19,23),2),(a,(9,13,17,29),1),(a,(9,7,19,31),1)]
    elif b==24:
        laws=[(5,(),1),(11,(),1)] if side==-1 else [(1,(),9),(7,(),11)] if m==12 else [(1,(),1),(7,(),3)]
    else:laws=[(a,(m//4,),1)]
    mass=sum(row[2] for row in laws)
    cut=759000 if m==12 else 810000
    limit=4000 if m==12 else 500
    assert 752000*limit+C<=cut*limit
    def average(A):
        return (sum(w*((s+n-1)//n) for (s,n),(_,_,w) in zip(A,laws))+mass-1)//mass
    # Reproduce the same finite table support, but enumerate progression costs
    # by inclusion-exclusion of the forbidden congruences.
    def sizes(mask,n):
        ac=[p for p in mask if gcd(p,n)!=1]
        return limit*gcd(n,b)*prod(2*p for p in ac)>=n*prod(p-1 for p in ac)
    assert all(limit*b*prod(2*p for p in ban)<=120000*prod(p-1 for p in ban) for _,ban,_ in laws)
    orders=set(n for n in range(2*m,120001) if any(sizes(ban,n) for _,ban,_ in laws))
    @cache
    def sub(n,d,c,j,t):
        k=np.arange(c,n,d,dtype=np.int64)
        return int(np.minimum(C,t*E[j,np.minimum(k,n-k)*Q//n]).sum()),len(k)
    @cache
    def calc(n,c,j,t):
        d=gcd(n,b)
        vals=[]
        for a,ban,w in laws:
            f=[1]
            for p in ban:
                if n%p==0:f+=[-p*v for v in f]
            s=num=0
            for p in f:
                div=abs(p)
                v=(c*a*pow(div,-1,d))%d
                r,l=sub(n//div,d,v,j,t)
                if 9 in ban and n%3==0 and n%9:
                    z,h=sub(n//div//3,d,(v*pow(3,-1,d))%d,j,t)
                    r,l=3*r-z,3*l-h
                s+=r if p>0 else -r
                num+=l if p>0 else -l
            assert num>0
            vals.append((s,num))
        return average(vals)
    @cache
    def price(x,t=1):
        n=x.denominator
        if n not in orders:return t*cut
        return calc(n,x.numerator%gcd(b,n),int(32*m*x),t)
    def together(A):
        n=lcm(24,*(x.denominator for x in A))
        if n>120000:return C
        z=[int(x*n) for x in A]
        sol=0
        for a,_,weight in laws:
            k=np.arange(a,n,24,dtype=np.int64)
            costs=np.zeros(len(k),dtype=np.int64)
            for i,j in combinations(z,2):
                diff=j-i
                h=k*diff%n
                costs+=E[32*m*diff//n,np.minimum(h,n-h)*Q//n]
            sol+=int(np.minimum(costs,C).sum())*weight
        return (sol+mass*(n//24)-1)//(mass*(n//24))
    active={}
    for n in orders:
        d=gcd(n,b)
        for i in range(d):
            if gcd(i,d)>1 or calc(n,i,0,1)<=cut:continue
            for u in range(i or d,n//(2*m)+1,d):
                if gcd(u,n)==1:
                    x=F(u,n)
                    if price(x)>cut:active[x]=price(x)
    gaps=sorted(active,key=active.get,reverse=True)
    X={(F(0),x):v for x,v in active.items() if v>=1000000}
    report=[len(gaps),len(X)]
    for k in range(3,9):
        if not X:break
        goal=1000000*comb(k,2)
        slack=goal-max(X.values())-cut*(k-1)
        assert slack>0
        Y={}
        for A,v in X.items():
            D=lcm(*(y.denominator for y in A))
            Z=[int(y*D) for y in A]
            pos=set()
            for x in gaps:
                if (k-1)*active[x]+v<goal:break
                n=lcm(D,x.denominator)
                num=x.numerator*(n//x.denominator)
                for z in Z:
                    for y in (z*(n//D)+num,z*(n//D)-num):
                        if max(y,Z[-1]*(n//D)-y)*2*m<=n:pos.add(F(y,n))
            for y in pos.difference(A):
                if sum(price(abs(z-y)) for z in A)+v<goal:continue
                B=sorted(A+(y,))
                B=tuple(z-B[0] for z in B)
                if B in Y:continue
                distances=Counter(j-i for i,j in combinations(B,2))
                value=sum(price(z,t) for z,t in distances.items())
                if m==12 and value>=goal:value=min(value,together(B))
                if value>=goal:Y[B]=value
        X=Y
        fixed=sum(all(u+v==A[-1] for u,v in zip(A,A[::-1])) for A in X)
        report.append((k,slack,(len(X)+fixed)//2))
    print(m,side,report)
    assert not X
    assert report==logs[m,side]
    calc.cache_clear();sub.cache_clear();price.cache_clear()
if __name__=='__main__':
    logs={}
    for row in Path('eight.log').read_text().splitlines():
        z=row.split()
        if z[0]=='case':
            key=int(z[1]),int(z[2]);logs[key]=[int(z[4]),int(z[6])]
        if z[0]=='size':logs[key].append(tuple(map(int,z[1:6:2])))
    ordinary()
    for m in (12,4,20,28,36):
        for s in (1,-1):run(m,s)
    kernel()
    print('PASS')
