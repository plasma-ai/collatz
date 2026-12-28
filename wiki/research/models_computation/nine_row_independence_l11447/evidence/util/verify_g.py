"""Alternative calculations and stress tests for note G. Run with assertions."""
import six_cert as cert
from fractions import Fraction as F
from math import gcd,lcm,ceil,prod,factorial
from itertools import product,combinations_with_replacement
from functools import cache
B=10**8
assert __debug__
def check_kernel(E):
    # Non-Horner implementation using rationals, before monotone correction.
    for i in range(1,50000):
        u=F(60661,20*i)
        y=u/F(314159,100000)
        x=F(31416*(i+1),10**9)
        v=sum(u**j/factorial(j) for j in range(1,13))
        sinc=sum((-x*x)**j/factorial(2*j+1) for j in range(4))
        h=y*y/(1+y*y)*(1+2/v)/sinc**2
        assert E[i]==max(E[i+1] if i<49999 else 0,min(60000000,ceil(h*h*B)))
    assert E[0]==60000000 and E[-1]==E[-2]
    print("verified 50000 cells")

def gal():
    count=0
    for d in range(1,321):
        for m in range(1,d+1):
            if d%m:continue
            ell=d//m
            M=lcm(d,8)
            step=m if ell%2 else 2*m
            # Both exceptional signs represented by a residue coprime to m.
            for b in ([1,next(i for i in range(d) if gcd(i,m)==1 and i%8 in (3,5))]
                      if m%8==4 and ell%2==0 else [1]):
                residues={(u*b+(m if ell%2==0 and u%8 in (3,5) else 0))%step
                           for u in range(M) if gcd(u,M)==1}
                target={k%step for k in range(d) if gcd(k,m)==1 and
                        (ell%2 or m%8!=4 or (k*b)%8 in (1,7))}
                assert residues==target
                count+=1
    print("rotation tests",count)
    # A 2-by-2 rectangle of good odd differences modulo 8 is impossible.
    for a,b,c in product(range(8),repeat=3):
        if b%2 and a%4==2 and (b-c)%4==2:
            assert len({v%8 in (1,7) for v in [b,c,b-a,c-a]})==2
    print("mod 8 rectangle check passed")

@cache
def ratio(j):
    primes=[p for p in range(2,j+1) if j%p==0 and all(p%q for q in range(2,p))]
    return prod(p-1 for p in primes),prod(2*p for p in primes)

def seven(E):
    # Recompute by direct enumeration including k=0 where applicable.
    # j divides m, so only orders n with n*ratio(j) < 200 need work.
    @cache
    def mean(n,j,sign):
        h=[E[100000*min(k,n-k)//n] for k in range(n) if gcd(j,k)==1
           and (not sign or (k%8 in (1,7))==(sign==1))]
        return (sum(h)+len(h)-1)//len(h)
    def check(m,s):
        W={}
        # Every j|m has ratio >= 1/30 here (checked below).
        assert all(30*ratio(j)[0]>=ratio(j)[1] for j in range(1,m+1) if m%j==0)
        for n in range(2*m,6001):
            j=gcd(n,m)
            a,b=ratio(j)
            if n*a>=200*b:continue
            if n%8: v=mean(n,j,0)
            else:
                v=max(mean(n,j,s if k%8 in (1,7) else -s)
                      for k in range(1,n//(2*m)+1) if gcd(k,n)==1)
            W[n]=v
        base=2400000
        H=max([base]+list(W.values()))
        if 36*H<B:return True
        if 12*(H+2*base)>=B:return False
        for i,j in combinations_with_replacement([n for n in W if W[n]>base],2):
            L=lcm(i,j)
            for k in range(2*m,L+1):
                if L%k or lcm(i,k)!=L or lcm(j,k)!=L:continue
                if not any((L//z)%2==0 for z in (i,j,k)) and L%2==0:continue
                if 12*(W[i]+W[j]+W.get(k,base))>=B:return False
        return True
    for s in (1,-1):
        remaining=[m for m in range(4,181,8) if not check(m,s)]
        print("direct filter remaining",s,remaining)
        assert set(remaining)<=({4,12,20,28,36,44,52,60,84,100,108} if s==1 else {4,12,20})
if __name__=="__main__":
    gal()
    E=cert.envelope()
    check_kernel(E)
    seven(E)
