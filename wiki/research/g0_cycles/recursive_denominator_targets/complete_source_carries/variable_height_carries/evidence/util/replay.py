"""Replay the fixed mathematical witnesses without the discovery searches."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

HERE=Path(__file__).resolve().parents[1]


def require(ok,message):
    if not ok:raise ArithmeticError(message)


def data(w,q=3):
    a=n=0
    for e in w:
        n=q*n+2**a
        a+=e
    return len(w),a,n,2**a-q**len(w)


def orbit(w,q=3,c=1):
    k,a,n,d=data(w,q)
    x=F(c*n,d)
    xs=[]
    for e in w:
        xs.append(x)
        x=(q*x+c)/2**e
    require(x==xs[0],'literal closed orbit')
    return xs


def context(w,i,j):
    k=len(w)
    a=f=b=0
    while f<k and w[(i+f)%k]==w[(j+f)%k]:
        a+=w[(i+f)%k];f+=1
    require(f<k,'distinct primitive readings')
    while b<k and w[(i-b-1)%k]==w[(j-b-1)%k]:b+=1
    require(b+f<k,'finite two-sided context')
    return f,b,a


def binary_barrier():
    r=json.loads((HERE/'assets'/'binary_pair_word.json').read_text())
    w=tuple(map(int,r['word']))
    k,a,n,d=data(w)
    require((k,a)==(306,485) and d==r['D'] and gcd(n,d)==1,'complete source cell and gcd')
    xs=orbit(w)
    require(len(set(xs))==306 and min(xs)==xs[0],'primitive minimum cut')
    require(F(9452)<xs[0]<9453,'minimum interval')
    valleys=[]
    for i in range(k):
        if w[i]!=1 or w[i-1]!=2:continue
        one=two=0
        while w[(i+one)%k]==1:one+=1
        while w[(i-two-1)%k]==2:two+=1
        # Native forcing is the complete D: G=1.
        X=xs[i]*d
        T=(X-d)/(2*3**two)
        H=(X+d)/2**(one+1)
        require(T.denominator==H.denominator==1 and int(T)%2==int(H)%2==1,'native quotient integrality and parity')
        require(T>=5*d and H>=(5 if one%2 else 1)*d,'strong necessary ordinary sizes')
        valleys.append((one,two,T,H))
    for i,(one,two,T,H) in enumerate(valleys):
        nxt=valleys[(i+1)%len(valleys)]
        require(2**one*H-3**two*T==d and 3**one*H-4**nxt[1]*nxt[2]==d,'both coupled complete source rows')
    require(7<F(min(v[2] for v in valleys),d)<8 and 473<F(min(v[3] for v in valleys),d)<474,'quotient intervals')
    best=None
    count=0
    for i in range(k):
        for j in range(i+1,k):
            f,b,a0=context(w,i,j)
            modulus=2**(a0+1)*3**b
            gap=abs(xs[i]-xs[j])
            ratio=gap/modulus
            require(ratio>=1,'all pair certificates fail')
            num=gap.numerator
            v2=(num & -num).bit_length()-1
            num>>=v2
            v3=0
            while num%3==0:num//=3;v3+=1
            require((v2,v3)==(a0+1,b),'binary context reads exact two-prime valuations')
            if best is None or ratio<best[0]:best=ratio,i,j
            count+=1
    require(count==46665 and str(best[0])==r['full_two_prime_minimum'],'complete pair minimum replay')
    require(best[1:]==(24,259) and 1<best[0]<F(11,10),'strict failure margin')
    v=xs[40]+xs[51]-xs[49]-xs[266]
    require(str(v)==r['four_value']['value'] and F(1,1000)<v<F(1,999),'four-value strict repair')
    sums={xs[i]+xs[j] for i in range(k) for j in range(i+1,k)}
    require(len(sums)==46665,'all two-sums are distinct')
    ordered=sorted(xs)
    density=None
    for q in range(3,k+1):
        span,j=min((ordered[j+q-1]-ordered[j],j) for j in range(k-q+1))
        ratio=F(q*(q-1)//2-1,1)/span
        if density is None or ratio>density[0]:density=ratio,q,j
    recorded=json.loads((HERE/'assets'/'four_density.json').read_text())
    require(str(density[0])==recorded['best_density'] and density[1:]==(83,0),'complete interval-density replay')
    require(density[0]<1,'simple density bound cannot certify the four-value repair')
    return dict(K=k,A=a,G=1,pairs=count,minimum_pair=best[1:],pair_ratio=str(best[0]),
                four_value=str(v),strong_sizes=True,best_four_value_density=str(density[0]))


def structural_pulse():
    w=tuple(map(int,'12121222'))
    t=tuple(map(int,'11212132'))
    k,a,n,d=data(w)
    nt=data(t)[2]
    require(gcd(k,a)==1 and gcd(n,d)==7,'coprime-cell source')
    require(9*nt==7*n+2*d,'literal isolated-one identity')
    p=(0,0,1,0,1,0,1,0)
    require(t==tuple(w[i]+p[i]-p[(i+1)%k] for i in range(k)),'legal structural pulse')
    total=0;s=0
    for i,e in enumerate(w):
        total+=p[i]*3**(k-1-i)*2**s;s+=e
    require(total==F(4*(n-d),9) and total%7==0,'forced full-gcd zero sum')
    require(sum(e>1 for e in t)<sum(e>1 for e in w),'strict original block charge')
    return dict(source=w,target=t,G=7,K=k,A=a,seed=total//7)


def native_control(q,c,start):
    x=start;seen=set();word=[];xs=[]
    while x not in seen:
        seen.add(x);xs.append(x)
        y=q*x+c
        e=(abs(y)&-abs(y)).bit_length()-1
        require(e>=1,'odd native phase')
        word.append(e);x=y//2**e
    require(x==start and len(word)<100,'specified native control is a full cycle')
    require(orbit(tuple(word),q,c)==xs,'native forcing and sign preserved')
    for i in range(len(word)):
        for j in range(i+1,len(word)):
            f,b,a=context(tuple(word),i,j)
            modulus=2**(a+1)*q**b
            require(abs(xs[i]-xs[j])%modulus==0,'native ordinary pair spacing')
    return dict(multiplier=q,forcing=c,start=start,word=word,values=xs)
