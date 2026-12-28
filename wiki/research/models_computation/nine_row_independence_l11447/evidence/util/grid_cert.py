"""Finite parts of L11447 F. Python 3.10+, integer arithmetic only."""
from itertools import permutations,combinations,product
from collections import Counter
from math import gcd

def dot(u,v):return sum(a*b for a,b in zip(u,v))
def cross(u,v):
    a,b,c=u
    d,e,f=v
    return (b*f-c*e,c*d-a*f,a*e-b*d)
def minus(u,v):return tuple(x-y for x,y in zip(u,v))

def sign(t):
    return (-1)**sum(x>y for x,y in combinations(t,2))
perms=list(permutations(range(4)))

def gaussian():
    # tau assigns the four column offsets to the rows in increasing grid order.
    # E - E_min = (tau[1]-2)*a + (tau[2]-1)*b + tau[3]*A.
    # For x=(a,b,A)/L a hit has h dot x=1 or 3, equivalently P dot x=3.
    points=[]
    for t in perms:
        h=(t[1]-2,t[2]-1,t[3])
        if not any(h):continue
        for factor in (1,3):
            points.append((tuple(factor*v for v in h),sign(t)*(1 if factor==3 else -1)))
    P=[p for p,_ in points]
    assert len(P)==46 and max(Counter(P).values())<5
    maxline=max(sum(not any(cross(minus(p,q),minus(r,q))) for r in P)
                for p,q in combinations(P,2) if p!=q)
    assert maxline<5
    answers=set()
    for p,q,r in combinations(P,3):
        h=cross(minus(q,p),minus(r,p))
        den=dot(h,p)
        if not den:continue
        num=[3*v for v in h]
        if den<0:den=-den;num=[-x for x in num]
        if not (0<num[0]<num[1]<num[2]<=den):continue
        hits=[s for v,s in points if dot(v,num)==3*den]
        if len(hits)<5:continue
        g=gcd(*num,den)
        answers.add((*[v//g for v in num],den//g,len(hits),sum(hits)))
    print('points',len(P),'max collinear with multiplicities',maxline)
    print('all shapes with >=5 odd hits (a,b,A,L,count,signed sum)',sorted(answers))
    assert answers=={(1,2,3,3,7,7)}

def pure():
    hist=Counter()
    for bits in product([0,1],repeat=12):
        C=[[sum(bits[3*i:3*i+j]) for j in range(4)] for i in range(4)]
        m=Counter(sum(C[i][j] for i,j in enumerate(t)) for t in perms)
        pairs=[(a,b) for a,b in combinations(sorted(m),2) if m[a]>=8 and m[b]>=9]
        assert all(b==a+1 for a,b in pairs)
        hist[len(pairs)]+=1
    print('all 4096 step tables by number of possible endpoint pairs',sorted(hist.items()))

def parameters():
    M=225*7
    base=9**6*24
    D=219
    assert base<2**24 and (24*9**4)**253 < base**D
    print('M',M,'norm base',base,'coarse exponent',24*D)
    print('sufficient n for full grid and slope bound',6*M*M)
    assert base**D>2**750 and base**D>6*M*M
    # Number of decimal digits without converting a huge integer to a string.
    t=base**D
    k=0
    while t:t//=10**100;k+=100
    while 10**(k-1)>base**D:k-=1
    print('decimal digits in base^D',k)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    gaussian()
    pure()
    parameters()
