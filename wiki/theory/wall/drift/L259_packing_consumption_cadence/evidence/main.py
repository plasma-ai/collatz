#!/usr/bin/env python3
"""Evidence for L259 (packing consumption at the corrected cadence).

What this checks
----------------
Self-contained exact verification of every load-bearing numeric in
the claim. The schedule and the decade staircase are re-derived from
their defining searches; the e-enclosures are certified from the
exact series before use.

0. Constants: q_0 = max{q : (2^30 c)^6 >= (6q)^5} = 78007953752
   exactly (c = 4947/1000); the e-enclosures 2718281/10^6 < e <
   2719201/10^6 = (1649/1000)^2 certified against exact rational
   series bounds (lower: partial sum to 1/12!; upper: + tail bound
   1/(12! 12)), and 1648^2 = 2715904 < 2718281 (so 1648/1000 <
   e^{1/2} < 1649/1000).
1. Ledger (i) on data: the identity sum_{j<p} 1/R_j = 3 (y_p - x_0)
   at every prefix p of the Syracuse rides of 27 and 703 (full mode
   adds the anchor 2^180 * 5 - 1, of bit length 183, 140 blocks); y_j
   strictly increasing; the packing cap on data in the certified
   lower-enclosure form P_p^6 <= E_LO^3 p (distinct values checked);
   the dwell-count ledger at V in {0, 1, 2} at every p (upper
   enclosure 1649/1000 -- the direction that makes the checked
   display imply nothing false).
2. Path-cap floor (ii): the 6x identity 2000 * 4947 == 6 * 1000 *
   1649; the cover certificate 6^5 1000^6 10^6 < 4947^6 9^6 (i.e.
   6^{5/6}/c < 9/10); the kills at their EXPLICIT p*, asserted
   equal to the statement's values: A = 1000/4947 dies at p* = 2
   (j_0 = 1) and 225 (j_0 = 100, full); A = 9/10 dies at p* = 73
   (j_0 = 1) and 84372 (j_0 = 100, full). Certified fixed-point
   lower sums (floor division, SCALE = 2^80), incremental integer
   sixth roots.
3. Band exclusion (iii): one-mark-ahead fires at M* = 2 exactly and
   at EVERY M in [2, 60] (exact rational stretch sums, endpoint
   term dropped on the consumption side, against the upper
   enclosure 1649/1000 -- the direction that certifies firing);
   two-marks-ahead does NOT fire at any M <= 60 (the full
   consumption against the lower enclosure 1648/1000 -- the
   direction that certifies not firing), and the asymptotic margin
   brackets 6^{5/6} > 445/100 and g(6) < 326/100 hold per-term.
4. Overshoot norm (iv): the decade staircase's one-mark-ahead band
   also fires, at K* = 2 exactly, and at every k in [2, 55]; its
   two-marks-ahead does not fire at any k <= 54 (each sweep in its
   certifying direction, as in 3); the certified
   brackets g(6) > 3 (per-term lower brackets summing > 2) and
   g(10) < 3 (upper brackets summing < 2); the geometric identity
   (s^6 - 1) == (s - 1)(s^5 + ... + 1) at integer spot values.
5. Division of labor (v): 10 q_m > 2^{u_m} + 1 at every m <= 60;
   the odd-harmonic upper sum strictly below the packing shadow at
   p in {10, 100, 10^4} (full adds 10^6), via 4944 = 3 * 1648; the
   703 ride's R <= 1 dwell set has exactly 12 steps, all values
   distinct, spanning a factor > 100.

Exact integer/Fraction arithmetic only; the fixed-point sums are
one-sided (floor for lower bounds, ceil for upper) so every
comparison certifies. Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.3 s (default = full; the cost is the
j_0 = 100 kill fence at p* = 84372 and the 10^6-term harmonic sum).
"""

import sys
from fractions import Fraction
from math import factorial

from tools import Checker, evidence_parser

C = Fraction(4947, 1000)
E_LO = Fraction(2718281, 10 ** 6)
E_UP = Fraction(2719201, 10 ** 6)
EH_UP = Fraction(1649, 1000)
EH_LO = Fraction(1648, 1000)
SCALE = 1 << 80
Q0_STATED = 78007953752


def v2(n):
    return (n & -n).bit_length() - 1


def syracuse_prefix(x0, pmax):
    """Odd values [x_0..x_p] and halving totals S (S_0 = 0); stops
    early at 1."""
    xs, S = [x0], [0]
    while len(xs) - 1 < pmax and xs[-1] != 1:
        y = 3 * xs[-1] + 1
        e = v2(y)
        xs.append(y >> e)
        S.append(S[-1] + e)
    return xs, S


def max_q_pow5_le(target6):
    """max{q : q^5 <= target6} by doubling + binary search."""
    lo, hi = 1, 2
    while Fraction(hi ** 5) <= target6:
        hi *= 2
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if Fraction(mid ** 5) <= target6:
            lo = mid
        else:
            hi = mid - 1
    return lo


def corrected_schedule(mmax=60):
    """q_0 = max{q : (2^30 c)^6 >= (6q)^5}, marks q_m = q_0 6^m,
    depths u_m = min{u >= 30 : (2^u c)^6 >= q_{m+1}^5}."""
    q0 = max_q_pow5_le((C * (1 << 30)) ** 6) // 6
    qs = [q0 * 6 ** m for m in range(mmax + 2)]
    us, u = [], 30
    for m in range(mmax + 1):
        need = Fraction(qs[m + 1] ** 5)
        while ((1 << u) * C) ** 6 < need:
            u += 1
        us.append(u)
    return qs, us, q0


def decade_staircase(kmax=55):
    """p_0 = max{p : p^5 <= (2^30 c)^6}, marks p_k = p_0 10^k,
    depths v_k = min{v : (2^v c)^6 >= p_{k+1}^5}."""
    p0 = max_q_pow5_le((C * (1 << 30)) ** 6)
    pks = [p0 * 10 ** k for k in range(kmax + 2)]
    vs, v = [], 0
    for k in range(kmax + 1):
        need = Fraction(pks[k + 1] ** 5)
        while ((1 << v) * C) ** 6 < need:
            v += 1
        vs.append(v)
    return pks, vs


def pathcap_pstar(a_num, a_den, j0, pmax):
    """Minimal p with the certified consumption lower sum exceeding
    the packing budget for R_j <= (A/x_0) j^{5/6} on [j_0, p);
    raises past pmax (loud fence, never a cap artifact)."""
    acc, n = 0, 1
    rhs_base = (4947 * SCALE) ** 6  # 4947 = 3 * 1649: budget 3(EH_UP p^{1/6} - 1)
    for j in range(j0, pmax + 1):
        j5 = j ** 5
        while n ** 6 < j5:
            n += 1
        acc += (SCALE * a_den) // (a_num * n)
        p = j + 1
        if (acc * 1000 + 3000 * SCALE) ** 6 > rhs_base * p:
            return p
    raise RuntimeError(f"pathcap fence {pmax} hit (A={a_num}/{a_den})")


def band_fire_marks(marks, depths, stretch_mult, ahead):
    """Exact stretch sums of the dwell reading R_j <=
    2^{depth}/x_0: returns (first fired mark or None, fired at
    every later mark). Consumption per stretch m: stretch_mult *
    marks[m] / 2^{depths[m + ahead]}, endpoint term dropped."""
    budget6 = EH_UP ** 6
    consum = Fraction(0)
    first, fired_after = None, True
    for M in range(1, len(depths) - ahead):
        d = depths[M - 1 + ahead]
        consum += Fraction(stretch_mult * marks[M - 1], 1 << d)
        lb = consum - Fraction(1, 1 << d)
        fired = (lb / 3 + 1) ** 6 > budget6 * marks[M]
        if fired and first is None:
            first = M
        if first is not None:
            fired_after = fired_after and fired
    return first, fired_after


def band_never_fires(marks, depths, stretch_mult, ahead):
    """Certified not-fired sweep over the same exact stretch sums as
    band_fire_marks, with no endpoint term dropped: True iff at every
    mark (consum/3 + 1)^6 < EH_LO^6 marks[M], i.e. the consumption
    stays below 3(1648/1000 q^{1/6} - 1), under the true budget
    3(e^{1/2} q^{1/6} - 1)."""
    budget6 = EH_LO ** 6
    consum = Fraction(0)
    for M in range(1, len(depths) - ahead):
        d = depths[M - 1 + ahead]
        consum += Fraction(stretch_mult * marks[M - 1], 1 << d)
        if (consum / 3 + 1) ** 6 >= budget6 * marks[M]:
            return False
    return True


def main():
    args = evidence_parser("Verify L259 (packing consumption at the "
                           "corrected cadence): the reciprocal-R and "
                           "dwell-count ledgers on data, the 6x path-cap "
                           "floor with explicit kills, the band exclusion "
                           "at M* = 2, the decade comparison with K* = 2, "
                           "the overshoot brackets g(6) > 3 > g(10), and "
                           "the division-of-labor legs.").parse_args()
    checker = Checker()

    # leg 0: constants
    qs, us, q0 = corrected_schedule(60)
    checker.check(f"schedule base q_0 = {Q0_STATED} exactly",
                  q0 == Q0_STATED)
    e_lo_series = sum(Fraction(1, factorial(i)) for i in range(13))
    e_up_series = e_lo_series + Fraction(1, factorial(12) * 12)
    checker.check(
        "e-enclosures certified: E_LO < e < E_UP = (1649/1000)^2, "
        "and 1648^2 = 2715904 < 2718281 (so EH_LO < e^{1/2} < EH_UP)",
        E_LO < e_lo_series and e_up_series < E_UP
        and EH_UP ** 2 == E_UP and 1648 ** 2 == 2715904 < 2718281
        and EH_LO ** 2 < E_LO)

    # leg 1: the ledger on data
    prefixes = [(27, 200), (703, 250)]
    if not args.quick:
        prefixes.append(((1 << 180) * 5 - 1, 140))
    xs703, rs703 = [], []
    for x0, pmax in prefixes:
        tag = "183-bit anchor 2^180*5-1" if x0 > 10 ** 9 else str(x0)
        xs, S = syracuse_prefix(x0, pmax)
        p = len(xs) - 1
        Rs = [Fraction(3 ** j, 1 << S[j]) for j in range(p + 1)]
        ys = [xs[j] / Rs[j] for j in range(p + 1)]
        checker.check(
            f"(i) [{tag}] identity sum 1/R_j == 3 (y_p - x_0) at every "
            f"p <= {p}, y strictly increasing, values distinct",
            all(sum(1 / Rs[j] for j in range(m)) == 3 * (ys[m] - x0)
                for m in range(1, p + 1))
            and all(ys[j + 1] > ys[j] for j in range(p))
            and len(set(xs)) == len(xs))
        checker.check(
            f"(i) [{tag}] packing cap on data, lower enclosure: "
            f"P_p^6 <= E_LO^3 p at every p",
            all((ys[m] / x0) ** 6 <= E_LO ** 3 * m
                for m in range(1, p + 1)))
        dwell_ok = True
        for V in (0, 1, 2):
            cnt = 0
            for m in range(1, p + 1):
                if Rs[m - 1] <= 6 ** V:
                    cnt += 1
                dwell_ok = dwell_ok and (
                    (Fraction(cnt, 3 * x0 * 6 ** V) + 1) ** 6
                    <= EH_UP ** 6 * m)
        checker.check(
            f"(i) [{tag}] dwell-count ledger at V in {{0, 1, 2}}, "
            f"every p", dwell_ok)
        if x0 == 703:
            xs703, rs703 = xs, Rs

    # leg 2: the 6x floor and its kills
    checker.check("(ii) 6x identity 2000 * 4947 == 6 * 1000 * 1649",
                  2000 * 4947 == 6 * 1000 * 1649)
    checker.check(
        "(ii) cover certificate 6^{5/6}/c < 9/10 as "
        "6^5 1000^6 10^6 < 4947^6 9^6",
        6 ** 5 * 1000 ** 6 * 10 ** 6 < 4947 ** 6 * 9 ** 6)
    kills = [(1000, 4947, 1, 10 ** 4, 2), (9, 10, 1, 10 ** 4, 73)]
    if not args.quick:
        kills += [(1000, 4947, 100, 10 ** 5, 225),
                  (9, 10, 100, 10 ** 6, 84372)]
    for an, ad, j0, fence, expected in kills:
        checker.check(
            f"(ii) kill A = {an}/{ad}, j_0 = {j0} at explicit "
            f"p* = {expected}",
            pathcap_pstar(an, ad, j0, fence) == expected)

    # leg 3: band exclusion at the corrected cadence
    mstar, fired_after = band_fire_marks(qs, us, 5, 0)
    checker.check(
        "(iii) one-mark-ahead band fires at M* = 2 exactly and at "
        "every M in [2, 60]",
        mstar == 2 and fired_after)
    # the two-ahead sweep reads one more schedule entry, so M runs
    # through 60
    q61, u61, _ = corrected_schedule(61)
    asym = (445 ** 6 < 6 ** 5 * 100 ** 6
            and 75 ** 6 * 6 > 100 ** 6
            and 56 ** 3 * 6 > 100 ** 3
            and 41 ** 2 * 6 > 100 ** 2
            and 31 ** 3 * 36 > 100 ** 3
            and 23 ** 6 * 6 ** 5 > 100 ** 6
            and 75 + 56 + 41 + 31 + 23 <= 226)
    checker.check(
        "(iii) two-marks-ahead does NOT fire at any M <= 60, with "
        "certified asymptotic margin 6^{5/6} > 445/100 > 326/100 > "
        "g(6)",
        band_never_fires(q61, u61, 5, 1) and asym)

    # leg 4: the decade comparison and the overshoot brackets
    pks, vs = decade_staircase(55)
    kstar, k_after = band_fire_marks(pks, vs, 9, 0)
    checker.check(
        "(iv) decade one-mark-ahead band ALSO fires, at K* = 2 "
        "exactly and every k in [2, 55] (stretch-resolved, not a "
        "spacing threshold)",
        kstar == 2 and k_after)
    checker.check(
        "(iv) decade two-marks-ahead does NOT fire at any k <= 54",
        band_never_fires(pks, vs, 9, 1))
    lo6 = (74 ** 6 * 6 < 100 ** 6
           and 55 ** 3 * 6 < 100 ** 3
           and 40 ** 2 * 6 < 100 ** 2
           and 30 ** 3 * 36 < 100 ** 3
           and 22 ** 6 * 6 ** 5 < 100 ** 6
           and 74 + 55 + 40 + 30 + 22 > 200)
    hi10 = (69 ** 6 * 10 > 100 ** 6
            and 47 ** 3 * 10 > 100 ** 3
            and 32 ** 2 * 10 > 100 ** 2
            and 22 ** 3 * 100 > 100 ** 3
            and 15 ** 6 * 10 ** 5 > 100 ** 6
            and 69 + 47 + 32 + 22 + 15 < 200)
    ident = all(s ** 6 - 1 == (s - 1) * (s ** 5 + s ** 4 + s ** 3
                                         + s ** 2 + s + 1)
                for s in (2, 3, 7, 10))
    checker.check(
        "(iv) certified overshoot brackets g(6) > 3 > g(10) "
        "(per-term 6th-power comparisons) and the geometric "
        "identity behind g",
        lo6 and hi10 and ident)

    # leg 5: division of labor
    checker.check(
        "(v) value-band peak-dwell dies by counting at every mark: "
        "10 q_m > 2^{u_m} + 1, all m <= 60",
        all(10 * qs[m] > (1 << us[m]) + 1 for m in range(61)))
    pgrid = [10, 100, 10 ** 4] + ([] if args.quick else [10 ** 6])
    harm_ok = True
    for p in pgrid:
        acc = 0
        for i in range(p):
            acc += -((-SCALE) // (2 * i + 1))  # ceil: upper H_odd sum
        harm_ok = harm_ok and (
            (acc * 1000 + 3000 * SCALE) ** 6 < (4944 * SCALE) ** 6 * p)
    checker.check(
        f"(v) odd-harmonic upper sum strictly below the packing "
        f"shadow at p in {pgrid} (via 4944 = 3 * 1648)",
        harm_ok)
    dwell = [j for j in range(len(rs703) - 1) if rs703[j] <= 1]
    vals = [xs703[j] for j in dwell]
    checker.check(
        "(v) 703 exhibit: the R <= 1 dwell set has exactly 12 steps, "
        "all values distinct, spanning a factor > 100",
        len(vals) == 12 and len(set(vals)) == len(vals)
        and max(vals) > 100 * min(vals))

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
