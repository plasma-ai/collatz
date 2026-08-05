#!/usr/bin/env python3
"""Drifted-slice score floor: the two-profile exact-integer control.

Runs entirely on word profiles -- no orbits are computed.  Stdlib
int/Fraction only; every log2 decision is a bit-length or an integer
power comparison; no floating point anywhere.

A. Exponent certificate.  gamma = log(3/2)/log(597/400) lies strictly
   in (81/80, 80/79): the recorded integer facts
   (200/199)^80 < 3/2 < (200/199)^81, the identity q = r*(199/200),
   and the direct forms r^80 > q^81 (gamma > 81/80) and r^79 < q^80
   (the 80-side mutation gamma > 80/79 REFUTED: 81 is least
   admissible).

B. The excluded profile t(i) = fl(i) + fl(fl(i)^2), fl(m) =
   bitlen(m) - 1 (exact integer form of log2 i + 2 log2 log2 i):
     B1 monotone nondecreasing (structural; scanned on a prefix), so
        the running maximum of t is t itself;
     B2 floor violation: t is the constant L + fl(L^2) on
        [2^L, 2^(L+1)), so the floor test 80 t(i) < 81 log2 i reduces
        bandwise to 80 fl(L*L) < L -- scanned exactly for
        L in [2, 10^6] (last violation exactly L = 1680, so the test
        holds at every i >= 2^1681) and closed for every larger band
        by the exact induction 6400 m^2 < 2^m for m >= 22 (band
        minimum then exceeds 80m; every L > 2047 has fl(L*L) >= 22);
     B3 divergent margin: L - 80 fl(L^2) positive and strictly
        increasing on the doubling ladder L = 2^k, k in [11, 60];
     B4 summability: Sigma_i 2^(-t(i)) = Sigma_L 2^(-fl(L^2))
        blockwise (identity cross-checked term-by-term on a prefix),
        partial sum exact in Fraction, tail majorized by
        Sigma_{L>M} 2/L^2 < 2/M (telescoping), total < 3;
     B5 sublinearity t = o(i): t(i) <= 3 fl(i) + 1 and
        (3L + 1) L < 2^L for all L >= 8 (scan + exact induction step
        3L^2 - 5L - 4 >= 0 for L >= 3).

C. Admissibility (the deferred-jump realization).  Along the true
   double-step floor sites of mu = log2 3 -- fl3(i) = bitlen(3^i) - 1
   jumps by 2 exactly there; no two consecutive singles since
   floor(2 mu) = 3 -- the greedy realization
   d_{i+1} = min(t(i+1), d_i + (jump - 1)) yields strictly increasing
   placements a_i = fl3(i) - d_i with d nondecreasing, d <= t, and
   deficit t - d bounded (asserted <= 4 for i >= 64, hitting 0 again
   past i = 40000) up to i = 50000: delta = t + O(1), ratio
   unchanged -- the emptied slice is inhabited by admissible words.

D. Survivor control (overclaim check).  The annex tracker's running
   max is >= 2 fl(i+1) - 3 >= 2L - 3 on [2^L, 2^(L+1)), and
   80 (2L - 3) > 81 (L + 1) for every L >= 5 (exact onset at L = 5,
   closed linearly: slope 160 > 81), so the 81/80 floor does NOT
   exclude the tracker -- the narrowing is strict, not a kill.  Named
   mutation slice_c_5half: a hypothetical 5/2 floor WOULD exclude the
   tracker (2 (2L - 3) < 5 L for all L >= 1), so D's survival is
   constant-sensitive, not vacuous.

Expected runtime: a few seconds.  Exit 0 = green.
"""

import sys
from fractions import Fraction


def fl(m):
    """floor(log2 m) for m >= 1, exact."""
    return m.bit_length() - 1


def t_profile(i):
    """t(i) = fl(i) + fl(fl(i)^2) for i >= 2."""
    f = fl(i)
    return f + fl(f * f)


def check_a_gamma_certificate():
    r, q = Fraction(3, 2), Fraction(597, 400)
    ok = 2 * 200**80 < 3 * 199**80          # (200/199)^80 < 3/2
    ok &= 3 * 199**81 < 2 * 200**81         # 3/2 < (200/199)^81
    ok &= q == r * Fraction(199, 200)       # q = r lambda, lambda = 199/200
    ok &= r**80 > q**81                     # gamma > 81/80
    ok &= r**79 < q**80                     # mutation gamma > 80/79 refuted
    return ok, "gamma in (81/80, 80/79); 81 least admissible"


def check_b_excluded_profile():
    # B1: monotone on a prefix (structural globally: both terms of t
    # are nondecreasing in fl(i)).
    last = t_profile(2)
    for i in range(3, 1 << 15):
        cur = t_profile(i)
        if cur < last:
            return False, "B1 monotonicity fails at i=%d" % i
        last = cur
    # B2: bandwise floor test 80*fl(L*L) < L, exact scan.
    violations = [L for L in range(2, 10**6 + 1) if 80 * fl(L * L) >= L]
    if not violations or max(violations) != 1680:
        return False, "B2 onset mismatch: last violation %r" % (
            max(violations) if violations else None)
    # B2 closure: 6400 m^2 < 2^m for all m >= 22 -- base plus the exact
    # induction step 2 m^2 >= (m+1)^2 for m >= 3; any band m >= 22 then
    # has minimum L with L^2 >= 2^m > (80m)^2, i.e. L > 80m, and every
    # L > 2047 has fl(L*L) >= 22.
    if not 6400 * 22 * 22 < 2**22:
        return False, "B2 induction base fails"
    for m in range(3, 2048):
        if 2 * m * m < (m + 1) * (m + 1):
            return False, "B2 induction step fails at m=%d" % m
    # B3: divergent margin on the doubling ladder.
    margins = [(1 << k) - 80 * fl((1 << k) ** 2) for k in range(11, 61)]
    if not all(m > 0 for m in margins):
        return False, "B3 margin not positive"
    if not all(b > a for a, b in zip(margins, margins[1:])):
        return False, "B3 margin not increasing"
    # B4: summability.  Blockwise identity cross-checked on [4, 2^14).
    direct = sum(Fraction(1, 1 << t_profile(i)) for i in range(4, 1 << 14))
    block = sum(Fraction(1, 1 << fl(L * L)) for L in range(2, 14))
    if direct != block:
        return False, "B4 blockwise identity fails"
    M = 4096
    partial = sum(Fraction(1, 1 << fl(L * L)) for L in range(2, M + 1))
    for L in (M + 1, M + 2, 10**6):     # majorant premise 2^(fl(L^2)) > L^2/2
        if not (1 << fl(L * L)) * 2 > L * L:
            return False, "B4 majorant premise fails at L=%d" % L
    if not partial + Fraction(2, M) < 3:
        return False, "B4 total bound fails"
    # B5: sublinearity.
    for i in range(2, 1 << 15):
        if t_profile(i) > 3 * fl(i) + 1:
            return False, "B5 t <= 3 fl + 1 fails at i=%d" % i
    for L in range(8, 4097):
        if (3 * L + 1) * L >= 1 << L:
            return False, "B5 scan fails at L=%d" % L
    for L in range(3, 4097):
        if 3 * L * L - 5 * L - 4 < 0:
            return False, "B5 induction step fails at L=%d" % L
    return True, "floor test holds at every i >= 2^1681; sum < %s" % (
        float(partial + Fraction(2, M)))


def check_c_admissible_witness(n_max=50000):
    p = 9                      # 3^i at i = 2
    f3_prev = fl(p)            # fl3(2) = 3
    d = min(t_profile(2), 0)   # start at zero drift
    a_prev = f3_prev - d
    prev_step = None
    max_deficit_all = 0
    max_deficit_burn = 0       # over i >= 64
    zero_hits_late = 0         # deficit 0 at some i > 40000
    for i in range(2, n_max):
        p *= 3
        f3 = fl(p)             # fl3(i+1), exact floor((i+1) log2 3)
        step = f3 - f3_prev
        if step not in (1, 2):
            return False, "C floor step out of range at i=%d" % (i + 1)
        if prev_step == 1 and step == 1:
            return False, "C two consecutive single sites at i=%d" % (i + 1)
        d_next = min(t_profile(i + 1), d + (step - 1))
        if d_next < d:
            return False, "C drift decreases at i=%d" % (i + 1)
        a = f3 - d_next
        if a <= a_prev:
            return False, "C placements not increasing at i=%d" % (i + 1)
        deficit = t_profile(i + 1) - d_next
        if deficit < 0:
            return False, "C drift exceeds target at i=%d" % (i + 1)
        max_deficit_all = max(max_deficit_all, deficit)
        if i + 1 >= 64:
            max_deficit_burn = max(max_deficit_burn, deficit)
        if i + 1 > 40000 and deficit == 0:
            zero_hits_late += 1
        f3_prev, d, a_prev, prev_step = f3, d_next, a, step
    if max_deficit_burn > 4:
        return False, "C deficit %d > 4 past burn-in" % max_deficit_burn
    if zero_hits_late == 0:
        return False, "C drift never re-touches target late"
    return True, "deficit <= %d past burn-in (global max %d), %d late zeros" % (
        max_deficit_burn, max_deficit_all, zero_hits_late)


def check_d_survivor():
    if 80 * (2 * 4 - 3) > 81 * (4 + 1):     # L = 4 must FAIL: onset exact
        return False, "D onset not exact at L=4"
    for L in range(5, 100001):
        if 80 * (2 * L - 3) <= 81 * (L + 1):
            return False, "D tracker fails floor at L=%d" % L
    if not 160 > 81:                        # linear closure beyond the scan
        return False, "D linear closure fails"
    for L in range(1, 100001):              # mutation slice_c_5half
        if not 2 * (2 * L - 3) < 5 * L:
            return False, "D mutation slice_c_5half did not fire at L=%d" % L
    return True, "tracker survives 81/80 for all L >= 5; 5/2 floor kills it"


def main():
    checks = [
        ("A gamma certificate", check_a_gamma_certificate),
        ("B excluded profile", check_b_excluded_profile),
        ("C admissible witness", check_c_admissible_witness),
        ("D survivor control", check_d_survivor),
    ]
    failed = 0
    for name, fn in checks:
        ok, detail = fn()
        print("%-22s %s  (%s)" % (name, "PASS" if ok else "FAIL", detail))
        failed += 0 if ok else 1
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
