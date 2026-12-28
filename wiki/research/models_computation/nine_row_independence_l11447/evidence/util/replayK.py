"""Independent order-pattern search. No saved means or J enumeration used."""
from itertools import combinations,product
from functools import cache
from math import comb,prod
from means9 import make
assert __debug__
A,_=make()
A=[min(x,15000000) for x in A]
# phi(N) / 2^omega >= 180 already suffices at 0.679
T=679000
assert sum(A[:-1])<595000*40000 and 595000*180+15000000<T*180
assert prod([1,2,4,6,10,12,16])>180*128 # seven primes
assert 180*64*30030 < 61000*5760
@cache
def fac(k):
    f={}
    p=2
    while p*p<=k:
        while k%p==0:
            f[p]=f.get(p,0)+1
            k//=p
        p+=1
    if k>1:f[k]=1
    return f
@cache
def allmean(n):
    v=sum(A[80000*i//n] for i in range(1,(n+1)//2))
    return A[0]+2*v+(0 if n%2 else A[40000])
vals={}
for n in range(2,61001):
    phi=n
    ds=[1]
    for p in fac(n):
        phi=phi//p*(p-1)
        ds+=[-p*d for d in ds]
    if phi>=180*len(ds):continue
    v=sum((1 if d>0 else -1)*allmean(n//abs(d)) for d in ds)
    vals[n]=(v+phi-1)//phi
def W(n):return vals.get(n,T)
pool=[n for n in vals if W(n)>T]
@cache
def choices(a,b):
    # p-adic levels for a third side given two others
    opts=[]
    for p in fac(a).keys()|fac(b).keys():
        i,j=fac(a).get(p,0),fac(b).get(p,0)
        opts.append([p**max(i,j)] if i!=j else [p**h for h in range(i+(p!=2))])
    return {prod(t) for t in product(*opts)}-{1}
def goal(k):return (28000000*comb(k,2)+35)//36
# Keep every labelled extension, with no isomorphism reduction.
L={((0,n),(n,0)):W(n) for n in pool if W(n)>=goal(2)}
print('means',len(vals),'pool',len(pool),'pairs',len(L))
for k in range(3,10):
    slack=goal(k)-max(L.values())-(k-1)*T
    assert slack>0
    Y={}
    for M,v in L.items():
        for h in pool:
            if v+(k-1)*W(h)<goal(k):continue
            for j in range(k-1):
                def extend(r,w):
                    if len(r)==k-1:
                        N=tuple(row+(u,) for row,u in zip(M,r))+(r+(0,),)
                        Y[N]=w
                        return
                    i=len(r)
                    z={h} if i==j else choices(h,M[j][i]).copy()
                    for t,u in enumerate(r):z.intersection_update(choices(u,M[t][i]))
                    for e in z:
                        if W(e)>W(h) or w+W(e)+(k-2-i)*W(h)<goal(k):continue
                        # Check triple of old vertices and new vertex at prime 3.
                        a=fac(e).get(3,0)
                        if a:
                            ids=[t for t,u in enumerate(r) if fac(u).get(3,0)==a==fac(M[i][t]).get(3,0)]
                            if any(fac(M[q][t]).get(3,0)==a for q,t in combinations(ids,2)):continue
                        extend(r+(e,),w+W(e))
                extend((),v)
    print(k,'slack',slack,'extensions',len(Y),'max',max(Y.values(),default=0),flush=True)
    L=Y
    if not L:break
assert not L
print("PASS")
