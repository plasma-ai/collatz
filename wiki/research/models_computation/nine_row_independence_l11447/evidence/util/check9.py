"""Separate arithmetic checks of J. Does not verify the graph search or its mathematical inputs."""
import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd,factorial
from pathlib import Path
from means9 import make
assert __debug__
A,B=make()
def verify(x,fee):
    if fee==28000000:return
    # Check z >= (280/3)(x+4/5 - 2 sqrt(2x/5 + 4/25)) by squaring.
    y=x+F(4,5)-F(3*fee,280000000)
    assert y<=0 or y*y<=4*(F(2,5)*x+F(4,25))
for i in range(1,40000):
    x=F(31416*(i+1),800000000)
    z=F(58892*80000,2000000*i)
    y=(z*100000/314159)**2
    s=sum((-x*x)**j/factorial(2*j+1) for j in range(4))
    c=1+2/sum(z**j/factorial(j) for j in range(1,13))
    for j,R in enumerate((A,B)):
        verify((y*c/(1+y)*(1-j/(1+y))+F(326,10**6))/s**2,R[i])
assert A[0]==B[0]==28000000 and A[-1]==A[-2] and B[-1]==B[-2]
assert all(A[i]>=A[i+1] and B[i]>=B[i+1] and A[i]>=B[i] for i in range(40000))
assert all(b==a for a,b in zip(A,B) if a==28000000)
print('verified both bounds in every cell',flush=True)
data={int(n):t for n,t in json.loads(Path('means9.json').read_text()).items()}
# Independent factorization, then check both means at all small orders and
# selected high orders against inclusion-exclusion of exact divisor sums.
def primes(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p+=1
    if n>1:yield n
count=0
for n in range(2,203537):
    phi=n
    ds=[1]
    for p in primes(n):
        phi-=phi//p
        ds+=[-p*z for z in ds]
    assert (phi<610*len(ds))==(n in data)
    if n in data and (n<3500 or n%73==0 or data[n][0]*36>=28000000):
        a=b=0
        for d in ds:
            M=n//abs(d)
            sign=1 if d>0 else -1
            for k in range(M):
                i=min(k,M-k)*80000//M
                a+=sign*A[i];b+=sign*B[i]
        assert data[n]==[(a+phi-1)//phi,(b+phi-1)//phi]
        count+=1
print('verified sieve and',count,'pairs of means')
g=[0,4,7,10,14,92,95,99,102]
D=840
R=[]
for k in range(D):
    if gcd(D,k)>1:continue
    t=[(j-i)*k%D for i,j in combinations(g,2)]
    R.append((sum(A[min(z,D-z)*80000//D] for z in t),k))
print('test grid',g,'denominator',D)
print('sum of rotated scores and count',sum(t[0] for t in R),len(R),'least score and rotation',min(R))
assert sum(t[0] for t in R)>28000000*len(R) and min(R)[0]<28000000
print('PASS')
