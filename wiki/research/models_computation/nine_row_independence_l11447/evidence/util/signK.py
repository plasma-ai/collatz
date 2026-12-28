"""Exceptional orbit conditional means. Parts per million."""
from means9 import make
from math import prod
from functools import cache
assert __debug__
A,_=make()
A=[min(15000000,x) for x in A]
@cache
def progression(n):
    assert n%8==0
    return [sum(A[80000*min(i,n-i)//n] for i in range(r,n,8)) for r in (1,3)]
def chi(a):
    return int(a%8 in (3,5))
def tables():
    # Inclusion-exclusion on odd primes leaves two mod 8 progressions.
    # arc discrepancy <=2^(omega-1)*2/(phi/2).
    assert 595000*360+30000000<679000*360
    assert prod([1,2,4,6,10,12,16])>360*128
    assert 360*64*30030 < 121000*5760
    out={}
    for n in range(8,121001,8):
        phi=n//2
        m=n
        while m%2==0:m//=2
        ds=[1]
        p=3
        while m>1:
            if p*p>m:p=m
            if m%p==0:
                phi=phi//p*(p-1)
                ds+=[-p*u for u in ds]
                while m%p==0:m//=p
            p+=2
        if phi>=720*len(ds):continue
        out[n]=tuple((sum((1 if u>0 else -1)*progression(n//abs(u))[s^chi(u)] for u in ds)+phi//4-1)//(phi//4) for s in range(2))
    return out
if __name__=="__main__":
    V=tables()
    print('tested',len(V))
    for s in range(2):
        print(s,'maximum',max((v[s],n) for n,v in V.items()))
        print('above 0.679',[n for n,v in V.items() if v[s]>679000])
