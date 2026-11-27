"""Integer capacity and exact finite progression primitives."""
from functools import lru_cache
from fractions import Fraction as Q
from math import comb


def prefix(m, n, multiplier=3, carry=1):
    x=m; odds=0
    for _ in range(n):
        if x%2:
            x=(multiplier*x+carry)//2; odds+=1
        else:
            x//=2
    return x,odds


@lru_cache(None)
def height(n,x):
    if n==0:return 0
    result=height(n-1,2*x)
    if x%3==2:result=max(result,1+height(n-1,(2*x-1)//3))
    return result


@lru_cache(None)
def suffix_counts(k,r):
    if k==0:return (1,)
    modulus=3**(k-1)
    row=list(suffix_counts(k-1,(2*r)%modulus))+[0]
    if r%3==2:
        for j,v in enumerate(suffix_counts(k-1,((2*r-1)//3)%modulus)):
            row[j+1]+=v
    return tuple(row)


def multiplicity_cap(n,k,o,r):
    return sum(v*comb(n-k,o-j) for j,v in enumerate(suffix_counts(k,r%(3**k)))
               if 0<=o-j<=n-k)


def word_hinge(r,q,o,R):
    count=max(0,(R.numerator-1-R.denominator*r)//(R.denominator*q)+1)
    return 6**o*(count*(R-r)-Q(q*count*(count-1),2))


def word_child_hinge(r,q,o,R):
    from .capacity import benefit
    return Q(benefit(r,q,o,R.numerator,R.denominator),R.denominator)


class SuffixCapacity:
    def __init__(self,values):
        n=1
        while n<len(values):n*=2
        self.n=n;self.length=len(values)
        self.mn=[10**50]*(2*n);self.lazy=[0]*(2*n)
        self.mn[n:n+len(values)]=values
        for k in range(n-1,0,-1):self.mn[k]=min(self.mn[2*k],self.mn[2*k+1])
    def push(self,k):
        if self.lazy[k]:
            for c in (2*k,2*k+1):
                self.mn[c]+=self.lazy[k];self.lazy[c]+=self.lazy[k]
            self.lazy[k]=0
    def query(self,start,k=1,lo=0,hi=None):
        if hi is None:hi=self.n
        if hi<=start:return 10**50
        if start<=lo:return self.mn[k]
        self.push(k);mid=(lo+hi)//2
        return min(self.query(start,2*k,lo,mid),self.query(start,2*k+1,mid,hi))
    def add(self,start,amount,k=1,lo=0,hi=None):
        if hi is None:hi=self.n
        if hi<=start:return
        if start<=lo:
            self.mn[k]+=amount;self.lazy[k]+=amount;return
        self.push(k);mid=(lo+hi)//2
        self.add(start,amount,2*k,lo,mid);self.add(start,amount,2*k+1,mid,hi)
        self.mn[k]=min(self.mn[2*k],self.mn[2*k+1])
