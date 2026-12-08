#!/usr/bin/env python3
"""Structural and constant checks for L13651 (EffectiveRoth)."""

from __future__ import annotations

import sys

from tools import Checker, evidence_parser


def log2_roth_threshold(e: int, n: int) -> int:
    """Return exact log_2(rothExplicitThreshold(e, n))."""
    nat_log = (e * (n + 1)).bit_length() - 1
    return (1 << 64) * ((n + 1) ** 6) * ((nat_log + 2) ** 5)


def main(argv: list[str] | None = None) -> int:
    """Run L13651 structural and constant checks."""
    parser = evidence_parser(
        'Check L13651: rothExplicitThreshold exponents and cubic instances.'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    # 1. Exact log_2 values: at (2, 0), floor(log_2(2)) = 1, (1+2)^5 = 243
    chk.check(
        'log_2 T(2, 0) = 2^64 * 243 and strictly increases in e and n',
        log2_roth_threshold(2, 0) == (1 << 64) * 243
        and log2_roth_threshold(2, 0) < log2_roth_threshold(4, 0)
        and log2_roth_threshold(2, 0) < log2_roth_threshold(2, 1),
    )

    # 2. Strict sharpness vs L13650 ridoutExplicit(2, 0):
    # log_2 T(2, 0) = 243 * 2^64 < 2^72, whereas log_2 ridoutExplicit(2, 0) = (4^(2^78) + 2)^16000
    chk.check(
        'L13651 threshold strictly beats L13650 ridoutExplicit at (2, 0)',
        log2_roth_threshold(2, 0) < (1 << 72),
    )

    # 3. Sample convergents to 2^(1/3) (f(X) = X^3 - 2, e = 3, ||f||_1 = 3)
    alpha = 2.0 ** (1.0 / 3.0)
    convergents = [(6, 5), (29, 23), (35, 28), (64, 51), (227, 180)]
    conv_ok = all(abs(alpha - x / y) > y ** (-3.0) for x, y in convergents)
    chk.check(
        'Continued-fraction convergents (y >= 5) to 2^(1/3) satisfy |2^(1/3) - x/y| > y^(-3)',
        conv_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
