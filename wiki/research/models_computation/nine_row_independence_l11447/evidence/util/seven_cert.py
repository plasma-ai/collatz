"""Note H. Exact, finite seven-point certificate. Python 3.10+, no dependencies beyond note G."""
from math import gcd,prod
from fractions import Fraction as F
from functools import cache
from collections import Counter
from itertools import combinations
from six_cert import envelope

assert __debug__
E=envelope()
U=36*10**8
CAP=7*U//12
TARGET=U//36
T=205*U//10000
I=1743439*36
assert 2*sum(E[:-1])*36<=100000*I
assert I+U*3//1000<=T
assert I+U*(9*6*10000+11*48*100)//(20*10**7)<=T
K=[[min(CAP,36*t*v) for v in E] for t in range(7)]
# The primitive part at m=4 needs extra orders.
def exceptions():
    ps=[2,3,5,7,11,13,17]
    assert prod(p-1 for p in ps)>=200*128
    N=200*64*prod(ps[:-1])//prod(p-1 for p in ps[:-1])
    phi=list(range(N+1))
    q=[1]*(N+1)
    for d in range(2,N+1):
        if phi[d]==d:
            for i in range(d,N+1,d):
                phi[i]-=phi[i]//d
                q[i]*=2
    return frozenset(n for n in range(10001,N+1) if phi[n]<200*q[n])
EX=exceptions()

def recipe(m,sgn):
    if m in (60,84):
        assert sgn==1
        return 24,7,m//12
    p=next((j for j in range(2,m//4+1) if (m//4)%j==0),1)
    if p!=1:
        v=m//4
        while v%p==0:v//=p
        assert v==1
    return 8,(1 if sgn==1 else 3),p

def cutoff(d,r):
    return 200*d if r==1 else (400*d*r)//(r-1)

@cache
def direct(n,d,r,c,t,mix):
    # c and -c have the same mean, by reflection.
    tab=K[t]
    total=num=tot2=num2=0
    for k in range(c,n,d):
        if r>1 and k%r==0:continue
        x=tab[(k if k*2<=n else n-k)*100000//n]
        total+=x
        num+=1
        if mix and gcd(k,n)==1:
            tot2+=x
            num2+=1
    assert num
    if mix:
        assert num2
        total,num=11*total*num2+9*tot2*num,20*num*num2
    return (total+num-1)//num

def solve(m,sgn):
    b,a,p=recipe(m,sgn)
    mix=m==4
    L=F(1,2*m)
    @cache
    def value(x,t=1):
        n=x.denominator
        d=gcd(n,b)
        r=p if n%p==0 else 1
        c=(a*x.numerator)%d
        if mix:
            if n>10000 and n not in EX:return t*T
        elif n>cutoff(d,r):return t*T
        return direct(n,d,r,min(c,(-c)%d),t,mix)
    pool={}
    orders=([*range(8,10001),*sorted(EX)] if mix else
            range(2*m,cutoff(b,p)+1))
    for n in orders:
        d=gcd(n,b)
        r=p if n%p==0 else 1
        if not mix and n>cutoff(d,r):continue
        for i in range(1,min(d,n//(2*m))+1):
            if gcd(i,d)!=1:continue
            c=(a*i)%d
            w=direct(n,d,r,min(c,(-c)%d),1,mix)
            if w<=T:continue
            for j in range(i,n//(2*m)+1,d):
                if gcd(j,n)==1:
                    z=F(j,n)
                    assert value(z)==w
                    pool[z]=w
    high=sorted(pool,key=pool.get,reverse=True)
    X={(F(0),z):v for z,v in pool.items() if v>=TARGET}
    print('case',m,sgn,'large gaps',len(pool),'pairs',len(X))
    for k in range(3,8):
        if not X:break
        goal=k*(k-1)//2*TARGET
        oldmax=max(X.values())
        assert goal-oldmax>(k-1)*T,(m,sgn,k,oldmax)
        Y={}
        for A,v in X.items():
            need=goal-v
            cand=set()
            for h in high:
                if (k-1)*pool[h]<need:break
                for y in A:
                    for x in (y+h,y-h):
                        if A[-1]-L<=x<=L and x not in A:cand.add(x)
            for x in cand:
                if sum(value(abs(x-y)) for y in A)<need:continue
                B=sorted((*A,x))
                key=min(tuple(z-B[0] for z in B),tuple(B[-1]-z for z in reversed(B)))
                if key in Y:continue
                D=Counter(j-i for i,j in combinations(B,2))
                score=sum(value(h,t) for h,t in D.items())
                if score>=goal:Y[key]=score
        print(' size',k,'old upper',oldmax,'extension slack',goal-oldmax-(k-1)*T,'kept',len(Y))
        if k==6:
            for A in sorted(Y):print("  six",*(str(h) for h in A),"upper",Y[A])
        X=Y
    assert not X,(m,sgn,len(X))
    value.cache_clear()

CASES=[(m,s) for m in (4,12,20,28,36,44,52,60,84,100,108) for s in ((1,-1) if m<=20 else (1,))]
if __name__=='__main__':
    print('extra orders',len(EX))
    for m,s in CASES:solve(m,s)
    print('PASS',len(CASES),'cases')
