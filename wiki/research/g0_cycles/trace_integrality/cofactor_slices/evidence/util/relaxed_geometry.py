"""Exact source-local lattice/rank relaxation and its nonliteral control."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sympy as sp

from coupled_profiles import check, data, prefix, linop, valuation

HERE=Path(__file__).resolve().parents[1]
OUTPUT=HERE/"output"
OUTPUT.mkdir(parents=True, exist_ok=True)


def main():
    m,b=3,-1
    e=(1,1,1,2,1,1,4)
    K,A=len(e),sum(e)
    D,_,xs=data(m,b,e)
    S=prefix(e)
    i=xs.index(max(xs))
    E=abs(D)
    epsilon=Q(E,256)
    lam=1+epsilon
    F=[b*Q(2)**s for s in S]
    F[i]*=lam
    H0=sum(m**(K-1-j)*F[j] for j in range(K))/D
    H=[H0]
    for j in range(K-1):
        H.append(m*H[-1]+F[j])
    check(linop(H,m,A)==tuple(F),'all full-modulus perturbed cofactor rows')
    check(all((h.denominator & (h.denominator-1))==0 for h in H),
          'complete cofactor remains dyadic')
    normalized=[H[j]/(Q(2)**S[j]*(lam if j==i else 1)) for j in range(K)]
    check(max(normalized)<max(xs),'strict real maximum decrease')
    check(1<lam<2,'no positive power of two in this open interval')
    check(lam.numerator==395 and lam.denominator==256,'exact nonpower multiplier')
    check(max(normalized)==Q(8051,128),'exact relaxed maximum')
    check(any(valuation(H[(j+1)%K])+(A if j+1==K else 0)<=valuation(H[j])
              for j in range(K)), 'positive cofactor custody does not preserve a legal word')
    mass=sp.Matrix([[2**sum(e[(j+r)%K] for r in range(s)) for j in range(K)]
                    for s in range(K)])
    rhs=sp.Matrix([f/b for f in F])
    check(mass.rank()==K,'relaxed control retains full rational source support')
    coeff=[Q(c) for c in mass.inv()*rhs]
    for s in range(K):
        check(sum(coeff[j]*int(mass[s,j]) for j in range(K))==F[s]/b,
              'every relaxed signed mass row')
        check(sum(coeff[j]*int(mass[s,j])*xs[(j+s)%K] for j in range(K))==H[s],
              'every relaxed actual source-cofactor row')
    out=dict(m=m,b=b,e=e,D=D,E=E,source=xs,index=i,multiplier=lam,
             cofactor=H,forcing=F,normalized_states=normalized,
             source_max=max(xs),relaxed_max=max(normalized),
             valuations=[valuation(h) for h in H],mass_rank=mass.rank(),
             signed_coefficients=coeff)
    (OUTPUT/'relaxed_geometry.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps(out,indent=2,default=str))


if __name__=='__main__':
    main()
