#!/usr/bin/env python3
"""Grader's checks for the review of L13499, by routes other than the author's and the reviewer's.

1. Claim (i) at r = 2 and r = 3 by brute force over every odd z below 2^BITS[r]:
   the largest D_r(z) - lam h(z) for lam = 1.1, 1.01, 1.001. Each run is read
   in closed form (depth v2(z + 1), exit 3^d a - 1, next start the exit with
   its factors 2 removed); each maximizing z is then recomputed by stepping T
   one term at a time. Every z below 2^24 has first depth at most 24, so for
   r = 2 the maxima may not exceed the suprema that the reviewer reports over
   all z of first depth at most 26.
2. The reviewer's witness for lam = 1.01 and 1.001, z = 2^12 a - 1 with
   a = -3^(-12) mod 2^271: its runs by stepping T, and D_2 - h bracketed in
   exact integers.
3. The constants of (L) and (L') in rationals, with ln 2 bracketed by the
   series 2 atanh(1/3) and e bounded below by its Taylor sum; and the ceiling
   q (120/ln 2) K^(143/10) at K = 2 placed between 3.4e6 q and 3.5e6 q.
4. The cycles of x -> (3x + q)/2 (x odd), x/2 (x even) for q in 1, 5, 7, 11, 13
   met from starts below 4000, found by Brent's algorithm: how many there are,
   how many have an element divisible by q (the frozen evidence skips these),
   the longest walk from a start through one period (the frozen evidence stops
   at 2000 steps), and the least margin log2(ceiling / x_min) of the bound (L).
"""

import math
import sys
from fractions import Fraction as F
from math import factorial

BITS = {2: 24, 3: 22}
LAMS = (1.1, 1.01, 1.001)
# reviewer's suprema for r = 2 over all z of first depth <= 26 (report, leg 2)
REVIEWER_SUP = {1.1: 4.8000, 1.01: 9.9686, 1.001: 12.3927}
CYCLE_Q = (1, 5, 7, 11, 13)
CYCLE_STARTS = 4000
EVIDENCE_STEP_CAP = 2000
BRENT_CAP = 10**6
P3 = [3**d for d in range(400)]


def v2(n: int) -> int:
    """Return the 2-adic order of the nonzero integer n."""
    return (n & -n).bit_length() - 1


def step(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def depth_sum_closed(z: int, r: int) -> int:
    """Return D_r(z), each run read in closed form from v2."""
    total, x = 0, z
    for i in range(r):
        y = x + 1
        d = v2(y)
        total += d
        if i == r - 1:
            return total
        e = P3[d] * (y >> d) - 1
        x = e >> v2(e)
    return total


def depth_sum_stepped(z: int, r: int) -> int:
    """Return D_r(z) by stepping T one term at a time."""
    total, runs, x, prev_odd = 0, 0, z, False
    while True:
        odd = bool(x & 1)
        if odd and not prev_odd:
            runs += 1
            if runs > r:
                return total
        total += odd
        prev_odd = odd
        x = step(x)


def brute_force(r: int) -> bool:
    """Part 1 for one r; return whether it passed."""
    best = {lam: (-math.inf, 0) for lam in LAMS}
    l0, l1, l2 = LAMS
    for z in range(1, 1 << BITS[r], 2):
        dsum = depth_sum_closed(z, r)
        h = math.log2(z + 1)
        if dsum - l0 * h > best[l0][0]:
            best[l0] = (dsum - l0 * h, z)
        if dsum - l1 * h > best[l1][0]:
            best[l1] = (dsum - l1 * h, z)
        if dsum - l2 * h > best[l2][0]:
            best[l2] = (dsum - l2 * h, z)
    ok = True
    for lam in LAMS:
        val, z = best[lam]
        stepped = depth_sum_stepped(z, r)
        same = stepped == depth_sum_closed(z, r)
        within = r != 2 or val <= REVIEWER_SUP[lam] + 1e-6
        ok &= same and within
        print(f"r={r}, odd z < 2^{BITS[r]}, lam={lam}: max D_r - lam h = {val:.4f} at z={z}"
              f" (D_r={stepped}, h={math.log2(z + 1):.3f}); stepped equals closed form: {same}"
              + (f"; at most the reviewer's {REVIEWER_SUP[lam]}: {within}" if r == 2 else ""))
    return ok


def reviewer_witness() -> bool:
    """Part 2: the reviewer's witness z = 2^12 a - 1, a = -3^(-12) mod 2^271."""
    mod = 1 << 271
    a = (-pow(3**12, -1, mod)) % mod
    z = (a << 12) - 1
    x, runs = z, []
    while len(runs) < 3:
        d = 0
        while x & 1:
            x, d = step(x), d + 1
        g = 0
        while not x & 1:
            x, g = step(x), g + 1
        runs.append((d, g))
    d0, g0 = runs[0]
    d1 = runs[1][0]
    dsum = d0 + d1
    # 12.66 < D_2 - h < 12.67  <=>  2^(100 D_2 - 1267) < (z + 1)^100 < 2^(100 D_2 - 1266)
    lo_ok = (1 << (100 * dsum - 1267)) < (z + 1) ** 100
    hi_ok = (z + 1) ** 100 < (1 << (100 * dsum - 1266))
    # 269.33 < h < 269.34
    h_ok = (1 << 26933) < (z + 1) ** 100 < (1 << 26934)
    ok = (d0, g0, d1) == (12, 1, 270) and lo_ok and hi_ok and h_ok
    print(f"reviewer's witness: d_0={d0}, G={g0}, d_1={d1}, D_2={dsum};"
          f" exactly 12.66 < D_2 - h < 12.67 and 269.33 < h < 269.34: {lo_ok and hi_ok and h_ok}")
    return ok


def constants() -> bool:
    """Part 3: the constants in rationals."""
    n = 30
    s = 2 * sum(F(1, (2 * k + 1) * 3 ** (2 * k + 1)) for k in range(n + 1))
    lo2, hi2 = s, s + F(9, 4 * (2 * n + 3) * 3 ** (2 * n + 3))
    e_lo = sum(F(1, factorial(k)) for k in range(13))
    sqrt_e_lo = F(16487, 10000)
    checks = [
        ("ln 2 bracket from 2 atanh(1/3) has width < 1e-25", hi2 - lo2 < F(1, 10**25)),
        ("e^(1/2) > 1.6487, since 1.6487^2 < e", sqrt_e_lo**2 < e_lo),
        ("b < 3/5: 3^5 < 2^8", 3**5 < 2**8),
        ("120/ln 2 + 1 < 175: 120 < 174 ln 2", 120 < 174 * lo2),
        ("log2 175 < 77/10: 175^10 < 2^77", 175**10 < 2**77),
        ("ln(22/ln 2) < 7/2: 22 < ln 2 e^3 e^(1/2)", 22 < lo2 * e_lo**3 * sqrt_e_lo),
        ("ln 2 - 1 < 0", hi2 < 1),
        ("(120/ln 2) 2^(143/10) < 3.5e6", 120**10 * 2**143 < (F(35 * 10**5) * lo2) ** 10),
        ("(120/ln 2) 2^(143/10) > 3.4e6", 120**10 * 2**143 > (F(34 * 10**5) * hi2) ** 10),
    ]
    for name, good in checks:
        print(f"  [{'ok' if good else 'FAIL'}] {name}")
    return all(good for _, good in checks)


def brent(q: int, x0: int) -> tuple[int, int, int]:
    """Return (period, tail, an element of the cycle) of the orbit of x0; raise at the cap."""
    def f(x: int) -> int:
        return (3 * x + q) // 2 if x & 1 else x // 2
    power = period = 1
    tortoise, hare = x0, f(x0)
    steps = 0
    while tortoise != hare:
        if power == period:
            tortoise, power, period = hare, power * 2, 0
        hare = f(hare)
        period += 1
        steps += 1
        if steps > BRENT_CAP:
            raise RuntimeError(f"no cycle within {BRENT_CAP} steps from {x0} at q={q}")
    tortoise = hare = x0
    for _ in range(period):
        hare = f(hare)
    tail = 0
    while tortoise != hare:
        tortoise, hare, tail = f(tortoise), f(hare), tail + 1
    return period, tail, tortoise


def cycles_by_brent() -> bool:
    """Part 4: the cycles behind the frozen evidence's check 3."""
    ln2 = math.log(2)
    total = skipped = 0
    longest = 0
    least_margin = math.inf
    k1_ok = True
    for q in CYCLE_Q:
        found: dict[int, list[int]] = {}
        for start in range(1, CYCLE_STARTS):
            period, tail, entry = brent(q, start)
            longest = max(longest, tail + period)
            cyc, x = [], entry
            for _ in range(period):
                cyc.append(x)
                x = (3 * x + q) // 2 if x & 1 else x // 2
            found.setdefault(min(cyc), cyc)
        for low, cyc in found.items():
            total += 1
            if q > 1 and any(x % q == 0 for x in cyc):
                skipped += 1
                continue
            K = sum(x & 1 for x in cyc)
            if K == 1:
                k1_ok &= low <= q
            margin = math.log2(q * 120 / ln2) + 14.3 * math.log2(K) - math.log2(low)
            least_margin = min(least_margin, margin)
    kept = total - skipped
    ok = kept == 18 and longest < EVIDENCE_STEP_CAP and k1_ok and least_margin > 0
    print(f"cycles from starts < {CYCLE_STARTS}, q in {CYCLE_Q}: {total} in all, {skipped} with an"
          f" element divisible by q, {kept} kept (the frozen evidence prints 18)")
    print(f"longest walk from a start through one period: {longest} steps"
          f" (the frozen evidence's cap is {EVIDENCE_STEP_CAP})")
    print(f"K = 1 cycles have x_min <= q: {k1_ok};"
          f" least log2(q (120/ln 2) K^14.3 / x_min) over kept cycles: {least_margin:.2f}")
    return ok


def main() -> int:
    ok = True
    for r in (2, 3):
        ok &= brute_force(r)
    ok &= reviewer_witness()
    ok &= constants()
    ok &= cycles_by_brent()
    print("ALL PASS" if ok else "SOME CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
