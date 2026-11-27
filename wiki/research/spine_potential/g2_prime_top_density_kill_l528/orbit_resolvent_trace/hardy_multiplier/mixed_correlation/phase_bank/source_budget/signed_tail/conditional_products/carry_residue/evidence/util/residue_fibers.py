"""Exact six-root mixed logarithmic interaction at torsion fibers."""
from fractions import Fraction as F
from math import prod
import json
from carry_checks import HERE, check, p


def six_root_values(ys, sign):
    C=[0]*6
    for t,y in enumerate(ys):
        C[y%6]+=sign**(t+1)
    cos=(F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2))
    out=[]
    for j in range(6):
        out.append(sum(C[h]*C[k]*cos[((h-k)*j)%6] for h in range(6) for k in range(6)))
    return out


def fiber(ys, sign, r):
    lam=F(1,4**r)
    y=six_root_values(ys,sign)
    f=[1+lam*z for z in y]
    d=sum(f)/6
    p2=[(f[j]+f[(j+3)%6])/2 for j in range(6)]
    p3=[sum(f[(j+2*k)%6] for k in range(3))/3 for j in range(6)]
    ratios=[f[j]*d/(p2[j]*p3[j]) for j in range(6)]
    A=[z-d for z in p2];B=[z-d for z in p3]
    C=[f[j]-p2[j]-p3[j]+d for j in range(6)]
    check(sum(C)==0 and sum(A[j]*B[j] for j in range(6))==0,'commuting root fibers')
    P=(d*sum(1/z for z in p2)/6-1)*(d*sum(1/z for z in p3)/6-1)
    mixed=d*sum(C[j]/(p2[j]*p3[j]) for j in range(6))/6
    check(sum(ratios)/6-1==mixed-P,'exact weighted interaction identity')
    ratio=prod(ratios)
    resolvent=sum(1/p2[j]+1/p3[j]-1/f[j]-1/d for j in range(6))/6
    resolvent_formula=sum((d*d*C[j]-(d+f[j])*A[j]*B[j])/
                           (d*f[j]*p2[j]*p3[j]) for j in range(6))/6
    check(resolvent==resolvent_formula,'exact resolvent mixed determinant formula')
    return dict(sign=sign,r=r,Y=[str(z) for z in y],
                interaction_exp6=str(ratio),positive=ratio>1,
                resolvent_interaction=str(resolvent),resolvent_positive=resolvent>0,
                covariance=str(mixed),product_penalty=str(P),
                raw_signed_excess=str(mixed-P))
