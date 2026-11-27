"""First tests of nonlinear scalar couplings of resonance and real height."""
from __future__ import annotations

import importlib.util
import json
import math
from fractions import Fraction
from pathlib import Path

MODULE_DIR = Path(__file__).resolve().parent
BASE = MODULE_DIR.parent / 'output'
BASE.mkdir(exist_ok=True)
spec = importlib.util.spec_from_file_location("priced", MODULE_DIR / "priced_resonance_test.py")
priced = importlib.util.module_from_spec(spec)
spec.loader.exec_module(priced)
CHECKS = 0


def check(ok: bool, label: str) -> None:
    global CHECKS
    CHECKS += 1
    if not ok:
        raise AssertionError(label)


def score(ratio: Fraction, kappa: Fraction) -> float:
    return (math.log2(ratio.numerator)-math.log2(ratio.denominator))/kappa.denominator


def soft(m: int, value: float) -> float:
    height = math.log2(m)+1
    return value/(1+value/height)**5


def quad(m: int, value: float) -> float:
    height = math.log2(m)+1
    return max(0, 3*value-2*value*value/height)


def main() -> None:
    # Exact sign of the asymptotic soft-potential jump.
    f_low = Fraction(1,4)/(1+Fraction(1,4))**5
    f_high = Fraction(3,4)/(1+Fraction(3,4))**5
    check(f_low > f_high, "soft-potential asymptotic jump has positive rational slope")
    rows = []
    d, h, pole, period = 2, 2, 4, 54
    kappa = Fraction(1,2)
    for t in (1,2,3):
        N, K = 4*period*t+1, 3*period*t
        m0, rem0 = divmod(2**N-2**K-1, 3**pole)
        m1, rem1 = divmod(2**(N-d-1)-2**(K-d-1)+1,3**h)
        check(not rem0 and not rem1 and m0%2==m1%2==1,"two-scale integer banks")
        check(3**d*m0+1 == 2**(d+1)*m1,"two-scale exact fixed-depth reset")
        v0,w0=priced.priced(m0,20,kappa)
        v1,w1=priced.priced(m1,20,kappa)
        check(v0>=priced.ratio(pole,1,K,kappa),"initial low-gap resonance")
        check(v1>=priced.ratio(h,2**(K-d-1)-1,N-d-1,kappa),"terminal high-gap resonance")
        rows.append({"family":"soft_jump","N":N,"K":K,
                     "before_witness":w0,"after_witness":w1,"a_max":20,
                     "truncated_potential_change":soft(m1,score(v1,kappa))-soft(m0,score(v0,kappa))})
    # Exact first-order derivative for the second nonlinear repair at t=3/5.
    t=Fraction(3,5)
    f=3*t-2*t*t
    derivative=3-4*t
    check(f-t*derivative == Fraction(18,25) and derivative == Fraction(3,5),
          "quadratic repair has positive coefficients on the interior-gap drift")
    d,r=2,2
    A,B=3**d,2**(d+1)
    C=[0,1,A+B,A*A+A*B+B*B]
    modulus=A**(r+1)
    period=2*3**(d*(r+1)-1)
    target=(1+C[r+1]*pow(B**r,-1,modulus))%modulus
    exponent,value=0,1
    while value!=target:
        exponent+=1
        value=2*value%modulus
        check(exponent<=period,"interior-gap residue exists")
    for scale in (1,2):
        N,K=5*period*scale+exponent,2*period*scale
        banks=[]
        for j in range(r+1):
            s=r-j
            m,rem=divmod(B**s*(2**N-2**K)-C[s+1],A**(s+1))
            check(not rem and m>0 and m%2,"interior-gap actual bank")
            banks.append(m)
        for j in range(r):
            check(A*banks[j]+1==B*banks[j+1],"interior-gap full same-integer chain")
        v0,w0=priced.priced(banks[0],12,Fraction(1))
        v1,w1=priced.priced(banks[-1],12,Fraction(1))
        c0=C[r+1]+B**r*2**K
        check(c0%3!=0,"winning offset has no hidden ternary gain")
        check(v0>=priced.ratio(d*(r+1),c0,N+(d+1)*r,Fraction(1)),"initial interior-gap pole")
        check(v1>=priced.ratio(d,2**K+1,N,Fraction(1)),"terminal interior-gap pole")
        rows.append({"family":"quadratic_interior_gap","N":N,"K":K,"resets":r,
                     "before_witness":w0,"after_witness":w1,"a_max":12,
                     "truncated_potential_change":quad(banks[-1],score(v1,Fraction(1)))-quad(banks[0],score(v0,Fraction(1)))})
    out={"checks":CHECKS,"offset_checks":priced.CHECKS,
         "soft_asymptotic_slope":str(f_low-f_high),"rows":rows,
         "scope":"Bank and valuation checks are exact. Displayed potential changes use floating logarithms of truncated exponent optima; the written asymptotic argument proves the failures."}
    (BASE/'nonlinear_resonance_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
