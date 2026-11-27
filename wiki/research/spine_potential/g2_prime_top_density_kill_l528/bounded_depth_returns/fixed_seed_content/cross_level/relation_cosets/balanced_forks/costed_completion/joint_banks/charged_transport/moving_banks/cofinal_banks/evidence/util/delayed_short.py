"""Full-kernel price repair of the delayed-failure construction.

Use two small dyadic columns beyond a complete constraint basis, so the
saturated kernel has rank two. Minimize original price over A odd and
nonzero next evaluation. Compute the exact cheapest A-odd zero direction
as a separate obstruction. No height maximum is inferred from a price
minimum.
"""
from fractions import Fraction
from math import gcd,isqrt
import json
from pathlib import Path
from sympy import Matrix
import delayed_failure as df
lt,ar,ker,lat=df.lt,df.ar,df.ker,df.lat


def test(z,H,E,R):
    ns=[e['a']*z+e['b'] for e in E]
    C=[[n*n for n in ns],[e['a']*n for e,n in zip(E,ns)]]
    C += [[ker.val(row,z) for row in ker.rows(z,E,H,j)] for j in range(1,R+1)]
    M=Matrix(lat.independent(C))
    inds=list(M.rref()[1])
    quot=M[:,inds].inv()*M
    last=[]
    for i in range(max(inds)+1,len(E)):
        if all(df.vq(x)>=1 for x in quot[:,i]):
            last.append(i)
            if len(last)==2:
                break
    if len(last)<2:
        return dict(z=z,R=R,verdict='finite_bank_exhausted')
    js=inds+last
    bank=[E[i] for i in js]
    K,_,_=ker.kernel_Z([[int(row[i]) for i in js] for row in M.tolist()])
    lt.need(len(K)==2,'full delayed rank-two kernel')
    rho=[sum(map(abs,ker.coeff(e,z))) for e in bank]
    aa=[e['a']**2 for e in bank]
    RR=ker.rows(z,bank,H,R+1)
    U,V=lat.gauss(K,rho)
    AU,AV=ker.dot(U,aa),ker.dot(V,aa)
    FU,FV=ker.mix(U,RR),ker.mix(V,RR)
    eu,ev=ker.val(FU,z),ker.val(FV,z)
    if eu==ev==0:
        return dict(z=z,R=R,times=[e['T'] for e in bank],verdict='next_row_rank_stall')
    lt.need(AU%2 or AV%2,'odd genuine coset exists')
    best=None
    def consider(s,t):
        nonlocal best
        if (s*AU+t*AV)%2!=1 or s*eu+t*ev==0:
            return
        w=tuple(s*u+t*v for u,v in zip(U,V))
        F=tuple(s*f+t*g for f,g in zip(FU,FV))
        rec=(lt.weight_price(w,rho),-ar.Qfrac(F,z),w,F,s,t)
        if best is None or rec<best:
            best=rec
    for s in range(-2,3):
        for t in range(-2,3):
            consider(s,t)
    lt.need(best,'odd nonzero first-failure point')
    bound=best[0]
    a,b,c=lat.gram(U,U,rho),lat.gram(U,V,rho),lat.gram(V,V,rho)
    tmax=isqrt(bound*bound*a//(a*c-b*b))
    if 2*tmax+1>100000:
        return dict(z=z,R=R,verdict='envelope_too_large',envelope=2*tmax+1)
    for t in range(-tmax,tmax+1):
        if AU%2==0 and (t*AV)%2!=1:
            continue
        roots=[Fraction(-t*v,u) for u,v in zip(U,V) if u]
        for q in roots:
            f=q.numerator//q.denominator
            for s in range(f-4,f+5):
                consider(s,t)
    cost,negQ,w,F,s,t=best
    zero=tuple((ev//gcd(eu,ev))*u-(eu//gcd(eu,ev))*v for u,v in zip(U,V))
    zero_odd=ker.dot(zero,aa)%2==1
    zero_price=lt.weight_price(zero,rho) if zero_odd else None
    lt.need(all(ker.val(ker.mix(w,ker.rows(z,bank,H,j)),z)==0 for j in range(R+1)),
            'earlier evaluations vanish')
    lt.need(ar.v2(gcd(*F))==ar.v2(z),'full dyadic content')
    return dict(z=z,R=R,verdict='complete',times=[e['T'] for e in bank],
                weights=w,A=ker.dot(w,aa),price=cost,row=F,content=gcd(*F),
                primitive_precision=ar.v2(ker.val(F,z)//gcd(*F)),Q=-negQ,
                zero_odd=zero_odd,zero_minimum_price=zero_price,
                cheaper_than_every_odd_zero=(zero_price is None or cost<zero_price),
                tmax=tmax)


def run():
    data=[]
    for z in (28,704,63728128):
        H=ar.history(z,20000)
        E=ar.exits(z,H)
        for R in (0,1,2,4,8):
            bank=[e for e in E if e['T']+R+3<len(H)][:45]
            data.append(test(z,H,bank,R))
    return data
