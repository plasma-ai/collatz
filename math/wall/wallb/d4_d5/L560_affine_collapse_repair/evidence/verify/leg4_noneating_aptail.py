#!/usr/bin/env python3
"""Leg 4 -- statement (iii): CRT non-eating and AP-tail survival instances.

Each of the five layer types, written base + step * w with step a
2-power (bases derived by modular solving as in leg 2), meets every
residue class mod odd M exactly once over any M consecutive w -- checked
over UNALIGNED w-intervals [w0, w0 + M), not just w in [0, M), for
M in {3, 5, 7, 9, 15}. AP-tail instances: exact counts of
{x == a mod M, x* <= x < N} sit in the 1/M band and are strictly
positive; and for a concrete density-0 set (the perfect squares) every
layer keeps members above thresholds through 10^12 -- the finite face of
Lemmas 10-11. The arbitrary-E implication itself is structural and NOT
machine-checkable; it is verified at the proof level in the report.

WOULD-FAIL INPUTS: a layer with step sharing a factor with M (e.g. step
6) fails the exact-once check at M = 3; an empty tail (count 0) at any
threshold fails positivity; a square-only tail would fail the density-0
probe.

Exact integer/Fraction arithmetic; no floats, no sampling.
Rerun: python3 leg4_noneating_aptail.py   (exit 0 iff the leg passes)
"""

import sys
from fractions import Fraction
from math import isqrt

ODD_MODULI = (3, 5, 7, 9, 15)


def specs(t: int) -> tuple[tuple[int, int], ...]:
    """(base, step) for the five layer types at K = 1, derived by solving."""
    z = (pow(3, -1, 1 << (t + 2)) * ((1 << (t + 1)) - 1)) % (1 << (t + 2))
    return (
        ((1 << t) - 1, 1 << (t + 1)),   # CLIMB layer
        (1 << t, 1 << (t + 1)),         # DESC layer
        (2 * ((1 << t) - 1), 1 << (t + 2)),   # JUMP_X1 layer at K = 1
        (z, 1 << (t + 2)),              # JUMP_X layer at K = 1
        (2 * z, 1 << (t + 3)),          # EVEN3X1 member layer (corrected)
    )


def main() -> int:
    for t in (3, 5, 7, 9, 11):
        for base, step in specs(t):
            for m in ODD_MODULI:
                for w0 in (0, 10 ** 6 + 1, 2 ** 30 + 5):
                    hits = sorted((base + step * w) % m
                                  for w in range(w0, w0 + m))
                    if hits != list(range(m)):
                        print(f'FAIL: not exact 1/{m} shares at t={t}, '
                              f'step={step}, w0={w0}')
                        return 1
    # AP-tail: exact count band and positivity on unaligned tails
    for m, x_star, n in ((7, 10 ** 5 + 3, 10 ** 5 + 70007),
                         (15, 2 ** 20 + 9, 2 ** 20 + 150001)):
        for a in range(m):
            count = sum(1 for x in range(x_star, n) if x % m == a)
            if abs(Fraction(count) - Fraction(n - x_star, m)) > 1 or count <= 0:
                print(f'FAIL: AP-tail band at (m, a) = ({m}, {a})')
                return 1
    # density-0 probe: the squares miss layer members above every threshold
    for exp in range(3, 13):
        threshold = 10 ** exp
        for base, step in specs(7):
            found = None
            w = (threshold - base) // step + 1
            for _ in range(64):
                x = base + step * w
                if x > threshold and isqrt(x) ** 2 != x:
                    found = x
                    break
                w += 1
            if found is None:
                print(f'FAIL: no non-square member above 10^{exp}, '
                      f'step={step}')
                return 1
    print('leg4 PASS: exact 1/M shares on unaligned w-intervals for all five '
          'layer types, M in {3,5,7,9,15}; AP-tail counts positive in the '
          '1/M band; layers keep non-square members above 10^3..10^12')
    return 0


if __name__ == '__main__':
    sys.exit(main())
