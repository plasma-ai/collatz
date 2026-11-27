"""Reconstruct odd-A delayed banks and verify the exact charge identity."""
from fractions import Fraction
from math import gcd,log2
import json
from pathlib import Path
import delayed_short as ds
lt,ar,ker=ds.lt,ds.ar,ds.ker


def check(z,H,bank,w,j):
    F=ker.mix(w,ker.rows(z,bank,H,j))
    e=ker.val(F,z)
    if not e:
        return None
    d=ar.v2(z)
    g=gcd(*F)
    lt.need(ar.v2(g)==d,'exact dyadic content at this shift')
    Tmin,Tmax=min(x['T'] for x in bank),max(x['T'] for x in bank)
    L=Tmax+j+1
    y,a,E,_=H[L]
    B=ker.price(w,z,bank)
    M=a+E
    extra=ar.v2(e//g)-Tmin-j
    gamma=Fraction(B*M,abs(F[0])+abs(F[1]))
    godd=g//(1<<d)
    prefactor=Fraction(a*z+E,a+E)
    lt.need(extra>=0 and gamma>=1 and 1<=prefactor<=z,'accounting ranges')
    rhs=prefactor*Fraction(2)**(d+extra-(Tmax-Tmin)-1)*godd*gamma/(B*y)
    lt.need(rhs==ar.Qfrac(F,z),'full exact charge decomposition')
    return dict(z=z,times=[x['T'] for x in bank],shift=j,primitive_Q=rhs,
                extra_precision=extra,odd_content=godd,cancellation_gain=gamma,
                price=B,endpoint=y,span=Tmax-Tmin,prefactor=prefactor)


def run():
    records=[]
    for z in (28,704,63728128):
        H=ar.history(z,20000)
        E=ar.exits(z,H)
        byT={e['T']:e for e in E}
        for R in (0,1,2,4):
            candidates=[e for e in E if e['T']+R+9<len(H)][:45]
            rec=ds.test(z,H,candidates,R)
            lt.need(rec['verdict']=='complete','reconstructed short genuine vector')
            bank=[byT[t] for t in rec['times']]
            for j in range(R+1,R+7):
                ans=check(z,H,bank,rec['weights'],j)
                if ans:
                    records.append(ans)
    return records
