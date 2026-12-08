#!/usr/bin/env python3
"""Structural and constant checks for L13643 (BombieriLangHypersurface)."""

from __future__ import annotations

import math
import sys

from tools import Checker, evidence_parser


def nat_log2(n: int) -> int:
    """Match Mathlib Nat.log 2 n (0 for n <= 1, floor(log_2 n) for n >= 2)."""
    return 0 if n <= 1 else n.bit_length() - 1


def main(argv: list[str] | None = None) -> int:
    """Run L13643 structural and constant checks."""
    parser = evidence_parser(
        'Check L13643: Nat.log 2 D + 2 bound and hypersurface exponents.'
    )
    args = parser.parse_args(argv)
    max_d = 100 if args.quick else 500

    chk = Checker()

    # 1. Nat.log 2 D + 2 > 1 + ln D for all D >= 1 (since floor(log_2 D) + 1 >= log_2 D >= ln D)
    log_ok = nat_log2(0) + 2 == 2 and all(
        nat_log2(disc) + 2 > 1.0 + math.log(disc) for disc in range(1, max_d + 1)
    )
    chk.check(
        f'Discriminant log bound: Nat.log 2 D + 2 > 1 + ln D for 1 <= D <= {max_d} and equals 2 at D=0',
        log_ok,
    )

    # 2. Inner exponent factor at d = 1, D = 1: 20*(1+1)^2 * (1*G*2 + 1) = 80*(2G + 1)
    g_toy = 5
    exp_with_forms = 20 * ((1 + 1) ** 2) * (1 * g_toy * (nat_log2(1) + 2) + 1)
    exp_from_eqns = 20 * ((1 + 1) ** 2) * (g_toy * (nat_log2(1) + 2) + 1)
    chk.check(
        'At d=1, D=1, OneHypersurface and OneHypersurfaceOver inner factors match (80*(2G+1))',
        exp_with_forms == exp_from_eqns == 80 * (2 * g_toy + 1),
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
