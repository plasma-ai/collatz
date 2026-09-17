#!/usr/bin/env python3
"""Author derivation — the defect staircase's ZERO ROW, proved for every rung.

THEOREM.  Let (p, q) be a supercritical convergent of L3 = log2 3 (3^q > 2^p),
let W be the canonical mechanical word W(n) = e(n+1) - e(n) with
e(n) = max{a : 3^a <= 2^n} = floor(n*alpha), alpha = 1/L3, and let the profile be
the lower Christoffel word of slope beta = q/p.  Then, minimized over ALL p
phases, the prefix defect count is zero exactly for L <= p - 1:

    d_min(L) = 0  <=>  L <= p - 1,      and phase 0 is optimal.

PROOF.  The profile's periodic extension at phase j is the mechanical word of
slope beta with intercept rho = {j*beta} (beta = q/p has period p and
gcd(q,p) = 1, so the p phases realize exactly the intercepts j/p).  Summing
letters, agreement of W and s_{beta,rho} on [0, L) is equivalent to equality of
every prefix count:

    for all m in [1, L]:   floor(m*alpha) = floor(m*beta + rho)   (rho in [0,1))

Since m*beta + rho >= m*alpha (beta > alpha because p/q < L3, and rho >= 0), the
right side is >= the left, so the condition is m*beta + rho < floor(m*alpha) + 1.
That is weakest at rho = 0, so PHASE 0 IS OPTIMAL, and for rho = 0 the condition
reads floor(m*alpha) = floor(m*beta) for all m <= L (m*beta is never an integer
for 0 < m < p).  Finally:

  * for m < p:  suppose floor(m*beta) > floor(m*alpha).  Then some integer N has
    m*alpha < N <= m*beta, i.e. p/q <= m/N < L3.  Equality m/N = p/q is
    impossible (gcd(p,q) = 1 would force m >= p), so m/N approximates L3 from
    below strictly better than the convergent p/q does; by the best-approximation
    theorem for continued fractions its denominator satisfies N >= q_(k+1) = q'.
    But N <= m*beta < p*beta = q < q', a contradiction.  Hence
    floor(m*beta) = floor(m*alpha) for every m < p;
  * at m = p:  p*beta = q exactly, while p*alpha = p/L3 = q - (q*L3 - p)/L3 < q,
    so floor(p*alpha) = q - 1 != q = floor(p*beta).  The agreement breaks at
    m = p, for EVERY intercept rho >= 0 (raising rho only makes it break sooner).

Hence the zero-defect prefix length is exactly p - 1, and the 1-plateau starts
at L = p.  []

This is the first row of the staircase, and it holds at every supercritical rung
with no computation.  The measured rung matches: p - 1 = 50507, phase 0.

The script below checks the theorem's two bullets exactly (integers only) at all
five supercritical rungs of L261's certified ladder plus the new rung, and prints
the exact quantities that govern the SECOND row (the 1-plateau end
L* = p + p' - 1), which this pass does NOT prove -- see the record.
"""

from __future__ import annotations

import sys
from fractions import Fraction

L3_LO = Fraction(50508, 31867)          # certified: 3^31867 > 2^50508
L3_HI = Fraction(301994, 190537)        # certified: 3^190537 < 2^301994
RUNGS = [(3, 2), (19, 12), (84, 53), (1054, 665), (50508, 31867)]
NEXT_NUMERATOR = {3: 8, 19: 65, 84: 485, 1054: 24727, 50508: 125743}


def e_exact(n: int) -> int:
    """floor(n/L3) = max{a : 3^a <= 2^n}, by the certified bracket + exact test."""
    hi = n * L3_LO.denominator // L3_LO.numerator      # >= e(n)
    lo = n * L3_HI.denominator // L3_HI.numerator      # <= e(n)
    if hi == lo:
        return hi
    assert hi - lo == 1, (n, lo, hi)
    return hi if 3 ** hi <= 1 << n else lo


def main() -> int:
    for p, q in RUNGS:
        # bullet 1: floor(m*alpha) == floor(m*beta) for every m <= p-1
        bad = [m for m in range(1, p) if e_exact(m) != m * q // p]
        # bullet 2: the break at m = p
        break_ok = e_exact(p) == q - 1 and p * q // p == q
        print(f"rung (p,q)=({p},{q}): zero-defect prefix length p-1 = {p - 1}; "
              f"agreement violations below p: {len(bad)}; "
              f"breaks at m=p as predicted: {break_ok}")
        assert not bad and break_ok

        # exact governing quantities for the SECOND row (not proved here)
        p_next = NEXT_NUMERATOR[p]
        d_lo, d_hi = q * L3_LO - p, q * L3_HI - p        # delta = q*L3 - p
        gam_lo = d_lo / (p * L3_HI)                      # gamma = delta/(p*L3)
        gam_hi = d_hi / (p * L3_LO)
        print(f"   delta in ({float(d_lo):.3e}, {float(d_hi):.3e}); "
              f"gamma in ({float(gam_lo):.3e}, {float(gam_hi):.3e}); "
              f"(p+p')*gamma in ({float((p + p_next) * gam_lo):.3e}, "
              f"{float((p + p_next) * gam_hi):.3e}); "
              f"predicted 1-plateau end p+p'-1 = {p + p_next - 1}")
    print("ZERO ROW PROVED AND CHECKED at all five certified rungs + the new one")
    return 0


if __name__ == "__main__":
    sys.exit(main())
