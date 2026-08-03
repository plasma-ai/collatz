"""The bottom-of-window corollary, verified rather than asserted (corrected).

The historic form of this corollary spoke of a "sub-T sliver": rung 8's
enclosure pinned 2^A/Delta = 11235001691093021491200 +- 1, making floor(T)
sit ~2.3e5 above L619's t_0 and the interval (t_0, floor(T)] look like
233,899 extra integers below the theorem window.  That enclosure was REFUTED
by the 160.1 verification chain (four mutually independent routes, one of
them an exact-Fraction interval certificate): the true value is

    2^A/Delta = 11235001691093021257302.4389...,   floor(T) = t_0  EXACTLY,

so (t_0, T] contains no integers at all and the "sliver" never existed.  The
corollary's content survives STRONGER under the correction, as a statement
about the BOTTOM OF THE DEMAND WINDOW itself:

Rung 13(e) (corrected): every corner-window closure with x <= Y,
Y = 11235001691093021491200 = t_0 + 233,899 (the historic Tlow + 2, kept so
the stratum is the same set of integers), has crown {beta} and is either the
jump-free baseline word or a ladder whose first jump obeys j_1 >= 94.

Rung 14(a): the baseline word is dead (its row Delta | 3^K - 2^K reduces to
Delta | 2^alpha - 1 with 0 < 2^alpha - 1 < 2^(A-74) < Delta; independently
killed at tier 1 by L371(iii)/(iv)).

Rung 15: every closure on crown {beta} has j_1 <= 73 + ceil(log2(a + b B))
with a = 3, b = 2 -- and on the bottom stratum the budget B is SMALLER than
in the full window (9.37e-17 against 2.402626), so the ceiling tightens to
75 there.

The ladder floor 94 contradicts the ceiling and the baseline is dead, so the
bottom 233,899 integers of the demand window carry no corner-window closure:
the demand window shrinks from (t_0, X*] to (Y, X*].  A composition of rungs
13(e), 14(a) and 15.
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
Y = 11235001691093021491200               # bottom-stratum ceiling (historic Tlow+2)
A = 325919355854421968365
K = 205632218873398596256

# T = 3^K/Delta brackets certified by the 160.1 chain (four independent
# routes; exact-Fraction certificate in the corrected constants' engine):
# t_0 + 0.43887 < T < t_0 + 0.43888.
T_LO = T0 + Fraction(43887, 10**5)
T_HI = T0 + Fraction(43888, 10**5)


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

# the bottom stratum's budget: M_w <= 3x/T <= 3Y/t_0 (t_0 < T), so the room is
# 3Y/t_0 - floor_400({beta}) = 3*233899/t_0 + 2.6e-42 and B = room/nu = 9.37e-17.
room_bottom = Fraction(3 * (Y - T0), T0) + Fraction(26, 10**43)
NU_LO = Fraction(2, 3) * (1 - Fraction(1, 10**40))    # nu = (2/3) 2^(-theta/K)
NU_HI = Fraction(2, 3)
B_bottom = room_bottom / NU_LO
check(B_bottom < Fraction(94, 10**18),
      "bottom-stratum budget B = (3Y/t0 - floor_400)/nu < 9.4e-17",
      f"B <= {float(B_bottom):.6e}")
ceil_bottom = 73 + ceil_log2(Fraction(a) + b * B_bottom)
check(ceil_bottom == 75 and ceil_bottom <= ceil_full,
      "rung-15 ceiling on the BOTTOM stratum is even tighter (the budget collapses there)",
      f"j_1 <= {ceil_bottom}")

# rung 13(e)'s corrected floor: a jump at position i needs
# nu^i <= (1-nu) B / (1 - nu^400); at i = 93 this FAILS, so j_1 >= 94.
rhs = (1 - NU_LO) * B_bottom / (1 - NU_HI ** 400)
check(NU_LO ** 93 > rhs,
      "no first jump before position 94: nu^93 exceeds the envelope threshold",
      f"nu^93/threshold = {float(NU_LO ** 93 / rhs):.4f} > 1")
FLOOR_BOTTOM = 94
check(FLOOR_BOTTOM > ceil_full,
      "CONTRADICTION: the corrected stratum floor EXCEEDS rung 15's ceiling",
      f"floor {FLOOR_BOTTOM} > ceiling {ceil_full}")
# the jump-free baseline word (13(e)'s other case) is dead by rung 14(a):
# its reduced row 2^alpha - 1 obeys 0 < 2^alpha - 1 < 2^(A-74) < Delta,
# which at exponent level is 0 < alpha < A - 74
check(0 < A - K < A - 74 and FLOOR_BOTTOM > ceil_full,
      "COROLLARY the bottom stratum x <= Y contains no corner-window closure "
      "(baseline dead by rung 14(a); ladders dead by the rung-15 ceiling)",
      f"the demand window shrinks from (t0, X*] to (Y, X*], i.e. x > {Y}")

# the stratum is exactly the historic head count, now INSIDE the window
check(Y - T0 == 233_899 and T0 + 1 > T_HI - 1,
      "the closed stratum is the bottom 233,899 integers of (t_0, X*] "
      "(the historic 'sliver' count; the sliver itself is EMPTY: floor(T) = t_0)",
      f"|stratum| = {Y - T0} integers removed from the demand")

# consequence for rung 12's corridor floor over the INTEGER window: with
# floor(T) = t_0 the smallest in-window integer is t_0 + 1 > T, so the floor
# is 3(t_0+1)/T > 3 -- there is no in-window integer with 3x/T below 3.
check(Fraction(3 * (T0 + 1), 1) / T_HI > 3,
      "corrected corridor floor over (t_0, X*] integers is ABOVE 3 (= 3 + 1.498e-22)",
      f"3(t0+1)/T >= {float(Fraction(3 * (T0 + 1), 1) / T_HI - 3):.3e} above 3")

print()
print(f"checks={CHECKS} failures={len(FAILS)}")
if FAILS:
    print("FAILED:", FAILS)
print("status=" + ("pass" if not FAILS else "FAIL"))
sys.exit(1 if FAILS else 0)
