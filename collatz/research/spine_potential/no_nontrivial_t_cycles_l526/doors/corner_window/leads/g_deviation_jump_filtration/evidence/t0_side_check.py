#!/usr/bin/env python3
# 121.1 RESOLVE — N8 addendum: decide the side of t0*(1-nu) vs 1 at depth.
# Same series machinery as n8_window_mass.py, deeper (ln2: 140 terms,
# ln(3/2): 100 terms), and a 3-term exp enclosure. Pure stdlib, exact.
# Re-run: python3 t0_side_check.py   (exit 0, prints the decided side)
from fractions import Fraction as F
import sys
sys.set_int_max_str_digits(1000000)

def atanh_enc(ix, n):
    x = F(1, ix); x2 = x * x; s = F(0); p = x
    for k in range(n): s += p / (2 * k + 1); p *= x2
    return s, s + p / ((2 * n + 1) * (1 - x2))

LN2 = [2 * e for e in atanh_enc(3, 140)]
L32 = [2 * e for e in atanh_enc(5, 100)]
LN3 = [LN2[0] + L32[0], LN2[1] + L32[1]]
ELLlo, ELLhi = LN3[0] / LN2[1], LN3[1] / LN2[0]
A = 325919355854421968365; K = 205632218873398596256
T0 = 11235001691093021257301
DL, DH = A - K * ELLhi, A - K * ELLlo
YL, YH = DL * LN2[0], DH * LN2[1]
NUlo = 1 - YH + YH * YH / 2 - YH ** 3 / 6      # e^-y >= 1-y+y^2/2-y^3/6
NUhi = 1 - YL + YH * YH / 2                    # e^-y <= 1-y+y^2/2
om_lo, om_hi = 1 - NUhi, 1 - NUlo
dlo, dhi = T0 * om_lo - 1, T0 * om_hi - 1
assert (dlo > 0) == (dhi > 0), "side not decided at this depth"
assert dhi < 0, "expected t0*(1-nu) < 1"
floor_lo = 2 * (T0 + 1) * om_lo                # x >= t0+1 (integer window)
print(f"t0*(1-nu)-1 in [{float(dlo):.6e}, {float(dhi):.6e}]  (decided: NEGATIVE)")
print(f"2^A/Delta in [{float(1/om_hi):.1f}, {float(1/om_lo):.1f}]  vs t0={T0}")
print(f"corridor floor minus 2: {float(floor_lo - 2):.6e} (exact-Fraction verdicts below)")
assert floor_lo > 2 - F(1, 10 ** 22)
assert floor_lo < 2
print("2 - 1e-22 < floor < 2: CONFIRMED")
print("status=pass")
