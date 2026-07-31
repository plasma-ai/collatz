#!/usr/bin/env python3
"""C7: symbolic translate criterion and exceptional 2-adic candidates.

The exact wrap/no-wrap split is tested at its boundary and on fixed-seed
big integers.  Fractions are represented modulo powers of two by modular
inversion, never by floating point.  ``--negative-control`` changes the
strict criterion to ``<=`` and must fail at X-hat=2^A-D.
"""

from __future__ import annotations

import argparse
import random
from fractions import Fraction

from common import Rung


def mod_fraction(value: Fraction, modulus: int) -> int:
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def criterion(rung: Rung, nu: int, nonstrict: bool = False) -> bool:
    xhat = rung.read(nu)[0]
    threshold = rung.m - rung.d
    return xhat <= threshold if nonstrict else xhat < threshold


def actual_collision(rung: Rung, nu: int) -> bool:
    return rung.read(nu)[1] == rung.read(nu + 1)[1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()

    tested = 0
    rng = random.Random(0x71A51A7E)
    for rung in (
        Rung(4, 3),
        Rung(8, 5),
        Rung(11, 1),
        Rung(65, 41),
        Rung(149, 94),
    ):
        assert rung.admissible
        inv_d = pow(rung.d, -1, rung.m)
        threshold = rung.m - rung.d
        # These three X-hat values make the strict boundary auditable.
        for xhat in (threshold - 1, threshold, threshold + 1):
            nu = xhat * inv_d % rung.m
            assert criterion(
                rung, nu, args.negative_control
            ) == actual_collision(rung, nu)
            tested += 1
        for _ in range(80):
            nu = rng.getrandbits(rung.a + 80) - rng.getrandbits(
                rung.a + 80
            )
            assert criterion(rung, nu) == actual_collision(rung, nu)
            tested += 1

    exceptional = (
        Fraction(0),
        Fraction(-1, 3),
        Fraction(-2, 3),
    )
    for a in (5, 17, 64, 127, 257):
        rung = Rung(a, 1)
        for nu in exceptional:
            residue = mod_fraction(nu, rung.m)
            assert criterion(rung, residue)
            assert actual_collision(rung, residue)

    breaker = Rung(4, 3)
    outcomes = []
    for nu in exceptional:
        residue = mod_fraction(nu, breaker.m)
        outcomes.append(criterion(breaker, residue))
    assert outcomes == [True, False, False]

    # Thus the pure (A,1) ladder leaves the three pairs, while (4,3)
    # deletes the two fractional pairs and cannot delete {0,1}.
    pairs = [
        (Fraction(0), Fraction(1)),
        (Fraction(-1, 3), Fraction(2, 3)),
        (Fraction(-2, 3), Fraction(1, 3)),
    ]
    assert all(y - x == 1 for x, y in pairs)
    print(
        "PASS tight-rung criterion:",
        tested,
        "boundary/random cases; exact candidates",
        pairs,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

