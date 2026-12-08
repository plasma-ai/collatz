#!/usr/bin/env python3
"""Structural and small-instance checks for L13648 (EffectiveMordell.lean)."""

from __future__ import annotations

import math
import sys

from tools import Checker, evidence_parser


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13648 and return process exit code."""
    parser = evidence_parser(
        'Check L13648 (EffectiveMordell.lean) genus floor and small-curve sanity.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Arithmetic genus (delta - 1)(delta - 2)/2 >= 2 forces delta >= 4.
    low_deg_ok = all((delta - 1) * (delta - 2) // 2 <= 1 for delta in (1, 2, 3))
    deg4_genus = (4 - 1) * (4 - 2) // 2
    base_min = 15 * 4 * 1
    chk.check(
        'Genus >= 2 forces plane degree delta >= 4 (genus 3 at delta = 4) and 15*delta*d >= 60',
        low_deg_ok and deg4_genus == 3 and base_min == 60,
    )

    # 2. Fermat quartic X^4 + Y^4 - 1 = 0 (delta = 4, g = 3, H = 0, Delta_Q = 1).
    pts = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    fermat_ok = all(x**4 + y**4 - 1 == 0 for x, y in pts)
    chk.check('Fermat quartic X^4 + Y^4 = 1 rational points verified', fermat_ok)

    # 3. Log-scale positivity and monotonicity of the explicit bound exponents.
    exp1 = 2 * 10**9
    exp2 = 4 * 10**16
    log_ok = all(
        exp2 * d * math.log(15 * delta * d) > exp1 * d * math.log(15 * delta * d) > 0
        for delta in (4, 5, 6)
        for d in (1, 2, 3)
    )
    chk.check(
        'Bound exponents 2*10^9*d < 4*10^16*d strictly positive for delta >= 4, d >= 1',
        log_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
