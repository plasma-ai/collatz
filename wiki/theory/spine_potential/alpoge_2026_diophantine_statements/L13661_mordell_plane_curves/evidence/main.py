#!/usr/bin/env python3
"""Structural and small-instance checks for L13661 (MordellPlaneCurves.lean)."""

from __future__ import annotations

import sys

from tools import Checker, evidence_parser


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13661 and return process exit code."""
    parser = evidence_parser(
        'Check L13661 (MordellPlaneCurves.lean) max-form and Klein quartic sanity.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. max(a, b) <= B iff (a <= B and b <= B).
    max_ok = all(
        (max(a, b) <= bound) == (a <= bound and b <= bound)
        for a in (0, 1, 5)
        for b in (0, 2, 5)
        for bound in (0, 3, 5)
    )
    chk.check('max(h(x), h(y)) <= B matches L13648 coordinatewise bound', max_ok)

    # 2. Klein quartic G(X, Y) = X^3 Y + Y^3 + X = 0 (delta = 4, g = 3, eta = 0).
    x0, y0 = 0, 0
    g_val = (x0**3) * y0 + (y0**3) + x0
    gx = 3 * (x0**2) * y0 + 1
    gy = (x0**3) + 3 * (y0**2)
    klein_ok = g_val == 0 and (gx, gy) == (1, 0) and (4 - 1) * (4 - 2) // 2 == 3
    chk.check(
        'Klein quartic X^3 Y + Y^3 + X = 0 (delta=4, g=3) smooth at rational point (0, 0)',
        klein_ok,
    )

    # 3. Base floor 15 * delta * [K:Q] >= 60 for delta >= 4, [K:Q] >= 1.
    floor_ok = all(15 * delta * d >= 60 for delta in range(4, 10) for d in range(1, 5))
    chk.check('Base 15 * delta * [K:Q] >= 60 for all delta >= 4, [K:Q] >= 1', floor_ok)

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
