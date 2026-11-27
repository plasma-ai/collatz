"""First test of a fixed-correction/period bound on the full D-part.

Proposed test: gcd(D,C_2)/g divides ell*abs(C(3)*C(-3)), where C is
the explicit 17-row correction. This is NOT assumed true by any proof.
"""
from pathlib import Path
from math import gcd
from itertools import combinations
import json
import sys
import time
from flint import fmpz_poly

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from lane_carries import A,evolve,require


def main():
    start=time.monotonic()
    X=fmpz_poly([0,1]);Z=X**17;B=2**27;AA=3**17
    eps=A.balanced(17,27);T=A.ALGEBRA.prefixes(eps)
    _,_,hb=evolve(161,[2]*17,eps,True)
    Pb=A.polynomial([1]*17,eps);Hb=A.polynomial(hb,eps)
    C=2*Pb-Hb
    constant=abs(int(C(3))*int(C(-3)))
    ci=2**T[1]*X**15;cj=2**T[15]*X
    G3=Z**2+B*Z+B**2
    rows=[]
    failed=None
    for q in (5,7,11,13,17):
        k=51*q
        D=B**(3*q)-AA**(3*q)
        S=(B**3-AA**3)*(B**q-AA**q)//(B-AA)
        H3=D//S
        Fp=X**(k+1)-3*B**(3*q)
        Gq=sum((B**j*Z**(q-1-j) for j in range(q)),fmpz_poly())
        marks=list(combinations(range(q),2)) if q<=7 else [(0,1),(0,2),(0,q//2),(q//3,2*q//3),(q-2,q-1)]
        for a,b in marks:
            Vq=B**a*Z**(q-1-a)+B**b*Z**(q-1-b)
            R0=(Pb*G3+ci*B**2)*Gq+cj*Vq*G3
            R1=(Hb*G3+2*ci*B**2)*Gq+2*cj*Vq*G3
            t0=int(Fp.resultant(R0));t1=int(Fp.resultant(R1))
            residual=A.core(gcd(t0,t1))
            content=gcd(S,int(R0(3)))
            require(residual%content==0,'residual true content retained')
            ratio=gcd(S,residual)//content
            absent=ratio//gcd(ratio,q*constant)
            row=dict(q=q,marks=[a,b],D_part_surplus=ratio,residual_core_bits=residual.bit_length(),
                     true_residual=content,missing_from_proposed_bound=absent,
                     C2_strict=residual<S)
            rows.append(row)
            if absent>1:
                failed=row
                break
        if failed:
            break
    result=dict(proposed_constant=constant,checked=len(rows),refutation=failed,rows=rows,
                elapsed=time.monotonic()-start)
    (OUT/'cofactor_probe.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)

    return result


if __name__=='__main__':
    main()
