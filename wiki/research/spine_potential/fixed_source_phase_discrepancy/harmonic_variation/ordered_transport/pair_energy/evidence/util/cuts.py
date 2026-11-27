"""Exact fixed-original-source cut recurrence and its literal leakage."""
from .energy import F,M,kap,root_interval,endpoints,check
from .rows import potentials, prod
import json

def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[1],a[1]-b[0]
def scale(c,a):return c*a[0],c*a[1]
def isum(values):
    ans=(F(0),F(0))
    for value in values:ans=add(ans,value)
    return ans

def row_energy(rows,n,weights):
    potential,_=potentials(rows,n,weights)
    result={}
    for m,x,o in rows:
        w=tuple(F(z,M) for z in weights[m])
        result[m]=sub(scale(F(9,2),prod(w,potential[m])),
                      scale(F(1,2**(n+1)),prod(w,(kap[0]**n,kap[1]**n))))
    return result

def compact(a):
    r=10**16
    return [str(F((a[0]*r).__floor__(),r)),str(F((a[1]*r).__ceil__(),r))]

def main():
    for n in (0,1,4,8,14):
        rows=endpoints(range(2,3*2**n,3),n)
        full=endpoints(range(2,3*2**(n+2),3),n+2)
        wi={m:root_interval(o,n) for m,x,o in rows}
        wa={m:root_interval(o,n+2) for m,x,o in full}
        parent={m:2+3*(((m-2)//3)%(2**n)) for m,x,o in full}
        wf={m:((kap[0]**2*wi[parent[m]][0]).__floor__(),
               (kap[1]**2*wi[parent[m]][1]).__ceil__()) for m,x,o in full}
        ei=row_energy(rows,n,wi);ea=row_energy(full,n+2,wa);ef=row_energy(full,n+2,wf)
        for cut in (2,5,31,47,95):
            initial=isum(e for m,e in ei.items() if m<=cut)
            packet=isum(e for m,e in ea.items() if parent[m]<=cut)
            fair=isum(e for m,e in ef.items() if parent[m]<=cut)
            final=isum(e for m,e in ea.items() if m<=cut)
            leak=isum(e for m,e in ea.items() if parent[m]<=cut<m)
            gamma=sub(packet,fair)
            payment=prod((1-kap[1]**4,1-kap[0]**4),initial)
            debt=sub(gamma,payment)
            fair_remainder=sub(fair,prod((kap[0]**4,kap[1]**4),initial))
            residual=add(sub(sub(sub(final,initial),debt),fair_remainder),leak)
            check(residual[0]<=0<=residual[1],('exact cut identity',n,cut))
            check(residual[1]-residual[0]<F(1,10**35),('tight identity enclosure',n,cut))
            check(leak[0]>=0,('positive exact leakage',n,cut))
            bound=F(15,2)*kap[0]**(2*n+4)
            check(fair_remainder[1]<bound,('fair upper strip',n,cut))
            check(leak[1]<bound,('every leaked first-copy child is fresh',n,cut))
            print(json.dumps(dict(n=n,cut=cut,E=compact(initial),next_E=compact(final),
                  debt=compact(debt),fair_remainder=compact(fair_remainder),leakage=compact(leak),
                  identity_contains_zero=True)),flush=True)
