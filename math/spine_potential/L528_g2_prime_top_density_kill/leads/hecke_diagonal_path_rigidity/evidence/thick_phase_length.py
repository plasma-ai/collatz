#!/usr/bin/env python3
"""Finite terminating-orbit demonstration of the receiver's thick times.

The computation uses exact integers and ``Fraction`` to locate the last time
with m^R >= 1/2 on seven specified orbits which reach 1.  The only gated fact
is that the displayed time precedes termination.  It deliberately makes no
``O(log n)`` prediction and supplies no evidence about a divergent orbit.
"""

from fractions import Fraction
import math


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def gauss(b1: tuple[int, int], b2: tuple[int, int]):
    dot = lambda u, v: u[0] * v[0] + u[1] * v[1]
    while True:
        if dot(b1, b1) > dot(b2, b2):
            b1, b2 = b2, b1
        n1 = dot(b1, b1)
        if n1 == 0:
            return b1, b2
        num = dot(b1, b2)
        mu = (2 * num + n1) // (2 * n1) if num >= 0 else -((-2 * num + n1) // (2 * n1))
        c = (b2[0] - mu * b1[0], b2[1] - mu * b1[1])
        if dot(c, c) >= dot(b2, b2):
            return b1, b2
        b2 = c


def lam1(c: int, M: int) -> int:
    if M == 1:
        return 1
    b1, b2 = gauss((c % M, 1), (M, 0))
    best = min(max(abs(b1[0]), abs(b1[1])), max(abs(b2[0]), abs(b2[1])))
    A = b1[0] ** 2 + b1[1] ** 2
    C = b2[0] ** 2 + b2[1] ** 2
    d2 = M * M
    lv = math.isqrt((2 * best * best * A) // d2) + 1
    lu = math.isqrt((2 * best * best * C) // d2) + 1
    for u in range(-lu, lu + 1):
        for v in range(-lv, lv + 1):
            x = u * b1[0] + v * b2[0]
            y = u * b1[1] + v * b2[1]
            if x or y:
                best = min(best, max(abs(x), abs(y)))
    return best


CHECKS = 0
FAILURES: list[str] = []
print("SEED  bit_length  last_thick_k(m^R>=1/2)  stopping_time")
for seed in (27, 703, 26623, 626331, 837799, 1554201293567, 2110408307415):
    x, a, k = seed, 0, 0
    last = -1
    while x != 1:
        M = 3**a
        if a > 0 and Fraction(lam1(x % M, M) ** 2, M) >= Fraction(1, 4):
            last = k
        a += x & 1
        x = T(x)
        k += 1
    CHECKS += 1
    if not last < k:
        FAILURES.append(f"thick_time_not_before_termination_{seed}")
    print(f"{seed:>14} {seed.bit_length():>11} {last:>25} {k:>14}")

print()
print(f"CHECKS {CHECKS}")
print(f"FAILURES {len(FAILURES)}")
print("RESULT THICK_PHASE_DEMONSTRATION_ONLY" if not FAILURES else "RESULT FAIL")
