#!/usr/bin/env python3
"""Independent exact-arithmetic verification harness for the L534 row.

Verify vehicle `verify_l534`, frozen pin ad19553d879e3e6fa09c922a75dd2da959ef9a69.
Standard library only (integers and fractions.Fraction) -- no `tools` import,
no code or algorithmic primitive shared with the author's evidence leg
(`evidence/main.py` at the pin): ceilings here go through divmod, L*(j) is
re-derived from the E_min definition by minimal-L search instead of the ceil
formula, the hover constant is certified by a closed-form residue-class
summation the author's leg never performs, and the p-series certificates
telescope instead of using the author's partial-sum-plus-integral-tail route.

Domain (printed at runtime): quick mode scans j (and k) up to 400 with
partial-sum depth J=60; full mode scans to 3000 (k to 5000) with J=120.  The
slope grid is a fixed list of rationals in (0,2/3) including near-boundary
slopes, plus negative controls OUTSIDE the claimed range that must fail.

Legs, each with the input that would make it fail (also printed):

A. Hover constant: sum_{j>=2} L*(j)^2 2^{-j} == 787/98 < 9, by (i) exact
   closed-form residue-mod-3 summation and (ii) an exact partial sum with a
   certified geometric tail bracket.  Fails if the true sum differs from
   787/98 in any digit (e.g. if the claim had said 786/98), or if L*(5) were
   4 rather than 5.
B. L*(j) from its definition: minimal-L search over E_min(L)=(L-1)+floor((L-1)/2)
   agrees with ceil(2(j+1)/3)+1 for every scanned j, and E_min is strictly
   increasing (so the minimum exists and the formula's monotone-threshold
   argument is sound).  Fails at any j where search and formula disagree.
C. Partition well-formedness, every fixed slope: for every grid slope
   a=p/q in (0,2/3) and every scanned j>=2, 2 <= L_0(j) <= L*(j)-1, so
   short/mid/hover is a disjoint complete partition of the j-runs; the all-j
   certificate 3pj < 2q(j+1) reduces to the positive-coefficient integer form
   (2q-3p)j + 2q >= j + 2q > 0; the short-channel weight obeys
   L_0(j)-1 <= aj+2 exactly.  NEGATIVE CONTROL: a=3/4 (outside the claimed
   open interval) must break the band -- the harness locates the first j
   where L_0(j) >= L*(j) and fails if none exists below the scan bound.
   Fails on any in-range (a, j) with L_0(j) >= L*(j) or L_0(j)-1 > aj+2.
D. Contrapositive arithmetic: L*(j)-1 <= j for all scanned j>=2, split as
   the explicit cases j in {2,3} plus the integer certificate
   3(L*(j)-1) <= 2j+4 <= 3j for j>=4, riding the integer fact
   3*ceil(n/3) <= n+2 (checked for all scanned n).  NEGATIVE CONTROL: j=1
   must violate the cap.  Fails at any j>=2 with L*(j)-1 > j.
E. Closing-cap p-series certificates, telescoping route: for eps=1,
   1/k^2 <= 1/(k-1) - 1/k exactly; for eps=2, 1/k^3 <= (1/(k-1)^2 - 1/k^2)/2
   exactly; for eps=1/2, the radical-free reduction
   1/k^(3/2) <= 2(1/sqrt(k-1) - 1/sqrt(k))  <==>  2s^2 >= st + t^2
   (s=sqrt(k), t=sqrt(k-1))  <==  (k+1)^2 > k^2 - k, an integer inequality
   checked for every scanned k, spot-confirmed against certified integer-sqrt
   brackets that RAISE if inconclusive at the stated precision.  Also checks
   the exact term algebra j * (2^j/(j^2 W)) * 2^(-j) == 1/(j W).  Fails if
   any telescoping inequality fails at any k (as it would at eps=0, where the
   harmonic series diverges -- the eps=0 control below must fail).
F. Capacity-fence identity and divergence: the integer-cleared identity
   (j+6)(2^j+24) == j 2^j + 6 2^j + 24j + 144 at every scanned j (this is
   (j/3+2)(1/6+4/2^j) == j/18+1/3+(4j/3+8)2^{-j} times 18*2^j), the envelope
   >= j/18 exactly, and an explicit divergence witness N with
   sum_{j=2..N} j/18 >= 10^6 computed in exact rationals.  NEGATIVE CONTROL:
   the identity perturbed by +1 (144 -> 145) must fail.  Fails at any j
   where the cleared identity misses by any integer.

Exit status: 0 iff every leg passes (negative controls count as passes only
when they fail as required).  Any falsifying input exits nonzero via the
failed assertion it triggers.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from math import isqrt

HOVER_CONSTANT = Fraction(787, 98)


def ceil_div(n: int, d: int) -> int:
    """Ceiling of n/d for d > 0, via divmod (no negative-floor tricks)."""
    q, r = divmod(n, d)
    return q + (1 if r else 0)


def e_min(length: int) -> int:
    return (length - 1) + (length - 1) // 2


def lstar_from_definition(j: int) -> int:
    length = 1
    while e_min(length) < j + 1:
        length += 1
    return length


def lstar_formula(j: int) -> int:
    return ceil_div(2 * (j + 1), 3) + 1


def l0(j: int, p: int, q: int) -> int:
    return max(2, ceil_div(p * j, q))


def leg_a_hover_constant(scan_to: int, partial_depth: int) -> str:
    # (i) Closed form.  j = 3m+r, r in {2,3,4}, m >= 0 gives the exact linear
    # forms L*(3m+2)=2m+3, L*(3m+3)=2m+4, L*(3m+4)=2m+5 (verified below
    # against the definition-derived L*).  With x = 1/8,
    #   S = sum_m x^m [ (2m+3)^2/4 + (2m+4)^2/8 + (2m+5)^2/16 ],
    # and sum m^2 x^m = x(1+x)/(1-x)^3, sum m x^m = x/(1-x)^2,
    # sum x^m = 1/(1-x).
    for m in range(0, scan_to // 3):
        assert lstar_from_definition(3 * m + 2) == 2 * m + 3, m
        assert lstar_from_definition(3 * m + 3) == 2 * m + 4, m
        assert lstar_from_definition(3 * m + 4) == 2 * m + 5, m
    x = Fraction(1, 8)
    a0 = 1 / (1 - x)
    a1 = x / (1 - x) ** 2
    a2 = x * (1 + x) / (1 - x) ** 3
    coeff_m2 = Fraction(0)
    coeff_m1 = Fraction(0)
    coeff_m0 = Fraction(0)
    for beta, weight in ((3, Fraction(1, 4)), (4, Fraction(1, 8)), (5, Fraction(1, 16))):
        # (2m+beta)^2 = 4 m^2 + 4 beta m + beta^2
        coeff_m2 += 4 * weight
        coeff_m1 += 4 * beta * weight
        coeff_m0 += beta * beta * weight
    closed = coeff_m2 * a2 + coeff_m1 * a1 + coeff_m0 * a0
    assert closed == HOVER_CONSTANT, closed
    assert HOVER_CONSTANT < 9

    # (ii) Partial sum + certified geometric tail.  For the tail we use
    # 3 L*(j) <= 2j+7 (from 3*ceil(n/3) <= n+2 at n = 2j+2, checked in leg D)
    # and 2j+7 <= 3j for j >= 7, so L*(j)^2 <= j^2 beyond the partial depth;
    # the term ratio of j^2 2^{-j} is ((j+1)/j)^2/2, decreasing, so the tail
    # past J is at most (J+1)^2 2^{-(J+1)} / (1 - ((J+1)/J)^2/2).
    J = partial_depth
    assert J >= 8
    partial = sum(
        Fraction(lstar_from_definition(j) ** 2, 2**j) for j in range(2, J + 1)
    )
    ratio = Fraction((J + 1) ** 2, J**2) / 2
    assert ratio < 1
    tail = Fraction((J + 1) ** 2, 2 ** (J + 1)) / (1 - ratio)
    assert partial < HOVER_CONSTANT < partial + tail, (partial, tail)
    return (
        f"closed form == 787/98 == {float(HOVER_CONSTANT):.10f} < 9; "
        f"partial(J={J}) brackets it within tail {float(tail):.3e}"
    )


def leg_b_lstar_definition(scan_to: int) -> str:
    prev = e_min(1)
    for length in range(2, 2 * scan_to):
        cur = e_min(length)
        assert cur > prev, length
        prev = cur
    for j in range(2, scan_to + 1):
        assert lstar_from_definition(j) == lstar_formula(j), j
    return f"min-L search == ceil formula for all 2 <= j <= {scan_to}; E_min strictly increasing"


SLOPE_GRID = [(1, 10), (1, 6), (1, 3), (1, 2), (3, 5), (5, 8), (33, 50), (333, 500), (665, 999)]


def leg_c_partition(scan_to: int) -> str:
    for p, q in SLOPE_GRID:
        assert 0 < 3 * p < 2 * q, (p, q)
        # all-j certificate: 2q(j+1) - 3pj = (2q-3p)j + 2q >= j + 2q > 0
        assert 2 * q - 3 * p >= 1, (p, q)
        for j in range(2, scan_to + 1):
            band_lo = l0(j, p, q)
            band_hi = lstar_from_definition(j)
            assert 2 <= band_lo <= band_hi - 1, (p, q, j, band_lo, band_hi)
            # short-channel weight: every short dwell d <= L_0(j)-1 <= aj+2
            assert Fraction(band_lo - 1) <= Fraction(p, q) * j + 2, (p, q, j)
    # NEGATIVE CONTROL: a = 3/4 > 2/3 must break the band at some j.
    broken_at = None
    for j in range(2, 301):
        if l0(j, 3, 4) >= lstar_from_definition(j):
            broken_at = j
            break
    assert broken_at is not None, "a=3/4 failed to break the band <= 300: control is dead"
    return (
        f"partition sound on {len(SLOPE_GRID)} slopes x j <= {scan_to}; "
        f"negative control a=3/4 breaks first at j={broken_at}"
    )


def leg_d_contrapositive(scan_to: int) -> str:
    for n in range(0, 3 * scan_to):
        assert 3 * ceil_div(n, 3) <= n + 2, n
    for j in (2, 3):
        assert lstar_from_definition(j) - 1 <= j, j
    for j in range(4, scan_to + 1):
        cap = lstar_from_definition(j) - 1
        assert 3 * cap <= 2 * j + 4, j
        assert 2 * j + 4 <= 3 * j, j
        assert cap <= j, j
    # NEGATIVE CONTROL: j=1 must violate the cap (L*(1)-1 = 2 > 1).
    assert lstar_from_definition(1) - 1 > 1
    return f"L*(j)-1 <= j for all 2 <= j <= {scan_to}; control j=1 violates as required"


def sqrt_brackets(n: int, digits: int) -> tuple[Fraction, Fraction]:
    """Certified rational brackets lo <= sqrt(n) <= hi at ~digits precision.

    Raises if the bracket fails its own defining inequalities (fail-loud
    discipline: never return an uncertified enclosure).
    """
    scale = 10**digits
    root = isqrt(n * scale * scale)
    lo, hi = Fraction(root, scale), Fraction(root + 1, scale)
    if not (lo * lo <= n <= hi * hi):
        raise ArithmeticError(f"sqrt bracket failed for {n} at {digits} digits")
    return lo, hi


def leg_e_closing_cap(scan_to: int) -> str:
    # eps = 1: 1/k^2 <= 1/(k-1) - 1/k, exact.
    for k in range(2, scan_to + 1):
        assert Fraction(1, k * k) <= Fraction(1, k - 1) - Fraction(1, k), k
    # eps = 2: 1/k^3 <= (1/(k-1)^2 - 1/k^2)/2, exact.
    for k in range(2, scan_to + 1):
        assert Fraction(1, k**3) <= (Fraction(1, (k - 1) ** 2) - Fraction(1, k * k)) / 2, k
    # eps = 1/2: 1/k^(3/2) <= 2(1/sqrt(k-1) - 1/sqrt(k)).  With s = sqrt(k),
    # t = sqrt(k-1):  2(1/t - 1/s) = 2(s-t)/(st) and s-t = 1/(s+t), so the
    # inequality is 2 s^3 >= s t (s+t), i.e. 2 s^2 >= s t + t^2.  Since
    # st = sqrt(k^2-k) and t^2 = k-1, it suffices that
    # 2k >= sqrt(k^2-k) + k - 1, i.e. k+1 >= sqrt(k^2-k), i.e.
    # (k+1)^2 > k^2 - k -- an integer inequality.
    for k in range(2, scan_to + 1):
        assert (k + 1) ** 2 > k * k - k, k
    # Spot-confirm the radical algebra against certified brackets at a few k:
    # 1/k^(3/2) = 1/(k sqrt(k)) <= 1/(k*lo_s) and RHS >= 2(1/hi_t - 1/lo_s).
    for k in (2, 3, 10, 97):
        lo_s, _hi_s = sqrt_brackets(k, 30)
        _lo_t, hi_t = sqrt_brackets(k - 1, 30)
        lhs_hi = Fraction(1, k) / lo_s
        rhs_lo = 2 * (1 / hi_t - 1 / lo_s)
        assert lhs_hi <= rhs_lo, k
    # eps = 0 CONTROL: the telescoping bound must NOT exist -- partial sums of
    # 1/k grow past any fixed telescoped cap; verify they pass 2 within range.
    harmonic = Fraction(0)
    passed_two_at = None
    for k in range(1, scan_to + 1):
        harmonic += Fraction(1, k)
        if harmonic > 2:
            passed_two_at = k
            break
    assert passed_two_at is not None, "harmonic control never passed 2: widen scan"
    # exact term algebra of clause (c): j * (2^j/(j^2 W)) * 2^{-j} == 1/(j W)
    for j in (2, 5, 40):
        for w in (Fraction(3, 2), Fraction(7, 1)):
            lhs = j * (Fraction(2**j) / (j * j * w)) * Fraction(1, 2**j)
            assert lhs == 1 / (j * w), (j, w)
    return (
        f"telescoping certificates hold for eps in (1/2, 1, 2) at k <= {scan_to}; "
        f"eps=0 control diverges (passes 2 at k={passed_two_at})"
    )


def leg_f_capacity_fence(scan_to: int) -> str:
    for j in range(2, scan_to + 1):
        pow2 = 1 << j
        lhs = (j + 6) * (pow2 + 24)
        rhs = j * pow2 + 6 * pow2 + 24 * j + 144
        assert lhs == rhs, j
        envelope = (Fraction(j, 3) + 2) * (Fraction(1, 6) + Fraction(4, pow2))
        assert envelope >= Fraction(j, 18), j
    # Divergence witness: closed-form partial sum of the leading term.
    n = 6000
    partial = Fraction(n * (n + 1) // 2 - 1, 18)
    direct = sum(Fraction(j, 18) for j in range(2, n + 1))
    assert partial == direct and partial >= 10**6, partial
    # NEGATIVE CONTROL: perturbing the constant term must break the identity.
    j = 11
    assert (j + 6) * ((1 << j) + 24) != j * (1 << j) + 6 * (1 << j) + 24 * j + 145
    return (
        f"cleared identity exact for 2 <= j <= {scan_to}; divergence witness "
        f"N=6000 gives partial sum {float(partial):.1f} >= 1e6; perturbed identity fails"
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Independent exact-arithmetic verification harness for the L534 row."
    )
    parser.add_argument("--quick", action="store_true", help="reduced scan bounds, same legs")
    args = parser.parse_args()

    scan_to = 400 if args.quick else 3000
    k_to = 400 if args.quick else 5000
    depth = 60 if args.quick else 120
    print(
        f"L534 independent harness: {'quick' if args.quick else 'full'} mode; "
        f"j-scan to {scan_to}, k-scan to {k_to}, hover partial depth J={depth}; "
        f"slope grid {['%d/%d' % pq for pq in SLOPE_GRID]} plus controls a=3/4, j=1, eps=0."
    )

    legs = [
        ("A hover constant 787/98", lambda: leg_a_hover_constant(scan_to, depth)),
        ("B L* definition == formula", lambda: leg_b_lstar_definition(scan_to)),
        ("C partition + slope weights", lambda: leg_c_partition(scan_to)),
        ("D contrapositive cap L*-1 <= j", lambda: leg_d_contrapositive(scan_to)),
        ("E closing-cap telescopes", lambda: leg_e_closing_cap(k_to)),
        ("F capacity-fence identity", lambda: leg_f_capacity_fence(min(scan_to, 1200))),
    ]
    failures = 0
    for name, fn in legs:
        try:
            detail = fn()
        except (AssertionError, ArithmeticError) as error:
            failures += 1
            print(f"FAIL {name}: {error!r}")
        else:
            print(f"PASS {name}: {detail}")
    print(f"legs passed: {len(legs) - failures}/{len(legs)}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
