#!/usr/bin/env python3
"""A POWERED kill test for the ESS window-kill route.

Why this exists.  The route's kill condition is "a recurring small value at
large rungs".  The extended probe tests it with a FIXED absolute threshold
`y < 2**64`.  Past rung 9 the conductor exceeds 143 bits, so the expected
number of events below an absolute 2**64 cut is ~1e-20 and falls
double-exponentially; the probe's null result at large rungs is therefore forced
by the threshold's design and carries no evidential weight about the route.
(Computed in the record: expected counts 2.5 at K=53, 4.5e-20 at K=94,
1.2e-94 at K=253.)

The powered statistic is scale-relative.  Over a window of `N` signed points per
sign, if the representatives were equidistributed in (0,D) the minimum would sit
near `D/N`, i.e.

    deficit(rung, sign) := bits(D) - bits(y_min)   should be about log2(N).

A route-killing anomaly is a rung whose deficit EXCEEDS log2(N) by a margin the
uniform tail cannot explain: P(min < D/2^d) <= N * 2^(-d), so the excess
    excess := deficit - log2(N)
has tail bound  P(excess >= x) <= 2^(-x)  per (rung, sign).  With `M` tested
(rung, sign) cells, a Bonferroni-honest alarm level is  x >= log2(M) + 10
(false-alarm probability <= 2^-10 over the whole sweep).

This driver re-derives every minimum from scratch (no artifact is read) for the
b = 0 sweep across the full K <= 200000 spine, and prints the whole deficit
table plus the alarm verdict.  Exit 0 iff no cell trips the alarm.
"""

from __future__ import annotations

import sys
from fractions import Fraction

K_CAP = 200_000
WINDOW_EXTRA = 16
ALARM_SLACK = 10


def spine(k_cap: int):
    al, kl, ar, kr = 1, 1, 2, 1
    while True:
        a, k = al + ar, kl + kr
        if k > k_cap:
            return
        yield a, k
        if 3**k > 1 << a:
            al, kl = a, k
        else:
            ar, kr = a, k


def log2_floor_frac(n: int) -> Fraction:
    """A rational lower bound for log2(n), exact to 1/64."""
    if n <= 0:
        raise ValueError
    b = n.bit_length() - 1
    # n = 2^b * m with 1 <= m < 2; refine m by 6 bisection steps on m^2
    lo, hi = Fraction(0), Fraction(1)
    x = Fraction(n, 1 << b)
    for _ in range(6):
        mid = (lo + hi) / 2
        # compare x with 2^mid  <=>  x^den vs 2^num
        num, den = mid.numerator, mid.denominator
        if x**den > 2**num:
            lo = mid
        else:
            hi = mid
    return b + lo


rows = []
rungs = list(spine(K_CAP))
prev = None
for a, k in rungs:
    d = abs((1 << a) - 3**k)
    if prev is None:
        prev = (a, k, d)
        continue
    ap, kp, dp = prev
    prev = (a, k, d)
    if dp == 1:
        rows.append((ap, kp, dp, a, k, d, None, None, "SKIPPED-BY-ATTACK-PROBE(D'=1)"))
        # this driver does NOT skip it
    inv = pow(dp, -1, d)
    w = d.bit_length() + WINDOW_EXTRA
    # b = 0: offsets 2^t for 0 <= t <= w
    n_per_sign = w + 1
    x = inv % d
    best_p = best_m = None
    for _t in range(n_per_sign):
        yp, ym = x, (d - x) % d
        if best_p is None or yp < best_p:
            best_p = yp
        if best_m is None or ym < best_m:
            best_m = ym
        x = (x << 1) % d
    rows.append((ap, kp, dp, a, k, d, best_p, best_m, ""))

cells = []
print(f"{'K':>7} {'bits(D)':>8} {'N/sign':>7} {'log2N':>7} "
      f"{'def(+)':>7} {'exc(+)':>7} {'def(-)':>7} {'exc(-)':>7}")
for ap, kp, dp, a, k, d, bp, bm, note in rows:
    if bp is None:
        print(f"{k:>7} {d.bit_length():>8} {'-':>7} {'-':>7}   {note}")
        continue
    n = d.bit_length() + WINDOW_EXTRA + 1
    log2n = float(log2_floor_frac(n))
    defp = d.bit_length() - bp.bit_length()
    defm = d.bit_length() - bm.bit_length()
    excp, excm = defp - log2n, defm - log2n
    cells += [("+", k, excp), ("-", k, excm)]
    print(f"{k:>7} {d.bit_length():>8} {n:>7} {log2n:>7.3f} "
          f"{defp:>7} {excp:>7.2f} {defm:>7} {excm:>7.2f}")

M = len(cells)
alarm = float(log2_floor_frac(M)) + ALARM_SLACK
worst = max(cells, key=lambda c: c[2])
print()
print(f"cells tested M = {M} (rung x sign); Bonferroni alarm level = "
      f"log2(M) + {ALARM_SLACK} = {alarm:.2f} bits of excess")
print(f"worst cell: sign {worst[0]} at K = {worst[1]}, excess = {worst[2]:.2f} bits")
print(f"uniform-tail probability of an excess this large somewhere <= "
      f"M * 2^-excess = {M * 2.0 ** -worst[2]:.3e}")
if worst[2] >= alarm:
    print("POWERED KILL TEST: ALARM — a scale-relative anomalously small "
          "representative exists; the route's kill condition may be firing.")
    sys.exit(1)
print("POWERED KILL TEST: NO ALARM — every windowed minimum sits within "
      f"{alarm:.1f} bits of the equidistribution prediction across all "
      f"{M} cells. This is a test with power: an anomaly of the shape the "
      "route's kill condition names would have tripped it.")
sys.exit(0)
