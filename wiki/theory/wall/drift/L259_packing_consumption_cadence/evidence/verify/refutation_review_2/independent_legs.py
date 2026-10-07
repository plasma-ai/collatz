#!/usr/bin/env python3
"""Independent legs of the second refutation review of L259.

Written by the reviewer without reuse of the author's evidence code.
The routes differ from the author's on purpose:

- constants and schedule: integer-only searches seeded from a float
  guess and then corrected by exact integer comparisons (the author
  uses doubling plus binary search over Fractions);
- the path-cap kills (ii): certified real interval arithmetic
  (mpmath.iv) on the true summands j^{-5/6} and the true e^{1/2}
  (the author uses fixed-point floor sums over integer sixth roots
  and the rational enclosure 1649/1000);
- the band tests (iii)/(iv): exact Fraction stretch sums against an
  interval budget with the true e^{1/2}, testing BOTH the
  endpoint-dropped (fire side) and the full (not-fire side)
  consumption, at every mark the schedules define, including the
  two-ahead mark M = 60 that the author's loop bound skips;
- the ledger (i): the packing product computed directly as the
  product over the C-orbit's odd steps (L63's own definition), not
  as x_p / R_p, over every odd start below 3000 and two large seeds;
- brackets, harmonic sums and the R <= 1 exhibit recomputed from
  scratch, with the digamma closed form for the odd harmonic sum.

Run from the repository root:

    uv run --no-sync python \
      wiki/theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_2/independent_legs.py

Exit 0 iff every check passes; the printed report lines are the
numeric findings quoted in report.md (a copy of one run is
output.txt beside this file). Runtime about five seconds.
"""

import sys
from fractions import Fraction
from math import log2

import mpmath
from mpmath import iv, mp

iv.prec = 200
mp.dps = 60

C_NUM, C_DEN = 4947, 1000
C = Fraction(C_NUM, C_DEN)
FAILS = []


def check(label, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        FAILS.append(label)


def demand_ok(u, target):
    """(2^u c)^6 >= target^5, exact integers."""
    return ((1 << u) * C_NUM) ** 6 >= C_DEN ** 6 * target ** 5


def min_depth(target, floor):
    """min{u >= floor : (2^u c)^6 >= target^5}, float seed + exact fix."""
    u = max(floor, int((5 / 6) * log2(target) - log2(4.947)) - 2)
    while u > floor and demand_ok(u - 1, target):
        u -= 1
    while not demand_ok(u, target):
        u += 1
    return u


def leg_schedule():
    print("leg 1: schedule constants (integer-only route)")
    big = ((1 << 30) * C_NUM) ** 6
    q = int((big / (C_DEN ** 6 * 6 ** 5)) ** 0.2)
    while C_DEN ** 6 * (6 * (q + 1)) ** 5 <= big:
        q += 1
    while C_DEN ** 6 * (6 * q) ** 5 > big:
        q -= 1
    check(f"q_0 = {q} equals the stated 78007953752", q == 78007953752)
    qs = [q * 6 ** m for m in range(62)]
    us = [min_depth(qs[m + 1], 30) for m in range(61)]
    check("u_0 = 30 (base depth already meets mark 1's demand)",
          us[0] == 30)
    # r_m = 2^{u_m} c / q_{m+1}^{5/6} in [1, 2), checked as r^6 in [1, 64)
    r6 = [Fraction(((1 << us[m]) * C_NUM) ** 6,
                   C_DEN ** 6 * qs[m + 1] ** 5) for m in range(61)]
    check("bit-rounding r_m in [1, 2) at every m <= 60",
          all(1 <= x < 64 for x in r6))
    rf = [float(x) ** (1 / 6) for x in r6]
    print(f"    r_m range over m <= 60: [{min(rf):.6f}, {max(rf):.6f}]")
    p0 = int((((1 << 30) * C_NUM) ** 6 / C_DEN ** 6) ** 0.2)
    while C_DEN ** 6 * (p0 + 1) ** 5 <= big:
        p0 += 1
    while C_DEN ** 6 * p0 ** 5 > big:
        p0 -= 1
    pks = [p0 * 10 ** k for k in range(58)]
    vs = [min_depth(pks[k + 1], 0) for k in range(57)]
    return qs, us, pks, vs


def iv_sqrt_e():
    return iv.exp(iv.mpf(1) / 2)


def leg_ledger():
    print("leg 2: ledger (i) on data, P_p from the C-orbit's odd steps")
    eh = iv_sqrt_e()
    seeds = list(range(1, 3000, 2)) + [2 ** 89 - 1, 3 ** 60 + 2]
    ident_ok = cap_ok = dwell_ok = map_ok = True
    worst = Fraction(0)
    for x0 in seeds:
        # C-orbit: record odd-step values in order, stop at 1 or 400 odd
        n, odds, Sbits, S = x0, [], [], 0
        while len(odds) < 400:
            if n % 2:
                if n == 1 and odds:
                    break
                odds.append(n)
                Sbits.append(S)
                n = 3 * n + 1
            else:
                n //= 2
                S += 1
        # Syracuse values x_j are the odd-step values; S_j halvings before
        # the j-th odd step
        if odds[-1] == 1 and len(odds) > 1:
            odds = odds[:-1]
            Sbits = Sbits[:-1]
        if len(set(odds)) != len(odds):
            map_ok = False
        P, recip = Fraction(1), Fraction(0)
        cnt = {0: 0, 1: 0, 2: 0}
        for p in range(1, len(odds) + 1):
            j = p - 1
            Rj = Fraction(3 ** j, 1 << Sbits[j])
            recip += 1 / Rj
            P *= 1 + Fraction(1, 3 * odds[j])
            for V in cnt:
                if Rj <= 6 ** V:
                    cnt[V] += 1
            if recip != 3 * x0 * (P - 1):
                ident_ok = False
            # cap P_p <= e^{1/2} p^{1/6}; certify with interval arithmetic
            rhs = eh * iv.mpf(p) ** (iv.mpf(1) / 6)
            Pv = iv.mpf(P.numerator) / P.denominator
            if not Pv.b < rhs.a:
                cap_ok = False
            if p <= 60:
                worst = max(worst, P ** 6 / p)
            for V in cnt:
                lim = 3 * x0 * 6 ** V * (rhs - 1)
                if not iv.mpf(cnt[V]) < lim.a:
                    dwell_ok = False
    check("L63 map: Syracuse values = C-orbit odd-step values, "
          "distinct before 1", map_ok)
    check("identity sum_{j<p} 1/R_j == 3 x_0 (P_p - 1) exactly, all "
          "prefixes, 1500 starts + 2 large seeds", ident_ok)
    check("cap P_p < e^{1/2} p^{1/6} certified at every prefix", cap_ok)
    check("dwell-count ledger at V = 0, 1, 2 at every prefix", dwell_ok)
    print(f"    max P_p^6/p seen (p <= 60): {float(worst):.4f} "
          f"vs e^3 = {float(mp.e ** 3):.4f}")


def leg_703():
    print("leg 2b: the 703 exhibit")
    x, S, j, rows = 703, 0, 0, []
    while x != 1:
        rows.append((j, x, Fraction(3 ** j, 1 << S)))
        y = 3 * x + 1
        e = (y & -y).bit_length() - 1
        x, S, j = y >> e, S + e, j + 1
    dwell = [(jj, xx) for jj, xx, R in rows if R <= 1]
    vals = [xx for _, xx in dwell]
    print(f"    703 ride: {len(rows)} blocks to 1; R <= 1 at j = "
          f"{[jj for jj, _ in dwell]}")
    print(f"    values {vals}, max/min = {max(vals) / min(vals):.2f}")
    check("703: R <= 1 dwell set has 12 steps, distinct, factor > 100",
          len(vals) == 12 and len(set(vals)) == 12
          and max(vals) > 100 * min(vals))


def leg_pathcap():
    print("leg 3: path-cap kills (ii), certified intervals, true e^{1/2}")
    eh = iv_sqrt_e()
    six = iv.mpf(1) / 6
    fivesix = iv.mpf(5) / 6
    for (an, ad, j0, pstar) in [(1000, 4947, 1, 2), (1000, 4947, 100, 225),
                                (9, 10, 1, 73), (9, 10, 100, 84372)]:
        A = iv.mpf(an) / ad
        S = iv.mpf(0)
        first_true = first_maybe = first_enc = None
        at_star = None
        for j in range(j0, pstar + 1):
            S += iv.exp(-fivesix * iv.log(iv.mpf(j)))
            p = j + 1
            cons = S / A
            pr = iv.mpf(p) ** six
            budget = 3 * (eh * pr - 1)
            budget_enc = 3 * (iv.mpf(1649) / 1000 * pr - 1)
            if first_maybe is None and cons.b > budget.a:
                first_maybe = p
            if first_true is None and cons.a > budget.b:
                first_true = p
            if first_enc is None and cons.a > budget_enc.b:
                first_enc = p
            if p == pstar:
                at_star = cons.a > budget_enc.b
        print(f"    A = {an}/{ad}, j_0 = {j0}: certified kill at stated "
              f"p* = {pstar}: {at_star}; first kill with true e^(1/2): "
              f"{first_true} (first possible {first_maybe}); first kill "
              f"vs the 1649/1000 budget: {first_enc}")
        check(f"(ii) A = {an}/{ad}, j_0 = {j0} contradicted at p* = "
              f"{pstar}", bool(at_star))


def band(marks, depths, mult, ahead, upto):
    """Per mark M (1..upto): (fired_lower > budget_hi, notfired_full <
    budget_lo, ratio). Reading R_j <= 2^{depth}/x_0 on (mark_m,
    mark_{m+1}], depth = depths[m + ahead]; x_0 cancels."""
    eh = iv_sqrt_e()
    out = {}
    full = Fraction(0)
    for M in range(1, upto + 1):
        d = depths[M - 1 + ahead]
        full += Fraction(mult * marks[M - 1], 1 << d)
        lower = full - Fraction(1, 1 << d)  # drop j = mark_M (j < p)
        budget = 3 * (eh * iv.mpf(marks[M]) ** (iv.mpf(1) / 6) - 1)
        lo = iv.mpf(lower.numerator) / lower.denominator
        hi = iv.mpf(full.numerator) / full.denominator
        out[M] = (lo.a > budget.b, hi.b < budget.a,
                  float(mpmath.mpf(lower.numerator) / lower.denominator
                        / budget.a))
    return out


def leg_bands(qs, us, pks, vs):
    print("leg 4: band tests (iii)/(iv), exact sums vs true e^{1/2}")
    one = band(qs, us, 5, 0, 60)
    fired = [M for M in one if one[M][0]]
    check("(iii) one-ahead: M = 1 certified not fired",
          one[1][1] and not one[1][0])
    check("(iii) one-ahead: fires at every M in [2, 60]",
          fired == list(range(2, 61)))
    print(f"    one-ahead consumption/budget at M=1,2,60: "
          f"{one[1][2]:.4f}, {one[2][2]:.4f}, {one[60][2]:.4f}")
    two = band(qs, us, 5, 1, 60)
    check("(iii) two-ahead: certified NOT fired at every M in [1, 60] "
          "(M = 60 included)", all(two[M][1] for M in two))
    print(f"    two-ahead max consumption/budget over M <= 60: "
          f"{max(v[2] for v in two.values()):.4f} (at M=60: "
          f"{two[60][2]:.4f})")
    dec = band(pks, vs, 9, 0, 56)
    kf = [k for k in dec if dec[k][0]]
    check("(iv) decade one-ahead: k = 1 not fired, fires at every k in "
          "[2, 56]", dec[1][1] and kf == list(range(2, 57)))
    dec2 = band(pks, vs, 9, 1, 56)
    check("(iv) decade two-ahead: certified not fired at every k <= 56",
          all(dec2[k][1] for k in dec2))
    # all-M analytic tail for the two-ahead reading: consumption through
    # M is <= c q_M^{1/6} g(6) 6^{-5/6} (uses only r >= 1), budget is
    # 3 e^{1/2} q_M^{1/6} - 3; margin certified at q_1 (smallest M >= 1)
    g6 = sum(iv.mpf(6) ** (-iv.mpf(i) / 6) for i in range(6))
    coef = 3 * iv_sqrt_e() - iv.mpf(C_NUM) / C_DEN * g6 / iv.mpf(6) ** (
        iv.mpf(5) / 6)
    margin = coef * iv.mpf(qs[1]) ** (iv.mpf(1) / 6)
    check("(iii) two-ahead never fires at ANY M >= 1 (analytic bound, "
          "certified coefficient)", coef.a > 0 and margin.a > 3)
    print(f"    analytic coefficient 3e^(1/2) - c g(6)/6^(5/6) = "
          f"{float(coef.a):.4f}; times q_1^(1/6) = {float(margin.a):.2f}")


def leg_cover(qs, us):
    print("leg 5: what A = 9/10 covers (the cover sentence of (ii))")
    covered_start = []
    amax = Fraction(0)
    for m in range(61):
        # level 2^{u_m} vs (9/10) j^{5/6} at the stretch start j = q_m + 1
        a6 = Fraction((1 << us[m]) ** 6, (qs[m] + 1) ** 5)
        covered_start.append(a6 <= Fraction(9, 10) ** 6)
        amax = max(amax, a6)
    print(f"    rounded level covered by (9/10) j^(5/6) at stretch start: "
          f"{sum(covered_start)} of 61 marks")
    print(f"    sup_m 2^(u_m)/q_m^(5/6) = {float(amax) ** (1 / 6):.4f} "
          f"vs floor threshold 2000/1649 = {2000 / 1649:.4f}")
    lvl = mpmath.mpf(6) ** (mpmath.mpf(5) / 6) / mpmath.mpf(4.947)
    print(f"    unrounded one-ahead coefficient 6^(5/6)/c = {lvl}")
    check("unrounded coefficient 6^(5/6)/c < 9/10",
          lvl < mpmath.mpf(9) / 10
          and 6 ** 5 * 1000 ** 6 * 10 ** 6 < 4947 ** 6 * 9 ** 6)


def leg_brackets():
    print("leg 6: brackets and identities")
    check("2000 * 4947 == 6 * 1000 * 1649 and 4947 == 3 * 1649",
          2000 * 4947 == 6 * 1000 * 1649 and 4947 == 3 * 1649)
    lo6 = [74, 55, 40, 30, 22]
    hi10 = [69, 47, 32, 22, 15]
    t6 = [mp.mpf(6) ** (-mp.mpf(i) / 6) for i in range(1, 6)]
    t10 = [mp.mpf(10) ** (-mp.mpf(i) / 6) for i in range(1, 6)]
    check("6^{-i/6} > (74, 55, 40, 30, 22)/100 (high precision and "
          "integer form a^6 6^i < 100^6)",
          all(t6[i] > mp.mpf(lo6[i]) / 100 for i in range(5))
          and all(lo6[i] ** 6 * 6 ** (i + 1) < 100 ** 6
                  for i in range(5)) and sum(lo6) > 200)
    check("10^{-i/6} < (69, 47, 32, 22, 15)/100 (high precision and "
          "integer form a^6 10^i > 100^6)",
          all(t10[i] < mp.mpf(hi10[i]) / 100 for i in range(5))
          and all(hi10[i] ** 6 * 10 ** (i + 1) > 100 ** 6
                  for i in range(5)) and sum(hi10) < 200)
    g6, g10 = 1 + sum(t6), 1 + sum(t10)
    s65 = mp.mpf(6) ** (mp.mpf(5) / 6)
    print(f"    g(6) = {mp.nstr(g6, 12)}, g(10) = {mp.nstr(g10, 12)}, "
          f"6^(5/6) = {mp.nstr(s65, 12)}")
    check("g(6) > 3 > g(10) and 6^{5/6} > 4.45 > 3.26 > g(6)",
          g6 > 3 > g10 and s65 > mp.mpf("4.45") > mp.mpf("3.26") > g6
          and 445 ** 6 < 6 ** 5 * 100 ** 6)
    check("g strictly decreasing on (1, inf) (each term is)",
          all(mp.diff(lambda L: L ** (-mp.mpf(i) / 6), x) < 0
              for i in range(1, 6) for x in (mp.mpf(2), mp.mpf(50))))
    # the over-consumption factor (lambda - 1)/(lambda^{1/6} - 1)
    # = lambda^{5/6} g(lambda), checked at the two cadences
    for L in (6, 10):
        L = mp.mpf(L)
        lhs = (L - 1) / (L ** (mp.mpf(1) / 6) - 1)
        rhs = L ** (mp.mpf(5) / 6) * sum(L ** (-mp.mpf(i) / 6)
                                         for i in range(6))
        check(f"(lambda - 1)/(lambda^(1/6) - 1) = lambda^(5/6) g(lambda) "
              f"at lambda = {int(L)}", abs(lhs - rhs) < mp.mpf(10) ** -50)


def leg_values(qs, us):
    print("leg 7: division of labor (v)")
    check("10 q_m > 2^{u_m} + 1 at every m <= 60",
          all(10 * qs[m] > (1 << us[m]) + 1 for m in range(61)))
    eh = mp.exp(mp.mpf(1) / 2)
    ok = True
    for p in (10, 100, 10 ** 4, 10 ** 6):
        hodd = (mp.digamma(p + mp.mpf(1) / 2) - mp.digamma(mp.mpf(1) / 2)) / 2
        shadow = 3 * (eh * mp.mpf(p) ** (mp.mpf(1) / 6) - 1)
        if p <= 100:
            exact = sum(Fraction(1, 2 * i + 1) for i in range(p))
            ok = ok and abs(mp.mpf(exact.numerator) / exact.denominator
                            - hodd) < mp.mpf(10) ** -40
        print(f"    p = {p}: H_odd = {mp.nstr(hodd, 10)}, shadow = "
              f"{mp.nstr(shadow, 10)}")
        ok = ok and hodd < shadow - 1
    check("odd harmonic sum below the shadow 3(e^{1/2} p^{1/6} - 1) at "
          "p in {10, 100, 10^4, 10^6} (margin > 1)", ok)
    check("1648^2 = 2715904 < 2718281 < 10^6 e",
          1648 ** 2 == 2715904 < 2718281 < mp.e * 10 ** 6)


def main():
    qs, us, pks, vs = leg_schedule()
    leg_ledger()
    leg_703()
    leg_pathcap()
    leg_bands(qs, us, pks, vs)
    leg_cover(qs, us)
    leg_brackets()
    leg_values(qs, us)
    print("ALL CHECKS PASS" if not FAILS else f"FAILURES: {FAILS}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
