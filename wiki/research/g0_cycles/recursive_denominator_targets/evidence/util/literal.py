"""Exact numerator recursion, composition enumeration and literal decoding."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd

def N(w, m=3):
    n=s=0
    for e in w:
        n,s=m*n+2**s,s+e
    return n

def D(w,m=3): return 2**sum(w)-m**len(w)
def cell(k,a):
    for cuts in combinations(range(1,a),k-1):
        p=(0,)+cuts+(a,)
        yield tuple(p[j+1]-p[j] for j in range(k))

def decode(n,k,a):
    n=F(n)
    if n.denominator!=1 or n<=0 or k<1 or a<k: return None
    m=n.numerator; used=0; w=[]
    for j in range(k-1):
        m-=3**(k-1-j)
        if m<=0: return None
        v=(m&-m).bit_length()-1
        if v<1: return None
        w.append(v); used+=v; m>>=v
        if used>a-(k-1-j): return None
    if m!=1 or a-used<1: return None
    w.append(a-used)
    return tuple(w)

def smoothpart(x):
    x=abs(x)
    for p in (2,3):
        while x and x%p==0: x//=p
    return x

def smooth(q): return smoothpart(F(q).denominator)==1

def coset(q):
    q=F(q)
    return F(smoothpart(q.numerator),smoothpart(q.denominator))

def root(w):
    for p in range(1,len(w)+1):
        if len(w)%p==0 and w[:p]*(len(w)//p)==w: return w[:p]

def rank(w):
    v=root(tuple(w)); return (sum(v)-len(v),sum(e>1 for e in v))

def require(c,msg):
    if not c: raise AssertionError(msg)
