"""Upper mean for the case of few pairs with denominators supported on primes <=23."""
from math import gcd,prod
from signK import A
assert __debug__
# .741 also covers the uniform shift error for large prime powers
assert 715131*29<741000*28 and (155*595000+15000000)*29<741000*155*28
assert 28000000-31*741000==5029000
assert all((36-r)*741000+r*910000<28000000 for r in range(6))
assert 595000*40+2*5029000<910000*40
assert prod([1,2,4,6,10,12])>40*64
assert 40*32*2310<6200*480
phi=list(range(6201));rad=[1]*6201
for p in range(2,6201):
    if phi[p]==p:
        for n in range(p,6201,p):phi[n]=phi[n]//p*(p-1);rad[n]*=2
V=[]
for n in range(2,6201):
    if phi[n]>=40*rad[n]:continue
    for s in ([0,1] if n%8==0 else [-1]):
        w=[min(5029000,A[i*80000//n]) for i in range(1,n//2+1) if gcd(i,n)==1 and
           (s<0 or int(i%8 in (3,5))==s)]
        assert w
        V.append((-(-sum(w)//len(w)),n,s))
print("tested means, maximum, order, side",len(V),*max(V))
assert max(V)[0]<910000
print("PASS")
