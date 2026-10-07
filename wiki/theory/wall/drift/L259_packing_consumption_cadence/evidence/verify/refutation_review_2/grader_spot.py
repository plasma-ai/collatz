#!/usr/bin/env python3
"""Grader's spot-check for the second refutation review of L259.

Written by the grader, sharing no code with the author's evidence
program or the reviewer's independent legs. Every comparison here is
in exact rational or integer arithmetic; the real constants enter only
through rational brackets:

- e^{1/2} through its Taylor partial sum with the exact remainder
  bound (neither the author's 1648/1000 and 1649/1000 enclosure nor
  the reviewer's interval library);
- sixth and fifth roots through integer floor and ceiling roots by
  bisection on exact integers;
- the path-cap sums of j^{-5/6} through per-term rational lower and
  upper brackets at a 10^-12 grid (the author uses ceiling sixth
  roots of j^5 only, the reviewer certified interval arithmetic).

Legs: the schedule constants by bisection; the reciprocal-R ledger (i)
through the classical closed form of an orbit prefix; the stated kill
instances of (ii) and the true first kills; the one-ahead and
two-ahead band tests of (iii) through every M <= 60 with both the
endpoint-dropped and the full consumption; the decade staircase of
(iv); the all-M two-ahead bound with rational constants; the brackets;
the counting legs of (v); the 703 exhibit.

Run from the repository root:

    uv run --no-sync python \
      wiki/theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_2/grader_spot.py

Exit 0 iff every check passes; one run's output is grader_spot.py.log
beside this file. Runtime about two seconds.
"""

import sys
from fractions import Fraction
from math import factorial

C = Fraction(4947, 1000)
FAILS = []


def check(label, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        FAILS.append(label)


def iroot(n, k):
    """floor(n^{1/k}) for an integer n >= 0, by bisection."""
    lo, hi = 0, 1
    while hi ** k <= n:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** k <= n:
            lo = mid
        else:
            hi = mid
    return lo


def root_bracket(x, k, scale):
    """Rationals lo <= x^{1/k} <= hi for a positive rational x, width
    1/scale."""
    n = x.numerator * scale ** k
    d = x.denominator
    f = iroot(n // d, k)
    lo = Fraction(f, scale)
    hi = Fraction(f + 1, scale)
    assert lo ** k <= x <= hi ** k
    return lo, hi


def sqrt_e_bracket():
    """Rationals lo < e^{1/2} < hi from the Taylor series of exp at 1/2:
    the tail after N terms is below 2 (1/2)^N / N!."""
    N = 30
    lo = sum(Fraction(1, 2 ** k * factorial(k)) for k in range(N))
    hi = lo + Fraction(2, 2 ** N * factorial(N))
    return lo, hi


EH_LO, EH_HI = sqrt_e_bracket()


def demand(u, target):
    """(2^u c)^6 >= target^5, exact."""
    return (Fraction(2 ** u) * C) ** 6 >= Fraction(target) ** 5


def leg_schedule():
    print("leg A: schedule constants by integer bisection")
    top = (Fraction(2 ** 30) * C) ** 6
    lo, hi = 1, 2
    while Fraction(6 * hi) ** 5 <= top:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if Fraction(6 * mid) ** 5 <= top:
            lo = mid
        else:
            hi = mid
    q0 = lo
    check(f"q_0 = max{{q : (2^30 c)^6 >= (6q)^5}} = {q0}, the stated 78007953752",
          q0 == 78007953752 and Fraction(6 * (q0 + 1)) ** 5 > top)
    qs = [q0 * 6 ** m for m in range(63)]
    us = []
    for m in range(62):
        u = 30
        while not demand(u, qs[m + 1]):
            u += 1
        us.append(u)
    rmin = min((Fraction(2 ** us[m]) * C) ** 6 / Fraction(qs[m + 1]) ** 5
               for m in range(62))
    rmax = max((Fraction(2 ** us[m]) * C) ** 6 / Fraction(qs[m + 1]) ** 5
               for m in range(62))
    check("r_m^6 = (2^{u_m} c)^6 / q_{m+1}^5 in [1, 64) for m <= 61",
          rmin >= 1 and rmax < 64)
    print(f"    u_0..u_3 = {us[:4]}; r range "
          f"[{float(rmin) ** (1 / 6):.6f}, {float(rmax) ** (1 / 6):.6f}]")
    top_dec = top
    lo, hi = 1, 2
    while Fraction(hi) ** 5 <= top_dec:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if Fraction(mid) ** 5 <= top_dec:
            lo = mid
        else:
            hi = mid
    p0 = lo
    ps = [p0 * 10 ** k for k in range(60)]
    vs = []
    for k in range(59):
        v = 0
        while not demand(v, ps[k + 1]):
            v += 1
        vs.append(v)
    print(f"    decade p_0 = {p0}, v_0..v_2 = {vs[:3]}")
    return qs, us, ps, vs


def syracuse_prefix(x0, p):
    xs, Ss, x, S = [], [], x0, 0
    for _ in range(p + 1):
        xs.append(x)
        Ss.append(S)
        y = 3 * x + 1
        e = 0
        while y % 2 == 0:
            y //= 2
            e += 1
        x, S = y, S + e
    return xs, Ss


def leg_ledger():
    print("leg B: ledger (i) through the closed form of an orbit prefix")
    ok_closed = ok_ident = ok_cap = ok_dwell = True
    seeds = [3, 7, 27, 97, 703, 871, 6171, 77031, 2 ** 61 - 1,
             2 ** 180 * 5 - 1, 3 ** 50 + 2]
    cap_count = 0
    for x0 in seeds:
        p_max = 90
        xs, Ss = syracuse_prefix(x0, p_max)
        for p in range(1, p_max + 1):
            # classical closed form: 2^{S_p} x_p = 3^p x_0 +
            # sum_{j<p} 3^{p-1-j} 2^{S_j}
            num = 3 ** p * x0 + sum(3 ** (p - 1 - j) * 2 ** Ss[j]
                                    for j in range(p))
            if num != 2 ** Ss[p] * xs[p]:
                ok_closed = False
            recip = sum(Fraction(2 ** Ss[j], 3 ** j) for j in range(p))
            y_p = Fraction(xs[p] * 2 ** Ss[p], 3 ** p)
            if recip != 3 * (y_p - x0):
                ok_ident = False
            if len(set(xs[:p])) == p:
                # cap P_p <= e^{1/2} p^{1/6}, as P_p^6 <= EH_LO^6 p
                P = y_p / x0
                cap_count += 1
                if not P ** 6 <= EH_LO ** 6 * p:
                    ok_cap = False
                for V in (0, 1, 2):
                    cnt = sum(1 for j in range(p)
                              if Fraction(3 ** j, 2 ** Ss[j]) <= 6 ** V)
                    # cnt <= 3 x_0 6^V (e^{1/2} p^{1/6} - 1), with the
                    # lower e^{1/2} and the lower sixth root
                    r_lo, _ = root_bracket(Fraction(p), 6, 10 ** 9)
                    if not cnt <= 3 * x0 * 6 ** V * (EH_LO * r_lo - 1):
                        ok_dwell = False
    check("2^{S_p} x_p = 3^p x_0 + sum 3^{p-1-j} 2^{S_j} on 11 seeds, "
          "p <= 90", ok_closed)
    check("sum_{j<p} 1/R_j == 3 (y_p - x_0) exactly", ok_ident)
    check(f"cap P_p <= e^{{1/2}} p^{{1/6}} at {cap_count} distinct-value "
          "prefixes", ok_cap)
    check("dwell-count ledger at V = 0, 1, 2 on the same prefixes",
          ok_dwell)


def pathcap_sum_brackets(j0, p_end, scale=10 ** 12):
    """Yield (p, lo, hi): rational brackets of sum_{j0 <= j < p}
    j^{-5/6}, p = j0 + 1 .. p_end."""
    lo = hi = Fraction(0)
    for j in range(j0, p_end):
        # j^{-5/6} = (1/j^5)^{1/6}
        a, b = root_bracket(Fraction(1, j ** 5), 6, scale)
        lo += a
        hi += b
        yield j + 1, lo, hi


def leg_pathcap():
    print("leg C: path-cap kills (ii), rational brackets throughout")
    for A, j0, pstar in [(Fraction(1000, 4947), 1, 2),
                         (Fraction(1000, 4947), 100, 225),
                         (Fraction(9, 10), 1, 73),
                         (Fraction(9, 10), 100, 84372)]:
        first = None
        at_star = False
        for p, lo, hi in pathcap_sum_brackets(j0, pstar):
            _, r_hi = root_bracket(Fraction(p), 6, 10 ** 12)
            budget_hi = 3 * (EH_HI * r_hi - 1)
            kill = lo / A > budget_hi
            if kill and first is None:
                first = p
            if p == pstar:
                at_star = kill
        print(f"    A = {A}, j_0 = {j0}: kill at stated p* = {pstar}: "
              f"{at_star}; first certified kill {first}")
        check(f"(ii) A = {A}, j_0 = {j0} contradicted at p* = {pstar}",
              at_star)
    check("threshold identity 2000 * 4947 = 6 * 1000 * 1649 and "
          "2000/1649 < 2 e^{-1/2} (the direction that makes every "
          "A < 2000/1649 die)",
          2000 * 4947 == 6 * 1000 * 1649
          and Fraction(2000, 1649) * EH_HI < 2)


def band(marks, depths, spacing, ahead, upto):
    """Per M: (fires, not_fired_full, ratio). fires: endpoint-dropped
    consumption > upper budget; not_fired_full: full consumption <
    lower budget. Reading R_j <= 2^{depth}/x_0 on (mark_m, mark_{m+1}]."""
    out = {}
    full = Fraction(0)
    for M in range(1, upto + 1):
        d = depths[M - 1 + ahead]
        full += Fraction((spacing - 1) * marks[M - 1], 2 ** d)
        dropped = full - Fraction(1, 2 ** d)
        r_lo, r_hi = root_bracket(Fraction(marks[M]), 6, 10 ** 9)
        b_lo = 3 * (EH_LO * r_lo - 1)
        b_hi = 3 * (EH_HI * r_hi - 1)
        out[M] = (dropped > b_hi, full < b_lo, float(dropped / b_lo))
    return out


def leg_bands(qs, us, ps, vs):
    print("leg D: band tests (iii) and (iv), exact stretch sums")
    one = band(qs, us, 6, 0, 60)
    check("(iii) one-ahead: M = 1 not fired (full consumption below the "
          "lower budget)", one[1][1])
    check("(iii) one-ahead: fires at every M in [2, 60], so M* = 2",
          all(one[M][0] for M in range(2, 61)) and not one[1][0])
    print(f"    one-ahead ratio at M = 1, 2, 60: {one[1][2]:.4f}, "
          f"{one[2][2]:.4f}, {one[60][2]:.4f}")
    two = band(qs, us, 6, 1, 60)
    check("(iii) two-ahead: full consumption below the lower budget at "
          "every M in [1, 60]", all(two[M][1] for M in two))
    print(f"    two-ahead max ratio over M <= 60: "
          f"{max(v[2] for v in two.values()):.4f}")
    dec = band(ps, vs, 10, 0, 56)
    check("(iv) decade one-ahead: k = 1 not fired, fires at k = 2 "
          "(K* = 2) and every k in [2, 56]",
          dec[1][1] and all(dec[k][0] for k in range(2, 57)))
    dec2 = band(ps, vs, 10, 1, 56)
    check("(iv) decade two-ahead: not fired at every k <= 56",
          all(dec2[k][1] for k in dec2))
    # all-M two-ahead bound: consumption through M is at most
    # c q_M^{1/6} sum_{i=0..5} 6^{-(i+5)/6}; budget >= 3 EH_LO q_M^{1/6}
    # - 3; certify the coefficient gap and the margin at q_1
    s_hi = sum(root_bracket(Fraction(1, 6 ** (i + 5)), 6, 10 ** 12)[1]
               for i in range(6))
    coef = 3 * EH_LO - C * s_hi
    q1_lo, _ = root_bracket(Fraction(qs[1]), 6, 10 ** 6)
    check("(iii) two-ahead never fires at any M >= 1: coefficient "
          f"3 e^{{1/2}} - c g(6) 6^{{-5/6}} >= {float(coef):.5f} > 0 and "
          f"margin at q_1 >= {float(coef * q1_lo):.2f} > 3",
          coef > 0 and coef * q1_lo > 3)


def leg_brackets():
    print("leg E: certificates and brackets as integer comparisons")
    check("cover certificate 6^5 1000^6 10^6 < 4947^6 9^6",
          6 ** 5 * 1000 ** 6 * 10 ** 6 < 4947 ** 6 * 9 ** 6)
    lo6 = [74, 55, 40, 30, 22]
    hi10 = [69, 47, 32, 22, 15]
    check("6^{-i/6} > lo6[i]/100: (lo6[i])^6 6^i < 100^6, i = 1..5; "
          "sum 221 > 200", all(lo6[i - 1] ** 6 * 6 ** i < 100 ** 6
                               for i in range(1, 6)) and sum(lo6) > 200)
    check("10^{-i/6} < hi10[i]/100: (hi10[i])^6 10^i > 100^6, i = 1..5; "
          "sum 185 < 200", all(hi10[i - 1] ** 6 * 10 ** i > 100 ** 6
                               for i in range(1, 6)) and sum(hi10) < 200)
    up6 = [75, 56, 41, 31, 23]
    check("upper brackets 6^{-i/6} < (75, 56, 41, 31, 23)/100, so "
          "g(6) < 3.26 as 100 + 226 = 326",
          all(up6[i - 1] ** 6 * 6 ** i > 100 ** 6 for i in range(1, 6))
          and 100 + sum(up6) == 326)
    check("6^{5/6} > 445/100: 445^6 < 6^5 100^6",
          445 ** 6 < 6 ** 5 * 100 ** 6)
    check("(s^6 - 1) = (s - 1)(s^5 + ... + 1) as integer polynomials",
          all(s ** 6 - 1 == (s - 1) * sum(s ** i for i in range(6))
              for s in range(-5, 6)))


def leg_counting(qs, us):
    print("leg F: division of labor (v)")
    check("10 q_m > 2^{u_m} + 1 at every m <= 60",
          all(10 * qs[m] > 2 ** us[m] + 1 for m in range(61)))
    ok = True
    for p in (10, 100, 10 ** 4):
        h = sum(Fraction(1, 2 * i + 1) for i in range(p))
        r_lo, _ = root_bracket(Fraction(p), 6, 10 ** 9)
        ok = ok and h < 3 * (EH_LO * r_lo - 1)
    # p = 10^6: H_odd <= 1 + (1/2) ln(2p - 1) < 1 + 15/2, since
    # e^15 > 2 * 10^6 (e > 2.7 and 2.7^15 > 2 * 10^6); p^{1/6} = 10
    ok = ok and Fraction(27, 10) ** 15 > 2 * 10 ** 6
    ok = ok and 1 + Fraction(15, 2) < 3 * (EH_LO * 10 - 1)
    check("odd harmonic sum below 3 (e^{1/2} p^{1/6} - 1) at p in "
          "{10, 100, 10^4, 10^6}", ok)
    xs, Ss = syracuse_prefix(703, 61)
    dwell = [xs[j] for j in range(62) if 3 ** j <= 2 ** Ss[j]]
    print(f"    703: x_61 = {xs[61]}, next = {syracuse_prefix(703, 62)[0][62]}; "
          f"R <= 1 values {dwell}")
    check("703 exhibit: 12 steps with R <= 1 before 1, distinct, "
          "max/min > 100", len(dwell) == 12 and len(set(dwell)) == 12
          and max(dwell) > 100 * min(dwell))


def main():
    print(f"e^(1/2) bracket width {float(EH_HI - EH_LO):.2e}; "
          f"1648/1000 < lo: {Fraction(1648, 1000) < EH_LO}, "
          f"hi < 1649/1000: {EH_HI < Fraction(1649, 1000)}")
    qs, us, ps, vs = leg_schedule()
    leg_ledger()
    leg_pathcap()
    leg_bands(qs, us, ps, vs)
    leg_brackets()
    leg_counting(qs, us)
    print("ALL CHECKS PASS" if not FAILS else f"FAILURES: {FAILS}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
