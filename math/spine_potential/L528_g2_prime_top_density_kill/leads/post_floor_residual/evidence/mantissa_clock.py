#!/usr/bin/env python3
"""Evidence for the datum-collapse section: the mantissa-clock two-sided
bound 2^-(V+1) A <= m_{k1}/m_{k0} <= 2^(V+1) P A at bounded-depth pairs
(V = 2) on real orbits, exact Fractions -- plus a negative control that
must fire: the same bound with the 2^(V+1) factors dropped violates.

Exit 0 iff the bound holds on every collected pair, the sample is
nontrivial, and the dropped-factor control fires.
"""
import sys
from fractions import Fraction

FAIL = 0
def check(ok, msg):
    global FAIL
    if not ok:
        FAIL += 1
    print(("PASS " if ok else "FAIL ") + msg)

V = 2
LO = Fraction(1, 2 ** (V + 1))
HI = Fraction(2 ** (V + 1))

pairs = 0
violations = 0
control_fires = 0
for x0 in range(3, 2002, 2):
    x = x0
    O = 0
    N = 0
    Pf = Fraction(1)
    prev = None  # (m, O, N, Pf)
    for _ in range(80):
        d = 0
        y = x + 1
        while y % 2 == 0:
            y //= 2
            d += 1
        if d <= V:
            if prev is not None:
                m0, O0, N0, P0 = prev
                A = Fraction(3 ** (O - O0), 2 ** (N - N0))
                Pseg = Pf / P0
                r = Fraction(y, m0)
                pairs += 1
                if not (LO * A <= r <= HI * Pseg * A):
                    violations += 1
                if not (A <= r <= Pseg * A):
                    control_fires += 1  # bound without the 2^(V+1) factor
            prev = (y, O, N, Pf)
        if x % 2:
            Pf *= 1 + Fraction(1, 3 * x)
            x = (3 * x + 1) // 2
            O += 1
        else:
            x //= 2
        N += 1

check(pairs > 20000, f"collected {pairs} bounded-depth pairs (V = {V}) on real orbits")
check(violations == 0, f"two-sided bound 2^-(V+1) A <= m'/m <= 2^(V+1) P A: {violations} violations")
check(control_fires > 0, f"negative control (factor dropped) fires: {control_fires} violations without 2^(V+1)")

print()
if FAIL == 0:
    print("MANTISSA_CLOCK_PASS")
    sys.exit(0)
print(f"MANTISSA_CLOCK_FAIL failures={FAIL}")
sys.exit(1)
