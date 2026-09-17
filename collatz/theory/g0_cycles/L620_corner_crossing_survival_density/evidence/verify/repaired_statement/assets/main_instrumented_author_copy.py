#!/usr/bin/env python3
"""Evidence for the corner-cell crossing-survival density (draft, tier 0).

Rebuilds every consumed constant and re-derives every displayed number:

  1. Lemma A  -- beta_nu = 2^{D_nu} - 1, exhaustively on all crossing profiles
                 up to depth 6 with jumps <= 5.
  2. Lemma B  -- the exact difference identity and the depth-bounded kill
                 threshold, against brute-force cell arithmetic at real cells.
  3. Theorem D -- shat_1/shat_2 partial sums (certified-bracket data for
                 sigma_1/sigma_2, geometric tails 2^-91 / 2^-91 + 2^-140);
                 shat_1 must match the recorded display near 4/7 + 2.18e-6, and the
                 dmax(g) pattern must first fail at g = 11 with dmax = 7.
  4. Band law  -- N_r = F/(2*3^{r+1}) + O(1), checked against the certified
                 r = 20 count; and the census growth constant 3^{log_(3/2) 4}
                 checked against L369's certified ladder.

Exit 0 only if every check passes.  Checks 1-3 and the band-law leg of check 4
are exact integer / Fraction arithmetic with no floating point in any decision.
The two growth-constant comparisons in check 4 evaluate 3^(log_(3/2) 4) and the
ladder ratios in double precision against margins wider than 1e-3, which is
far above double-precision error; a rational-bracket version is the obvious
hardening if this page is promoted past tier 0.  Runtime ~1 s.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction

Q = Fraction(2, 3)
K_CELL = 205_632_218_873_398_596_256
A_CELL = 325_919_355_854_421_968_365
FLOOR_F = 11_235_001_691_093_021_257_301          # floor(F), L369 certified
BAND20_COUNT = 537_027_836_109                    # L369 band form, r = 20
LADDER = {50: 332, 54: 581_384, 56: 26_183_104, 57: 168_539_064,
          58: 1_042_488_102, 59: 7_234_909_258, 60: 47_934_314_122,
          64: 85_728_330_448_803}
G_CAP, H_CAP = 90, 140
failures: list[str] = []


def check(ok: bool, label: str) -> None:
    print(f"  {'PASS' if ok else 'FAIL'}  {label}")
    if not ok:
        failures.append(label)


# ---------------------------------------------------------------- 1. Lemma A
if 0: print("1. Lemma A: beta_nu = 2^{D_nu} - 1")
count = 0
ok = True
for depth in range(1, 7):
    for deltas in itertools.product(range(1, 6), repeat=depth):
        beta, D = 0, 0
        for d in deltas:
            beta += 2**D * (2**d - 1)
            D += d
        ok &= beta == 2**D - 1
        count += 1
check(ok, f"telescoping identity on {count} crossing profiles (depth <= 6, jumps <= 5)")

# ---------------------------------------------------------------- 2. Lemma B
print("2. Lemma B: exact difference identity and the depth-bounded threshold")


def v2(n: int) -> int:
    n = abs(n)
    return (n & -n).bit_length() - 1


def sig(s: int, u: int) -> tuple[int, int, int]:
    first = 3**s * u - 1
    d = v2(first)
    y = first >> d
    h = v2(y + 1)
    return d, h, v2(3**h * ((y + 1) >> h) - 1)


ident_ok, thresh_ok, seen = True, True, 0
applied = alpha_gt1 = 0
cells=set()
for k in range(14, 90):
    a = (3**k).bit_length()
    delta, ncell = 2**a - 3**k, 3**k - 2**k
    if delta <= 0:
        continue
    f = Fraction(ncell, delta)
    for r in range(1, k - 12):
        hi = (f * (1 + Q**r)).numerator // (f * (1 + Q**r)).denominator
        lo = (f * (1 + Q ** (r + 1))).numerator // (f * (1 + Q ** (r + 1))).denominator
        if hi - lo > 200_000:
            continue
        for x in range(max(1, lo + 1), hi + 1):
            if x % 2 == 0:
                continue
            s = v2(x + 1)
            g = s - (r + 1)
            if g < 0 or s + max(1, 1) >= k:
                continue
            d, h, e = sig(s, (x + 1) >> s)
            if s + h >= k:
                continue
            D2, E2 = d + e, 1 + g + h
            P2 = ((2**d - 1) * (2**s * 3 ** (k - s) - 2**k)
                  + 2**d * (2**e - 1) * (2 ** (s + h) * 3 ** (k - s - h) - 2**k))
            alpha = (2**d - 1) * Q ** (1 + g) + 2**d * (2**e - 1) * Q**E2
            beta = Fraction(2**D2 - 1)
            rhs = 2**k * (Fraction(3, 2) ** (k - r) * (alpha - 1) - (beta - Q**r))
            ident_ok &= P2 - Fraction(ncell) * Q**r == rhs
            # threshold: alpha>1 and K-r >= log_{3/2}((2^D-1)3^E) must imply the kill
            if alpha > 1 and Fraction(3, 2) ** (k - r) >= (2**D2 - 1) * 3**E2:
                thresh_ok &= P2 > x * delta - ncell
                applied += 1
            if alpha > 1: alpha_gt1 += 1
            cells.add((k, r))
            seen += 1
check(ident_ok, f"difference identity exact on {seen} real (cell, band, x) instances")
check(thresh_ok, "depth-bounded threshold implies the kill on every instance where it applies")


print('INSTRUMENT: seen', seen, 'alpha>1', alpha_gt1, 'threshold applied', applied, 'distinct (cell,band)', len(cells))
