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
  4. Band law  -- N_r = F/(2*3^{r+1}) + O(1), checked against the band-20
                 first-order count that L720's proof computes from the band
                 edges (L718 states the same count); and the census growth
                 constant 3^{log_(3/2) 4} checked against L369's certified
                 ladder.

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

import flint

from tools import Checker

Q = Fraction(2, 3)
K_CELL = 205_632_218_873_398_596_256
A_CELL = 325_919_355_854_421_968_365
FLOOR_F = 11_235_001_691_093_021_257_301  # floor(F), L369 certified
BAND20_COUNT = 537_027_836_109  # band-20 count, L720 proof
LADDER = {
    50: 332,
    54: 581_384,
    56: 26_183_104,
    57: 168_539_064,
    58: 1_042_488_102,
    59: 7_234_909_258,
    60: 47_934_314_122,
    64: 85_728_330_448_803,
}
G_CAP, H_CAP = 90, 140
checker = Checker()


def check(ok: bool, label: str) -> None:
    """Record a named check through the shared Checker harness."""
    checker.check(label, bool(ok))


# ---------------------------------------------------------------- 1. Lemma A
print('1. Lemma A: beta_nu = 2^{D_nu} - 1')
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
check(ok, f'telescoping identity on {count} crossing profiles (depth <= 6, jumps <= 5)')

# ---------------------------------------------------------------- 2. Lemma B
print('2. Lemma B: exact difference identity and the depth-bounded threshold')


def v2(n: int) -> int:
    """Return the 2-adic valuation of nonzero integer n."""
    n = abs(n)
    return (n & -n).bit_length() - 1


def sig(s: int, u: int) -> tuple[int, int, int]:
    """Return the (d, h, e) 2-adic valuation signature for (s, u)."""
    first = 3**s * u - 1
    d = v2(first)
    y = first >> d
    h = v2(y + 1)
    return d, h, v2(3**h * ((y + 1) >> h) - 1)


ident_ok, thresh_ok, seen = True, True, 0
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
            P2 = (2**d - 1) * (2**s * 3 ** (k - s) - 2**k) + 2**d * (2**e - 1) * (
                2 ** (s + h) * 3 ** (k - s - h) - 2**k
            )
            alpha = (2**d - 1) * Q ** (1 + g) + 2**d * (2**e - 1) * Q**E2
            beta = Fraction(2**D2 - 1)
            rhs = 2**k * (Fraction(3, 2) ** (k - r) * (alpha - 1) - (beta - Q**r))
            ident_ok &= P2 - Fraction(ncell) * Q**r == rhs
            # threshold: alpha>1 and K-r >= log_{3/2}((2^D-1)3^E) must imply the kill
            if alpha > 1 and Fraction(3, 2) ** (k - r) >= (2**D2 - 1) * 3**E2:
                thresh_ok &= x * delta - ncell < P2
            seen += 1
check(ident_ok, f'difference identity exact on {seen} real (cell, band, x) instances')
check(
    thresh_ok,
    'depth-bounded threshold implies the kill on every instance where it applies',
)

# -------------------------------------------------------------- 3. Theorem D
print('3. Theorem D: exact partial sums shat_1 and shat_2')


def dmax_first(E: int) -> int:
    """Return floor(log2(1 + floor(3^E / 2^E))) for E >= 1."""
    cap = 3**E >> E
    return 0 if cap < 1 else (1 + cap).bit_length() - 1


dm = {g: dmax_first(1 + g) for g in range(G_CAP + 1)}
s1 = sum(
    Fraction(1, 2 ** (g + 1)) * (1 - Fraction(1, 2 ** dm[g]))
    for g in range(G_CAP + 1)
    if dm[g] >= 1
)
slack = Fraction(1, 2 ** (G_CAP + 1))
print(f'     shat_1 = {s1}')
print(f'     shat_1 - 4/7 = {float(s1 - Fraction(4, 7)):.6e}  (recorded 4/7 + 2.18e-6)')
check(
    Fraction(4, 7) < s1 <= Fraction(4, 7) + Fraction(219, 10**8),
    'shat_1 lies in (4/7, 4/7 + 2.19e-6] -- finite partial-sum check',
)
first_bad = next(g for g in range(G_CAP + 1) if dm[g] != g // 2 + 1)
check(
    (first_bad, dm[first_bad]) == (11, 7),
    'dmax(g) = floor(g/2)+1 first fails at g = 11 with dmax = 7',
)

s2 = Fraction(0)
for g in range(G_CAP + 1):
    E1, wg = 1 + g, Fraction(1, 2 ** (g + 1))
    p2E1, p3E1 = 2**E1, 3**E1
    for d in range(1, dm[g] + 1):
        C = p3E1 - (2**d - 1) * p2E1
        inner, pow3h = Fraction(0), 3
        for h in range(1, H_CAP + 1):
            cap = (C * pow3h) >> (d + E1 + h)
            if cap >= 1:
                em = (1 + cap).bit_length() - 1
                inner += Fraction(1, 2**h) * (1 - Fraction(1, 2**em))
            pow3h *= 3
        s2 += wg * Fraction(1, 2**d) * inner
print(f'     shat_2 = {s2}')
print(f'     1 - shat_2, rounded for display = {float(1 - s2):.15f}')
check(
    Fraction(15721, 100000) < s2 < Fraction(15723, 100000),
    'shat_2 lies in (0.15721, 0.15723); infinite sigma_2 also needs the tail bounds',
)
check(
    1 - s2 > Fraction(327, 1024) + (1 - s1),
    '1 - shat_2 strictly exceeds 1 - shat_1 + 327/1024',
)
check(46 * s2 > 1, 'arithmetic comparison 46*shat_2 > 1; no finite-runtime conclusion')

# --------------------------------------------------------------- 4. band law
print('4. band population law and the census growth constant')
approx20 = Fraction(FLOOR_F, 2 * 3**21)
rel = abs(approx20 - BAND20_COUNT) / BAND20_COUNT
check(
    rel < Fraction(1, 10**5),
    f'N_20 = F/(2*3^21) agrees with the certified count to {float(rel):.2e} relative',
)
# growth constant: 3^{log_{3/2} 4} = 4^{log_{3/2} 3}; certified in 256-bit arb
lo_c, hi_c = Fraction(4274, 100), Fraction(4283, 100)
flint.ctx.prec = 256
gc = (flint.arb(4).log() / (flint.arb(3) / 2).log() * flint.arb(3).log()).exp()
lo_c_a = flint.arb(lo_c.numerator) / lo_c.denominator
hi_c_a = flint.arb(hi_c.numerator) / hi_c.denominator
check(
    bool(lo_c_a < gc) and bool(gc < hi_c_a),
    f'growth constant 3^(log_(3/2)4) = {float(gc.mid()):.4f} lies in (42.74, 42.83)',
)
ratios_arb = [
    flint.arb(LADDER[b]) / flint.arb(LADDER[a])
    for a, b in ((54, 56), (56, 58), (58, 60))
]
ratios_arb.append((flint.arb(LADDER[64]) / flint.arb(LADDER[60])).sqrt())
print(
    '     certified ladder ratios per 4x height: '
    f'{", ".join(f"{float(r.mid()):.2f}" for r in ratios_arb)}'
)
check(
    any(bool(r < gc) for r in ratios_arb) and any(bool(gc < r) for r in ratios_arb),
    "the certified ladder ratios bracket the exact constant (so '46x' is one step)",
)

sys.exit(checker.finish())
