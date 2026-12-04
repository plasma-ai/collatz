"""Heuristic calibration only; integrality implies all natural bank units."""
import json
import math


def entropy(p):
    return 0 if not 0<p<1 else -p*math.log2(p)-(1-p)*math.log2(1-p)


def compositions(a,h):
    y=a-h+1
    return y*entropy(1/y) if y>1 else 0


def critical(a,h,q):
    lam=math.log2(q)
    def f(mu):
        ell=.99*a-mu
        if ell<=0:
            return -math.inf
        # Density of positive tolls prime to 2q.  There is no additional
        # independent 1/2 test at each bank once full closure is integral.
        density=(q-1)/(2*q)
        return (compositions(a,h)+compositions(a/lam,h)-.01*a+
                math.log2(density)+math.log2(math.e*math.log(2)*ell)-mu)
    lo,hi=-10000,.99*a
    for _ in range(100):
        mid=(lo+hi)/2
        if f(mid)>0:
            lo=mid
        else:
            hi=mid
    return lo


rows=[]
for q in [3,5]:
    for h in [1,4,19,100,1000,2000]:
        best=(-math.inf,None)
        a=math.log2(q)*h
        while a<max(20000,40*h):
            mu=critical(a,h,q)
            if mu>best[0]:
                best=(mu,a)
            a*=1.005
        rows.append(dict(q=q,h=h,mean=best[0],a=best[1]))
print(json.dumps(rows,indent=2))
