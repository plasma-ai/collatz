#!/usr/bin/env python3
"""Structural and small-instance checks for L13658 (FueterPolyaExplicit.lean)."""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def tower(height: int, z: int) -> int:
    """Compute base-2 exponential tower(height, z) for small inputs."""
    val = z
    for _ in range(height):
        val = 1 << val
    return val


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13658 and return process exit code."""
    parser = evidence_parser(
        'Check L13658 (FueterPolyaExplicit.lean) tower and small-grid injectivity.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Small tower checks: tower(4, 0) = 16, tower(5, 0) = 65536.
    tower_ok = (
        tower(0, 421) == 421
        and tower(1, 0) == 1
        and tower(4, 0) == 16
        and tower(5, 0) == 65536
    )
    chk.check('Tower base values tower(4, 0) = 16, tower(5, 0) = 65536', tower_ok)

    # 2. 3-adic valuation obstruction: v_3(x^n) = 0 mod n != 1 mod n = v_3(3 y^n).
    val_ok = all((1 % n) != 0 for n in (3, 5, 7, 11, 13, 101))
    chk.check(
        '3-adic valuation obstruction rules out axis collisions (x, 0) vs (0, y)',
        val_ok,
    )

    # 3. Small-grid rational injectivity for odd n in {5, 7}; negative controls n = 2, 3, 4 collide.
    rats = sorted({Fraction(p, q) for p in range(-4, 5) for q in range(1, 5)})
    odd_ok = True
    for n in (5, 7):
        seen: set[Fraction] = set()
        for x in rats:
            xn = x**n
            for y in rats:
                v = xn + 3 * (y**n)
                if v in seen:
                    odd_ok = False
                    break
                seen.add(v)
            if not odd_ok:
                break
    n3_fail = (
        (Fraction(-3) ** 3 + 3 * Fraction(2) ** 3)
        == (Fraction(-3, 2) ** 3 + 3 * Fraction(1, 2) ** 3)
        == Fraction(-3)
    )
    even_fail = all(
        (Fraction(1) ** n + 3 * Fraction(1) ** n)
        == (Fraction(-1) ** n + 3 * Fraction(1) ** n)
        for n in (2, 4)
    )
    chk.check(
        f'x^n + 3 y^n injective on {len(rats)}x{len(rats)} grid for odd n in {{5,7}}; n in {{2,3,4}} collide',
        odd_ok and n3_fail and even_fail,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
