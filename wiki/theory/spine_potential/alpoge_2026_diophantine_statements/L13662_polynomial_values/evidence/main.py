#!/usr/bin/env python3
"""Structural and instance checks for L13662 (PolynomialValues)."""

from __future__ import annotations

import math
import sys

from tools import Checker, evidence_parser


def main(argv: list[str] | None = None) -> int:
    """Run L13662 structural and instance checks."""
    parser = evidence_parser(
        'Check L13662: quadratic sector packings and Landau density on x^2+y^2.'
    )
    args = parser.parse_args(argv)
    n_lim = 500 if args.quick else 2000

    chk = Checker()

    # 1. Exact quadratic sector packings on {(x, y) in N^2 : y <= k * x} for k = 1, 2, 3
    # f_k(x, y) = k * x * (x - 1) / 2 + x + y
    pack_ok = True
    for k in (1, 2, 3):
        vals: list[int] = []
        for x in range(20):
            for y in range(k * x + 1):
                vals.append((k * x * (x - 1)) // 2 + x + y)
        if sorted(vals) != list(range(len(vals))):
            pack_ok = False
    chk.check(
        'Non-vacuity: degree-2 polynomials f_k(x,y) = k*x*(x-1)/2 + x + y pack y <= k*x onto N (k=1,2,3)',
        pack_ok,
    )

    # 2. Landau value-density check on f(x, y) = x^2 + y^2 for |r| <= n_lim
    max_xy = math.isqrt(n_lim)
    vals_sq = {
        x * x + y * y
        for x in range(max_xy + 1)
        for y in range(x, max_xy + 1)
        if x * x + y * y <= n_lim
    }
    ratio = len(vals_sq) * math.sqrt(math.log(n_lim)) / n_lim
    chk.check(
        f'Landau density on x^2 + y^2 up to N={n_lim}: |T| sqrt(log N) / N in (0.5, 1.5)',
        0.5 < ratio < 1.5,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
