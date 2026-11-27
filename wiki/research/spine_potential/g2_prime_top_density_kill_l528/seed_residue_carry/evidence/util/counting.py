"""Exact Euclidean counts in a rational wedge of one congruence lattice."""
from fractions import Fraction as F
import random
from flint import fmpz
from .checks import require as need

def floor_sum(n,m,a,b):
    """Sum floor((a*i+b)/m), 0<=i<n, by Euclidean reciprocity."""
    need(n>=0 and m>0,'floor sum domain')
    n,m,a,b=map(fmpz,(n,m,a,b))
    answer=fmpz(0)
    while True:
        aa,a=divmod(a,m);bb,b=divmod(b,m)
        answer+=aa*n*(n-1)//2+bb*n
        top=a*n+b
        if top<m:return int(answer)
        n,b=divmod(top,m)
        m,a=a,m


def sum_to(n,m,a,b):
    return floor_sum(n,m,a,b+a)


def count_pairs(H,lo,hi,r,q,cap=None):
    """Count A>=1, lo*A<=B<=hi*A, A+B<=H, B=-r*A mod q."""
    need(0<=lo<=hi and q>0,'wedge domain')
    N=H*lo.denominator//(lo.numerator+lo.denominator)
    if cap is not None:N=min(N,cap)
    if N<=0:return 0
    split=min(N,H*hi.denominator//(hi.numerator+hi.denominator))
    upper=sum_to(split,q*hi.denominator,r*hi.denominator+hi.numerator,0)
    upper+=sum_to(N,q,r-1,H)-sum_to(split,q,r-1,H)
    lower=sum_to(N,q*lo.denominator,r*lo.denominator+lo.numerator,-1)
    need(upper>=lower,'nonnegative lattice count')
    return upper-lower


def minimum_pair(lo,hi,r,q):
    need(lo<hi,'positive wedge width')
    H=1
    while not count_pairs(H,lo,hi,r,q):H*=2
    low=0;high=H
    while high-low>1:
        mid=(low+high)//2
        if count_pairs(mid,lo,hi,r,q):high=mid
        else:low=mid
    H=high
    aa=0;bb=H*lo.denominator//(lo.numerator+lo.denominator)
    while bb-aa>1:
        mid=(aa+bb)//2
        if count_pairs(H,lo,hi,r,q,mid):bb=mid
        else:aa=mid
    A=bb
    B=(-r*A)%q
    lower=(lo.numerator*A+lo.denominator-1)//lo.denominator
    B+=q*max(0,(lower-B+q-1)//q)
    need(A>=1 and lo*A<=B<=hi*A and A+B==H,'recovered minimum')
    need((r*A+B)%q==0 and count_pairs(H-1,lo,hi,r,q)==0,'minimum certificate')
    return A,B


def first_tests():
    rng=random.Random(307)
    for _ in range(1000):
        n=rng.randrange(50);m=rng.randrange(1,50);a=rng.randrange(-100,101);b=rng.randrange(-100,101)
        need(floor_sum(n,m,a,b)==sum((a*i+b)//m for i in range(n)),'floor sum direct test')
    for _ in range(300):
        q=1<<rng.randrange(1,7);r=rng.randrange(q)
        lo=F(rng.randrange(8),rng.randrange(1,8));hi=lo+F(rng.randrange(1,8),rng.randrange(1,8))
        H=rng.randrange(1,60)
        actual=sum(1 for A in range(1,H+1) for B in range(H-A+1) if lo*A<=B<=hi*A and (r*A+B)%q==0)
        need(count_pairs(H,lo,hi,r,q)==actual,'wedge count direct test')
        A,B=minimum_pair(lo,hi,r,q)
        if A+B<100:
            need(all(not(lo*a<=b<=hi*a and (r*a+b)%q==0) for a in range(1,A+B) for b in range(A+B-a)), 'minimum direct test')
