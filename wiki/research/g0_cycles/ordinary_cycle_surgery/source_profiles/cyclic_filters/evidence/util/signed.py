"""Exact scalar defect payment and signed-filter repairs at full fixture scope."""
from fractions import Fraction as Q
from functools import reduce
from math import gcd,lcm
from pathlib import Path
import json
import sympy as sp
from .core import masks,numerators,forcing_solution,need

Y=sp.Symbol('Y')


def prefixes(e):
    B=[0]
    for a in e[:-1]:
        B.append(B[-1]+a)
    return B


def poly(v):
    return sp.Poly(sum(a*Y**(len(v)-1-i) for i,a in enumerate(v)),Y,domain=sp.QQ)


def rational(z):
    return Q(int(sp.numer(z)),int(sp.denom(z)))


def analyze(e,target,h,forced=None):
    e,target,h=tuple(e),tuple(target),tuple(h)
    n=len(e);A=sum(e)
    ns,D=numerators(e)
    nt,Dt=numerators(target)
    need(D==Dt and len(target)==n,'same source counts')
    G=gcd(D,ns[0]);c=D//G
    xs=[Q(c*r,D) for r in ns]
    ys=[Q(c*r,D) for r in nt]
    B=prefixes(e);C=prefixes(target)
    U=[2**(B[i]+h[i]) for i in range(n)]
    T=[2**a for a in C]
    modulus=sp.Poly(Y**n-2**A,Y,domain=sp.QQ)
    pu=poly(U)
    need(sp.gcd(pu,modulus).degree()==0,'fixture has regular virtual forcing')
    filt=(poly(T)*sp.invert(pu,modulus)).rem(modulus)
    coefficients=[rational(filt.nth(i)) for i in range(n)]
    den=lcm(*(q.denominator for q in coefficients))
    num=[int(q*den) for q in coefficients]
    rminus=rational(filt.eval(-2))/5
    rplus=rational(filt.eval(3))/5
    d=[int(e[i]==1 and h[i]==h[(i+1)%n]==0) for i in range(n)]
    rd=forcing_solution(e,d)
    defect=[c*2**B[i]*rd[i] for i in range(n)]
    delta=lcm(*(v.denominator for v in defect))
    gate_coeff=gcd(den,D)==1
    gate_five=gcd(rminus.denominator,D)==1
    gate_defect=all(gcd((rplus*v).denominator,D)==1 for v in defect)
    admitted=all(y.denominator==1 for y in ys)
    # The exact criterion is asserted only when both preliminary gates hold.
    if gate_coeff and gate_five:
        need(admitted==gate_defect,'necessary and sufficient scalar defect payment')
    q=forcing_solution(e,[c*2**v for v in h])
    J=[2**B[i]*q[i] for i in range(n)]
    delta_j=lcm(*(v.denominator for v in J))
    f3=rational(filt.eval(3))
    qp, remainder=sp.div(filt-sp.Poly(sp.Rational(f3.numerator,f3.denominator),Y),
                         sp.Poly(Y-3,Y))
    need(remainder.is_zero,'exact admitted-class polynomial division')
    qc=[rational(qp.nth(i)) for i in range(n)]
    qu=[sum(qc[s]*2**(A*((i+s)//n))*U[(i+s)%n] for s in range(n))
        for i in range(n)]
    gate_scalar=gcd((f3/Q(delta_j)).denominator,D)==1
    need(delta==delta_j//gcd(delta_j,5),'exact fifth relation for defect denominator')
    if gate_coeff:
        need(admitted==gate_scalar,'direct full-source scalar criterion')
    for i in range(n):
        actual=sum(coefficients[s]*2**(A*((i+s)//n))*J[(i+s)%n] for s in range(n))
        forcing=sum(coefficients[s]*2**(A*((i+s)//n))*U[(i+s)%n] for s in range(n))
        need(forcing==T[i] and actual==T[i]*ys[i],'all signed forcing and cofactor rows')
        need(actual==c*qu[i]+f3*J[i],'complete admitted-class cofactor parametrization')
        need(forcing==2**(A*((i+1)//n))*qu[(i+1)%n]-3*qu[i]+f3*U[i],
             'complete admitted-class dyadic forcing parametrization')
        need(5*J[i]==6*2**B[i]*xs[i]-c*U[i]-2*defect[i],'full defect decomposition')
    return dict(source=e,target=target,h=h,forcing=c,D=D,G=G,
                unmatched=d,defect_denominator=delta,virtual_denominator=delta_j,
                coefficient_numerators=num,coefficient_denominator=den,
                F_minus2_over5=str(rminus),F_3_over5=str(rplus),
                coefficient_denominator_gcd_D=gcd(den,D),
                coefficient_gate=gate_coeff,fifth_gate=gate_five,defect_gate=gate_defect,
                F_3=str(f3),scalar_gate=gate_scalar,
                admitted=admitted,negative_coefficients=sum(q<0 for q in coefficients),
                source_states=list(map(str,xs)),target_states=list(map(str,ys)),
                source_min=str(min(xs)),target_min=str(min(ys)),
                source_max=str(max(xs)),target_max=str(max(ys)))
