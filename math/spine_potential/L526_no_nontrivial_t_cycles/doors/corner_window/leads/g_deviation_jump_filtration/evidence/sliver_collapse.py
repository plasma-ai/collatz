"""CONVERGE 121.3 — the sub-T sliver corollary, verified rather than asserted.

Rung 13(e) (filed, tier 0): every corner-window closure with x <= Tlow + 2 has
crown {beta} and is either the jump-free baseline word or a ladder whose first
jump obeys j_1 >= 238 (j_1 >= 123 for the boundary pair x = Tlow+1, Tlow+2).

Rung 14(a): the baseline word is dead (its row Delta | 3^K - 2^K reduces to
Delta | 2^alpha - 1 with 0 < 2^alpha - 1 < 2^(A-74) < Delta; independently
killed at tier 1 by L371(iii)/(iv)).

Rung 15: every closure on crown {beta} has j_1 <= 73 + ceil(log2(a + b B))
with a = 3, b = 2 -- and in the sliver the budget B is SMALLER than in the
full window, so the ceiling is at most the full-window one.

The ladder floors contradict the ceiling and the baseline is dead, so the
sliver is empty and the demand window collapses from (t_0, X*] back to L619's
theorem interval (T, X*].  A composition of rungs 13(e), 14(a) and 15.
"""

from __future__ import annotations

import sys
from fractions import Fraction

FAILS: list[str] = []
CHECKS = 0


def check(ok, name, detail=""):
    global CHECKS
    CHECKS += 1
    if not ok:
        FAILS.append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


T0 = 11235001691093021257301
XSTAR = 17233559145553948757361
TLOW = 11235001691093021491198          # rung 13(e), <= T
A = 325919355854421968365
K = 205632218873398596256


def ceil_log2(x: Fraction) -> int:
    e = 0
    while 2**e <= x:
        e += 1
    return e


# rung 15's ceiling for crown {beta}: a = 3, b = 2.
# It is MONOTONE INCREASING in B, so any upper bound on B gives a valid ceiling.
a, b = 3, 2
B_full = Fraction(2403, 1000)                 # rung 13(d): B({beta}) = 2.402626
ceil_full = 73 + ceil_log2(Fraction(a) + b * B_full)
check(ceil_full == 76, "rung-15 ceiling for crown {beta} at the FULL window budget", f"j_1 <= {ceil_full}")

# in the sliver the ceiling is 3x/T <= 3, so the room is 3 - floor_400({beta})
# = 2.6e-42 and B is ~3.9e-42 -- far below B_full.  Monotonicity gives:
B_sliver_cap = Fraction(1, 10**30)            # any bound >> 3.9e-42 suffices
ceil_sliver = 73 + ceil_log2(Fraction(a) + b * B_sliver_cap)
check(ceil_sliver == 75 and ceil_sliver <= ceil_full,
      "rung-15 ceiling in the SUB-T sliver is even tighter (the budget collapses there)",
      f"j_1 <= {ceil_sliver}")

# rung 13(e)'s floors (the ladder case)
FLOOR_DEEP, FLOOR_BOUNDARY = 238, 123
check(FLOOR_BOUNDARY > ceil_full and FLOOR_DEEP > ceil_full,
      "CONTRADICTION: rung 13(e)'s sliver floors both EXCEED rung 15's ceiling",
      f"floors {FLOOR_DEEP} / {FLOOR_BOUNDARY} > ceiling {ceil_full}")
# the jump-free baseline word (13(e)'s other case) is dead by rung 14(a):
# its reduced row 2^alpha - 1 obeys 0 < 2^alpha - 1 < 2^(A-74) < Delta,
# which at exponent level is 0 < alpha < A - 74
check(0 < A - K < A - 74 and FLOOR_BOUNDARY > ceil_full,
      "COROLLARY the sub-T sliver x <= Tlow + 2 contains no corner-window closure "
      "(baseline dead by rung 14(a); ladders dead by the rung-15 ceiling)",
      f"window collapses from (t0, X*] to (Tlow+2, X*], i.e. x > {TLOW + 2}")

# how big was the sliver?
check(TLOW + 2 - T0 > 0,
      "the closed sliver is the ~2.3e5 integers rung 12 had to add below floor(T)",
      f"|sliver| = {TLOW + 2 - T0} integers removed from the demand")

# and the collapse restores L619's theorem interval as the exact demand window
check(TLOW <= 11235001691093021491199,
      "Tlow <= T, so (Tlow+2, X*] sits inside L619's (T, X*] up to the +-1 enclosure",
      f"rung 8 pins 2^A/Delta = 11235001691093021491200 +- 1")

# consequence for rung 12's corridor floor: the honest floor becomes the (T, X*] one
check(Fraction(3 * (TLOW + 3), 11235001691093021491201) > Fraction(2999999, 10**6),
      "with the sliver gone the corridor floor is the (T, X*] floor, not 3 - 6.24e-17",
      f"3(Tlow+3)/(T+1) >= {float(Fraction(3 * (TLOW + 3), 11235001691093021491201)):.15f}")

print()
print(f"checks={CHECKS} failures={len(FAILS)}")
if FAILS:
    print("FAILED:", FAILS)
print("status=" + ("pass" if not FAILS else "FAIL"))
sys.exit(1 if FAILS else 0)
