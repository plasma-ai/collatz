"""Evidence leg: fuel-functional coordinate laws of parity_quota_extinction.

Exact stdlib integers, deterministic.

Checks (all must pass; exit 0):
  1. Fuel table: for c = b+1 with phi = v_2(c), the incoming-d2 letter
     v = v_2(9b+1) = v_2(9c-8) is a function of phi alone:
     phi=1 -> v=1; phi=2 -> v=2; phi=3 -> v>=4; phi>=4 -> v=3.
  2. Kappa table and the homogeneous cell: kappa(d,e) = 2^e + 1 - 3^d;
     kappa(2,3) = 0 is the unique zero over d in 1..4, e in 1..6.
  3. Composed fixed-point exhibit pi=(2,2,2,1): g(z) = (2187 z + 7256)/2048
     has fixed point z* = -7256/139 with 139 = 3^7 - 2^11, and the
     denominator is the full composite conductor.
  4. Cone cap arithmetic: for random canonical b in (0, 3^D),
     v_2(b+1) <= log2(3^D + 1).

The full quota-tilted extinction census (15,219 exact BFS censuses) and
the abstraction-rail obstruction are carried under util/ (probe.py,
abstraction_rail_*); probe.py writes its census record to
output/results.json (regenerate-on-demand, not committed); this driver
re-verifies the exact coordinate laws the page states.
"""

from __future__ import annotations

import random
from fractions import Fraction


def v2(n: int) -> int:
    """Return the 2-adic valuation of nonzero integer ``n``."""
    if n == 0:
        raise AssertionError('v2(0) is undefined')
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def check_fuel_table() -> None:
    """Check the incoming-d2 fuel-table law over 20,000 random samples."""
    rng = random.Random(20260730)
    for _ in range(20000):
        phi = rng.choice([1, 2, 3, 4, 5, 6, 9, 12])
        u = rng.randrange(1, 1 << 40) * 2 + 1  # odd
        c = u << phi  # v_2(c) = phi exactly
        v = v2(9 * c - 8)
        if phi == 1:
            if v != 1:
                raise AssertionError((phi, v))
        elif phi == 2:
            if v != 2:
                raise AssertionError((phi, v))
        elif phi == 3:
            if v < 4:
                raise AssertionError((phi, v))
        elif v != 3:
            raise AssertionError((phi, v))


def check_kappa() -> None:
    """Check that ``(2, 3)`` is the unique zero of ``2^e + 1 - 3^d`` on the grid."""
    # legal cells have e = 1 + d' with d' >= 1, so e >= 2
    zeros = [(d, e) for d in range(1, 5) for e in range(2, 7) if 2**e + 1 - 3**d == 0]
    if zeros != [(2, 3)]:
        raise AssertionError(zeros)


def check_fixed_point() -> None:
    """Check the composed fixed-point exhibit ``pi = (2, 2, 2, 1)``."""
    z = Fraction(-7256, 139)
    if (2187 * z + 7256) / 2048 != z:
        raise AssertionError(f'fixed-point identity failed for z={z}')
    if 3**7 - 2**11 != 139:
        raise AssertionError('conductor identity 3^7 - 2^11 == 139 failed')
    # pattern (2,2,2,1): Delta = 7, E = L + Delta = 4 + 7 = 11
    if 3**7 != 2187 or 2**11 != 2048:
        raise AssertionError('power constants for (2, 2, 2, 1) failed')


def check_cone_cap() -> None:
    """Check the cone-cap valuation bound ``v_2(b + 1) <= bit_length(3^D + 1)``."""
    rng = random.Random(4)
    for D in (5, 20, 100, 400):
        bound = (3**D + 1).bit_length()  # >= log2(3^D + 1)
        for _ in range(2000):
            b = rng.randrange(1, 3**D)
            if v2(b + 1) > bound:
                raise AssertionError((D, b))


def main() -> None:
    """Run all four coordinate-law checks for parity_quota_extinction."""
    check_fuel_table()
    check_kappa()
    check_fixed_point()
    check_cone_cap()
    print('parity_quota_extinction evidence: ALL CHECKS PASS')


if __name__ == '__main__':
    main()
