from math import prod,gcd
from itertools import combinations_with_replacement
from six_cert import tri
def table(E):
    primes=[2,3,5,7,11,13,17]
    assert prod(p-1 for p in primes)>240*128
    N=240*64*prod(primes[:-1])//prod(p-1 for p in primes[:-1])
    phi=list(range(N+1))
    v=[1]*(N+1)
    for p in range(2,N+1):
        if phi[p]==p:
            for t in range(p,N+1,p):
                phi[t]-=phi[t]//p
                v[t]*=2
    ordinary={}
    biased={}
    for n in range(2,N+1):
        if phi[n]>=240*v[n]:continue
        a=b=0
        for i in range(1,n//2+1):
            if gcd(i,n)==1:
                if i%8 in (1,7):a+=E[40000*i//n]
                else:b+=E[40000*i//n]
        t=phi[n]//2 if n>2 else 1
        ordinary[n]=(a+b+t-1)//t
        if not n%8:biased[n]=((2*a+t-1)//t,(2*b+t-1)//t)
    print('ordinary',[(i,ordinary[i]) for i in ordinary if ordinary[i]>=980000])
    print('bias',max(i for i in biased if max(biased[i])>=1000000),max(t[1] for t in biased.values()))
    assert max(ordinary.values())*2+900000<3000000
    assert 752000*240+28000000<900000*240
    best=max([(sum(ordinary[i] for i in tri0),tri0) for tri0 in combinations_with_replacement([i for i in ordinary if ordinary[i]>900000],3) if tri(*tri0)])
    print("max triangle",best)
    assert best[0]<3000000
if __name__=='__main__':
    assert __debug__
    table(list(map(int,open('costs.txt').readline().split())))
