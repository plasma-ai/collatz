"""Odd genuine multipliers with arbitrarily many imposed evaluated zeros.

Finite exact tests of the two-adic small-column construction. Its infinite
statement and the elementary no-linear-recurrence argument are in the
L4335 and L4336. Here all orbit assertions are finite or certified cycles.
"""
from fractions import Fraction
from math import gcd,lcm
import json
from pathlib import Path
from sympy import Matrix
import lattice_transport as lt
ar,ker,lat=lt.ar,lt.ker,lt.lat


def vq(q):
    q=Fraction(q)
    return ar.v2(q.numerator)-ar.v2(q.denominator) if q else 10**9


def construct(z,H,bank,R,beta=1):
    ns=[e['a']*z+e['b'] for e in bank]
    constraints=[[n*n for n in ns],[e['a']*n for e,n in zip(bank,ns)]]
    for j in range(1,R+1):
        constraints.append([ker.val(row,z) for row in ker.rows(z,bank,H,j,beta)])
    C=Matrix(lat.independent(constraints))
    inds=list(C.rref()[1])
    inv=C[:,inds].inv()
    coeffs=inv*C
    for last in range(max(inds)+1,len(bank)):
        ratios=list(map(Fraction,coeffs[:,last]))
        if any(vq(q)<1 for q in ratios):
            continue
        scale=lcm(*(q.denominator for q in ratios))
        lt.need(scale%2==1,'odd denominator clearing')
        w=[0]*len(bank)
        w[last]=scale
        for i,q in zip(inds,ratios):
            w[i]=-int(scale*q)
            lt.need(w[i]%2==0,'old coefficients are even')
        nonzero=[i for i,x in enumerate(w) if x]
        selected=[bank[i] for i in nonzero]
        w=[w[i] for i in nonzero]
        A=ker.dot(w,[e['a']**2 for e in selected])
        lt.need(A%2==1,'odd genuine multiplier')
        rho=[sum(map(abs,ker.coeff(e,z,beta))) for e in selected]
        checked=[]
        failure=None
        end=min(80,len(H)-max(e['T'] for e in selected)-1)
        for j in range(end):
            F=ker.mix(w,ker.rows(z,selected,H,j,beta))
            value=ker.val(F,z)
            lt.need(ar.v2(F[0])==ar.v2(z),'leading dyadic content at every shift')
            lt.need(ar.v2(gcd(*F))==ar.v2(z),'full content dyadic exponent')
            if j<=R:
                lt.need(value==0,'all imposed exact zeros')
            if value:
                precision=ar.v2(value//gcd(*F))
                lt.need(precision>=min(e['T'] for e in selected)+j,
                        'primitive lower precision')
                failure=dict(shift=j,row=F,content=gcd(*F),primitive_precision=precision,
                             Q=ar.Qfrac(F,z))
                break
            checked.append(j)
        return dict(z=z,R=R,rank=C.rows,columns=len(bank),times=[e['T'] for e in selected],
                    weights=w,A=A,price=lt.weight_price(w,rho),failure=failure,
                    zero_shifts_checked=checked,coefficient_valuations=[vq(q) for q in ratios])
    return dict(z=z,R=R,rank=C.rows,columns=len(bank),verdict='no_small_column_in_finite_bank')


def run():
    data=[]
    for z,p,beta in ((28,3,1),(704,3,1),(63728128,3,1),(2,3,1),(4,3,-1),(22,5,1)):
        H=ker.generalized_history(z,900,p,beta,False)
        if p==5:
            lt.need(all(row[0]%3==1 for row in H),'quinary shifted integer lattice')
        E=ker.generalized_exits(z,H,beta)
        seen=set()
        repeat=len(H)
        for t,(y,*_) in enumerate(H):
            if y in seen:
                repeat=t
                break
            seen.add(y)
        for R in (0,1,2,4,8,12):
            # The cycle controls deliberately keep recurring exits. Other
            # samples use only the finite unrepeated portion when available.
            limit=len(H) if z in (2,4) else repeat
            bank=[e for e in E if e['T']+R+2<limit][:45]
            if len(bank)<3:
                continue
            result=construct(z,H,bank,R,beta)
            result.update(alpha=p,beta=beta)
            data.append(result)
    return data
