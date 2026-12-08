#!/usr/bin/env python3
"""Structural checks for L13664 (ShafarevichVarieties.lean)."""

from __future__ import annotations

import math
import sys

from tools import Checker, evidence_parser


def is_smooth_fermat_cubic_mod_p(p: int) -> bool:
    """Exhaustively check IsSmoothForm for X_0^3 + X_1^3 + X_2^3 over F_p."""
    for x0 in range(p):
        for x1 in range(p):
            for x2 in range(p):
                if (x0, x1, x2) == (0, 0, 0):
                    continue
                f_val = (x0**3 + x1**3 + x2**3) % p
                df0 = (3 * x0 * x0) % p
                df1 = (3 * x1 * x1) % p
                df2 = (3 * x2 * x2) % p
                if f_val == 0 and df0 == 0 and df1 == 0 and df2 == 0:
                    return False
    return True


def is_smooth_binary_cubic_mod_p(p: int) -> bool:
    """Exhaustively check IsSmoothForm for X^3 - Y^3 over F_p."""
    for x in range(p):
        for y in range(p):
            if (x, y) == (0, 0):
                continue
            if (
                (x**3 - y**3) % p == 0
                and (3 * x * x) % p == 0
                and (-3 * y * y) % p == 0
            ):
                return False
    return True


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13664 and return process exit code."""
    parser = evidence_parser(
        'Check L13664 (ShafarevichVarieties.lean) IsSmoothForm and cond(S).'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Fermat cubic X_0^3 + X_1^3 + X_2^3: smooth over F_5, F_7; singular over F_3 (char | d).
    fermat_ok = (
        (not is_smooth_fermat_cubic_mod_p(3))
        and is_smooth_fermat_cubic_mod_p(5)
        and is_smooth_fermat_cubic_mod_p(7)
    )
    chk.check(
        'IsSmoothForm for X_0^3 + X_1^3 + X_2^3: singular mod 3 (char | d), smooth mod 5 and 7',
        fermat_ok,
    )

    # 2. Binary cubic X^3 - Y^3 (n=2, d=3): singular mod 3, smooth mod 5 and 7.
    bin_ok = (
        (not is_smooth_binary_cubic_mod_p(3))
        and is_smooth_binary_cubic_mod_p(5)
        and is_smooth_binary_cubic_mod_p(7)
    )
    chk.check(
        'Binary cubic X^3 - Y^3 (n=2, d=3): singular mod 3, smooth mod 5 and 7',
        bin_ok,
    )

    # 3. cond(S) = 1 + sum log N(v) + log |Delta_K| >= 1.
    cond_empty = 1.0 + math.log(1)
    cond_s = 1.0 + math.log(3) + math.log(5)
    chk.check(
        'cond(empty) = 1 and cond({3}, Q(sqrt(5))) = 1 + log 3 + log 5 > 1',
        cond_empty == 1.0 and cond_s > 1.0,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
