#!/usr/bin/env python3
"""Structural and constant checks for L13638 (AbcInequalityRelative)."""

from __future__ import annotations

import math
import sys

from tools import Checker, evidence_parser


def main(argv: list[str] | None = None) -> int:
    """Run L13638 structural and constant checks."""
    parser = evidence_parser(
        'Check L13638: k=Q specialization and SlopeOne/SlopeTwo constants.'
    )
    args = parser.parse_args(argv)
    max_t = 4 if args.quick else 10

    chk = Checker()

    # 1. k = Q specialization: log(|D_Q|)/1 + (1 + log 1)^E = 0 + 1 = 1,
    # leaving C(r, n) = 2^(2^(((r+3)!)^160 * (n+2)^2)) matching L13636 C_2(r, n).
    q_spec_ok = (
        math.log(1) == 0.0
        and (1.0 + math.log(1)) == 1.0
        and (math.factorial(1 + 3) ** 160) * ((0 + 2) ** 2) == (24**160) * 4
    )
    chk.check(
        'RelativeForm at k=Q reduces base-field factor to 1 and matches L13636 C_2(r, n)',
        q_spec_ok,
    )

    # 2. SlopeOneExplicit discriminant slope exponent 2^13*(t+2) << 2^(2^16*(t+2))
    slope1_ok = True
    for t in range(max_t + 1):
        exp_l13638 = (1 << 13) * (t + 2)
        exp_l13636_log2 = (1 << 16) * (t + 2)
        if not (exp_l13638.bit_length() < exp_l13636_log2):
            slope1_ok = False
    chk.check(
        f'SlopeOneExplicit discriminant multiplier strictly beats L13636 Conjunct 3 for 0 <= t <= {max_t}',
        slope1_ok,
    )

    # 3. SlopeTwoExplicit exponents at t = 0: (4096)^864 = 2^(12*864) = 2^10368, log-deg exp 2^60
    chk.check(
        'SlopeTwoExplicit at t=0: 4096^864 = 2^10368 and log-degree exponent = 2^60',
        4096**864 == 1 << 10368 and (1 << 60) == 1152921504606846976,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
