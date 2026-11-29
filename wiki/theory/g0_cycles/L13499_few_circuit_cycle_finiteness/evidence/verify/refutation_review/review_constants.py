#!/usr/bin/env python3
"""Reviewer leg 4: the constants and the algebra of Sections 4 and 5, in rationals.

Certified rational brackets, no floats:
  ln 2 in [S_N, S_N + 1/((N + 1) 2^N)], S_N = sum_{k<=N} 1/(k 2^k);
  e^(7/2) >= the Taylor partial sum to degree 40 (all terms positive).
Then every numeric step the proof prints is checked as an exact inequality.
"""

import sys
from fractions import Fraction as F
from math import factorial


def ln2_bracket(n: int = 60) -> tuple[F, F]:
    """Return rationals lo <= ln 2 <= hi."""
    s = sum(F(1, k * 2**k) for k in range(1, n + 1))
    return s, s + F(1, (n + 1) * 2**n)


def exp_lower(x: F, n: int = 40) -> F:
    """Return a rational lower bound for e^x, x > 0."""
    return sum(x**k / factorial(k) for k in range(n + 1))


def main() -> int:
    checks = []
    lo2, hi2 = ln2_bracket()
    checks.append(("ln 2 bracket width < 1e-18", hi2 - lo2 < F(1, 10**18)))
    # b = log2 3 - 1 < 3/5 from 3^5 < 2^8
    checks.append(("3^5 < 2^8, so log2 3 < 8/5 and b < 3/5", 3**5 < 2**8))
    # (L): multiplying n/K - log2 3 > 1/(360 K^(143/10)) by K, then dividing by
    # K / (3 x_min ln 2), uses these two exact rational facts
    checks.append(("143/10 - 1 = 133/10", F(143, 10) - 1 == F(133, 10)))
    checks.append(("360 / 3 = 120", F(360, 3) == 120))
    # 120/ln 2 + 1 < 175  <=  120 < 174 ln 2
    checks.append(("120/ln 2 + 1 < 175", 120 < 174 * lo2))
    checks.append(("log2 175 < 77/10: 175^10 < 2^77", 175**10 < 2**77))
    checks.append(("143/10 + 77/10 = 22", F(143, 10) + F(77, 10) == 22))
    # ln(22/ln 2) < 7/2  <=  22 < ln 2 * e^(7/2)
    checks.append(("ln(22/ln 2) < 7/2", 22 < lo2 * exp_lower(F(7, 2))))
    checks.append(("ln 2 - 1 < 0 (max of ln u - u/2 is at u = 2)", hi2 < 1))
    # eps algebra of Section 4, as polynomial identities checked on a 3 x 3 grid
    # (after clearing the denominator 2 + (2+b) lam both sides have degree <= 2
    # in each of b and lam, so agreement on the grid is agreement everywhere)
    ok = True
    for b in (F(0), F(1, 3), F(3, 5)):
        for lam in (F(1), F(2), F(7, 3)):
            den = 2 + (2 + b) * lam
            eps = (lam - 1) / den
            ok &= (1 - (2 + b) * eps) * den == 4 + b
            ok &= (1 + 2 * eps) * den == lam * (1 - (2 + b) * eps) * den
    checks.append(("eps = (lam-1)/(2+(2+b)lam): 1-(2+b)eps = (4+b)/den, 1+2eps = lam(1-(2+b)eps)", ok))
    bad = 0
    for name, good in checks:
        bad += not good
        print(f"  [{'ok' if good else 'FAIL'}] {name}")
    print(f"ln 2 in [{float(lo2):.18f}, {float(hi2):.18f}],"
          f" 120/ln 2 + 1 <= {float(120 / lo2 + 1):.4f},"
          f" 22/ln 2 <= {float(22 / lo2):.4f} < e^3.5 >= {float(exp_lower(F(7, 2))):.4f}")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
