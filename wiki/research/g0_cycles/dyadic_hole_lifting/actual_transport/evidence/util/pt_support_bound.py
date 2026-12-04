"""First tests of the proved pure-unit slope support bound, with exact integers.

These tests check the algebra and boundary regimes, not an exhaustive proof
by census. L8605's proof gives the inequalities for all larger lengths.
"""
from fractions import Fraction as F
from math import gcd
from collections import Counter
import json

def require(ok,message):
    if not ok:raise ArithmeticError(message)

def lg(x):
    k=x.numerator.bit_length()-x.denominator.bit_length()
    return k-1 if x<F(2)**k else k

def v2(n):return (abs(n)&-abs(n)).bit_length()-1
def v3(n):
    n=abs(n);v=0
    while n%3==0:n//=3;v+=1
    return v

require(3**12>2**19 and 3**5<2**8,'elementary logarithm enclosure')
require(2**50>512 and 2*512**10>513**10,'small-n growth inequality starts and persists')
require(F(33,50)*512+8<512,'small-n K bound starts')
require(F(32768,12)-F(401,100)>2726,'large first gap height bound')
require(F(3,5)*511+F(101,100)<308,'short second gap height bound')
require(F(3,2)*511+3<770,'short second gap exponent bound')
require(308+F(8,5)*511+1<1127,'B coefficient size bound')

counts=Counter(); minima={}
def one(n,m,ff,gg,theta):
    pn=3**n;pm=3**m
    P=F(pn,2**ff);Q=F(pm,2**gg)
    d=lg(theta*P);e=lg(theta*P*Q)-d
    if 0 in (d,e,d+e):return
    H=max(0,d,d+e);weights=[2**H,2**(H-d),2**(H-d-e)]
    cs=[weights[1]-weights[2],weights[2]-weights[0],weights[0]-weights[1]]
    g=gcd(gcd(*cs[:2]),cs[2]);gf=g//3**v3(g)
    if gf>1:counts['nonunit_primitive_divisors']+=1
    N=cs[0]*2**(ff+gg)+cs[1]*pn*2**gg+cs[2]*pn*pm
    require(N!=0,'separated slope nonzero')
    a,b=v2(N),v3(N)
    core=abs(N)//2**a//3**b
    require(core>gf,'separated primitive slope has norm greater than one')
    if m>=512:
        X=e+min(d,0);j=abs(d)
        require(H==d+e and X<gg,'last gap height order and binary uniqueness')
        require(a==X,'last gap exact binary valuation')
        K=cs[0]*2**ff+cs[1]*pn
        require(K%2==1,'nonzero odd lower cluster')
        vv=v3(2**e-1)
        if n>vv:
            require(b==vv,'first ternary term is unique')
            counts['last_gap_large_n']+=1
        else:
            require(abs(K)*2<pn*pm and b==v3(K),'small-n lower-cluster bound')
            counts['last_gap_small_n']+=1
        require(abs(N)*2>=abs(cs[2])*pn*pm,'last-term dominance')
        counts['last_gap_negative_d' if d<0 else 'last_gap_positive_d']+=1
    else:
        r=max(e,0);ss=max(-e,0);L=d+r
        A=pm-2**gg;B=2**(gg+ss)-2**r*pm
        require(B and A%2,'nonzero odd dominant A and nonzero B')
        require(L>2726 and abs(B)<2**1127,'large first gap coefficient bounds')
        require(a==v2(B) and b==v3(cs[0]),'large first gap exact valuations')
        require(abs(N)>pn*2**(L-2),'large first gap dominance')
        counts['first_gap_negative_e' if e<0 else 'first_gap_positive_e']+=1
    counts['checked']+=1

phases=[F(1),F(3,2),F(1999,1000)]
for n in (1,2,3,4,7,8,16,64,512,1024):
    for m in (512,513,1024):
        for ff in sorted({n,n+2*((n+6)//4)}):
            for gg in sorted({m,m+2*((m+6)//4)}):
                for phase in phases:one(n,m,ff,gg,phase)
for n in (32768,32769):
    for m in (1,2,3,4,8,32,128,511):
        for ff in sorted({n,n+2*((n+6)//4)}):
            for gg in sorted({m,m+2*((m+6)//4)}):
                for phase in phases:one(n,m,ff,gg,phase)
require(all(counts[k]>0 for k in ('last_gap_small_n','last_gap_large_n',
    'last_gap_negative_d','last_gap_positive_d','first_gap_negative_e','first_gap_positive_e',
    'nonunit_primitive_divisors')),
    'all delicate valuation/sign branches tested')
print(json.dumps(dict(counts=counts,genuine_support_bound=33280,reduced_equal_height_bound=48),indent=2))
