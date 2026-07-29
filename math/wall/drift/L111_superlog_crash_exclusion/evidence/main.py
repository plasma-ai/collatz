#!/usr/bin/env python3
"""Evidence for L111 (super-logarithmic crash exclusion).

What this checks
----------------
The claim's displays are rearrangements of the L63 display plus
one-line calculus; what carries computational content is checked
here in certified exact-rational form, and what is calculus is
named as such.

1. Floor in p, certified form on data: the display
   D_p >= -(log n_0 + 1/2 + (1/6) log p)/log 6 (k_p >= 1) is
   equivalent to 3^{6 k_p} * e^3 * p * n_0^6 >= 2^{6 e_p}; on data
   it is implied by the exact integer/Fraction comparison
   3^{6 k_p} * LB * p * n_0^6 >= 2^{6 e_p} with LB = 20 a certified
   rational lower bound of e^3. Checked at every cut with k_p >= 1
   of long verified-distinct charter rides (27, 703; full mode adds
   871, 63728127). The k_p = 0 branch (D_p >= -(log n_0)/log 6,
   i.e. n_0 >= 2^{e_p}) is exercised on the pure-halving cuts of
   the ride of 64.
2. The LB certificate: 20 < e^3, via the cube of the exact rational
   partial sum sum_{i<=12} 1/i! (a strict lower bound of e, all
   omitted terms positive).
3. The insertion step k_p <= p at every cut (the one new
   monotonicity fact (i) consumes beyond the L63 display).
4. Teeth probe: the certified display is falsifiable -- manufactured
   non-orbit data (k = 0, e = 18, n_0 = 1, p = 3) violates it, so
   leg 1 is not a tautology of the formula.

NOT machine-checked (calculus with no computational content, per
the proof): the liminf in (ii), the rational-pivot contradiction
argument, and the (iii) limit examples. The L63 display this page
rearranges carries its own machine evidence on the L63 page.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.1 s (default = full; the cost is the
big-integer comparison along the 63728127 ride).
"""

import sys
from fractions import Fraction
from math import factorial

from tools import Checker, evidence_parser

LB_E3 = 20  # certified below: 20 < e^3


def ride(n0, steps):
    """Charter ride: at every cut p return (p, k_p, e_p, n_p, odd
    values so far)."""
    out = []
    n, k, e, odds = n0, 0, 0, []
    for p in range(steps + 1):
        out.append((p, k, e, n, tuple(odds)))
        if n % 2 == 0:
            n, e = n // 2, e + 1
        else:
            odds.append(n)
            n, k = 3 * n + 1, k + 1
    return out


def floor_in_p_certified(n0, cut):
    """Certified sufficient form of display (i) at one cut."""
    p, k, e, _n, _odds = cut
    if k >= 1:
        return 3 ** (6 * k) * LB_E3 * p * n0 ** 6 >= 2 ** (6 * e)
    return n0 >= 2 ** e  # the k_p = 0 branch, stronger and p-free


def main():
    args = evidence_parser("Verify L111 (super-logarithmic crash "
                           "exclusion): the floor-in-p display in certified "
                           "exact-rational form on long rides, its e^3 "
                           "lower-bound certificate, the k_p <= p insertion "
                           "step, and a teeth probe.").parse_args()
    checker = Checker()

    # leg 2 first: the certificate the leg-1 form consumes
    e_lower = sum(Fraction(1, factorial(i)) for i in range(13))
    checker.check("certificate LB = 20 < e^3 (exact series cube)",
                  Fraction(LB_E3) < e_lower ** 3)

    # legs 1 + 3: the certified display and the insertion step
    # 64 exercises the k_p = 0 branch (six pure-halving cuts)
    rides = [(27, 111), (703, 170), (64, 6)]
    if not args.quick:
        rides += [(871, 178), (63728127, 300)]
    for n0, steps in rides:
        data = ride(n0, steps)
        odds_final = data[-1][4]
        checker.check(
            f"sampled prefix of {n0} has distinct odd values",
            len(set(odds_final)) == len(odds_final))
        checker.check(
            f"(i) certified floor in p at every cut, n0={n0}",
            all(floor_in_p_certified(n0, c) for c in data if c[0] >= 1))
        checker.check(
            f"insertion step k_p <= p at every cut, n0={n0}",
            all(c[1] <= c[0] for c in data))

    # leg 4: teeth probes on manufactured non-orbit data, one per branch
    checker.check(
        "teeth probe: manufactured (k=0, e=18, n0=1, p=3) violates the "
        "certified display",
        not floor_in_p_certified(1, (3, 0, 18, 0, ())))
    checker.check(
        "teeth probe: manufactured (k=1, e=3, n0=1, p=1) violates the "
        "certified display on the k >= 1 branch",
        not floor_in_p_certified(1, (1, 1, 3, 0, ())))

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
