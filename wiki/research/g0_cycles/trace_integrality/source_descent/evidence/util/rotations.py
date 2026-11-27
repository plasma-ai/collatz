"""Source-rotation interpolation and its full-prime-power sufficient law."""

from fractions import Fraction
from functools import reduce
from math import gcd
from .common import carry, literal, rank, need


def tests(e,m,b):
    e=tuple(e); K=len(e); xs=literal(e,m,b); M=max(xs)
    D=(1<<sum(e))-m**K; E=abs(D)//gcd(abs(D),abs(b))
    rows=[]
    for k in range(1,K):
        f=e[k:]+e[:k]
        dif=[y-x for x,y in zip(e,f)]
        H=reduce(gcd,map(abs,dif))
        if H<2: continue
        p=[0]
        for a,bb in zip(e,f): p.append(p[-1]+a-bb)
        need(p[-1]==0,'rotation profile closes')
        r=[x-min(p[:-1]) for x in p[:-1]]
        two=len(set(r))==2
        if two: need(set(r)=={0,H},'primitive two-level spacing')
        R=[i for i,x in enumerate(r) if x>0]
        W=sum((1<<sum(e[:i]))*m**(K-1-i) for i in R)
        if two: need(((1<<H)-1)*W%E==0,'known rotated source implies full-modulus constraint')
        G=gcd(E,(1<<H)-1)
        for h in range(1,H):
            v=tuple(a+h*d//H for a,d in zip(e,dif))
            need(all(h*d%H==0 for d in dif) and min(v)>=1,'interior lattice word')
            ys=[Fraction(b*carry(v[i:]+v[:i],m),D) for i in range(K)]
            need(max(ys)<M,'strict convex maximum descent')
            integral=all(y.denominator==1 for y in ys)
            predicted=two and ((1<<h)-1)%G==0
            if predicted: need(integral,'source-derived full-prime-power supplier')
            if two:
                need(integral==(((1<<h)-1)*W%E==0),'exact two-level closure')
            if integral:
                need(literal(v,m,b)==ys and rank(v,ys)<rank(e,xs),'literal original rank')
            rows.append(dict(k=k,H=H,h=h,profile=r,two_level=two,
                             source_factor=G,target=v,integral=integral,
                             source_law=predicted,max=str(max(ys)),E=E))
    return rows


def order_census(B=100_000):
    spf=list(range(B+1))
    for p in range(2,int(B**.5)+1):
        if spf[p]==p:
            for n in range(p*p,B+1,p):
                if spf[n]==n: spf[n]=p
    found=[]
    for p in range(5,B+1):
        if spf[p]!=p: continue
        n=p-1;fs=[]
        while n>1:
            q=spf[n];fs.append(q)
            while n%q==0:n//=q
        def order(a):
            n=p-1
            for q in fs:
                while n%q==0 and pow(a,n//q,p)==1:n//=q
            return n
        a=order(2); b=order(3*pow(2,-1,p)%p)
        if gcd(a,b)==1:found.append((p,a,b))
    need(found==[(331,30,11)],'complete prime-order control through 100000')
    return found
