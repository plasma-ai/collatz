#!/usr/bin/env python3
"""Exact constant and rational-orbit checks for L13580 ((V2) gap floor).

Checks:

1. 100-digit Decimal checks that 4 > 2/(alpha - 1), (S_(m+1) + m)/alpha^m
   is maximized at m = 4 with value < 3.073 and strictly decreasing for
   m >= 4, and log2(9/30.73)/log2(alpha) > -2.67 > -3.
2. Exact integer-orbit verification of clauses (1) and (2) across reduced
   rationals y_0 = P_0/q satisfying (V2) on N = ceil(10*(1 + log2 P_0))
   steps (and N = 400 steps).

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13580_v2_subexponential_gap_floor/evidence/main.py
"""

from __future__ import annotations

import math
import sys
from decimal import Decimal, localcontext

from tools import Checker, evidence_parser


def log2_dec(x: Decimal) -> Decimal:
    """Return log2(x) in the active Decimal context."""
    return x.ln() / Decimal(2).ln()


def pow_dec(base: Decimal, exponent: Decimal) -> Decimal:
    """Return base**exponent for positive Decimal base."""
    return (exponent * base.ln()).exp()


def check_constants(checker: Checker) -> None:
    """Verify the analytic supremum and additive offset in 100-digit Decimal."""
    with localcontext() as ctx:
        ctx.prec = 100
        alpha = log2_dec(Decimal(3))
        log2_alpha = log2_dec(alpha)
        c0_prime = Decimal(1) / (alpha - Decimal(1))

        vals = [
            (
                (pow_dec(alpha, Decimal(m + 1)) - Decimal(1)) / (alpha - Decimal(1))
                + Decimal(m)
            )
            / pow_dec(alpha, Decimal(m))
            for m in range(1, 205)
        ]
        max_val = max(vals)
        argmax_m = vals.index(max_val) + 1
        strictly_dec = all(vals[m] < vals[m - 1] for m in range(4, 200))
        checker.check(
            '(S_(m+1) + m)/alpha^m attains its maximum at m = 4 (< 3.073) and decreases strictly for m >= 4',
            Decimal(4) > Decimal(2) / (alpha - Decimal(1))
            and (Decimal(5) - c0_prime) < alpha * (Decimal(4) - c0_prime)
            and argmax_m == 4
            and max_val < Decimal('3.073')
            and strictly_dec,
        )

        offset = log2_dec(Decimal(9) / Decimal('30.73')) / log2_alpha
        checker.check(
            'additive offset log2(9/30.73)/log2(alpha) > -2.67 > -3',
            offset > Decimal('-2.67') > Decimal(-3),
        )


def step_v2_and_count_gaps(p0: int, q: int, n_steps: int) -> tuple[bool, int]:
    """Run n_steps of T on y_0 = p0/q; return (v2_holds, gap_count)."""
    cur = p0
    in_gap = False
    gaps = 0
    for _ in range(n_steps):
        tz = (cur & -cur).bit_length() - 1
        if (cur >> tz) < q:
            return False, 0
        if (cur & 1) == 0:
            cur = 3 * (cur >> 1)
            in_gap = False
        else:
            if not in_gap:
                gaps += 1
                in_gap = True
            cur = (cur + q) >> 1
    return True, gaps


def check_orbits(checker: Checker, quick: bool) -> None:
    """Verify clauses (1) and (2) across reduced (V2) positive rationals."""
    p_lim = 64 if quick else 160
    alpha = math.log2(3)
    log2_alpha = math.log2(alpha)
    v2_tested = 0
    all_ok = True

    for q in range(1, p_lim, 2):
        for p0 in range(q + 1, p_lim + 1):
            if math.gcd(p0, q) != 1:
                continue
            for n_steps in (math.ceil(10.0 * (1.0 + math.log2(p0))), 400):
                v2_ok, gaps = step_v2_and_count_gaps(p0, q, n_steps)
                if not v2_ok:
                    continue
                v2_tested += 1
                if p0 < 2 * q or gaps < 1:
                    all_ok = False
                l0 = math.log2(p0 / q)
                rhs = math.log2(n_steps / l0) / log2_alpha - 3.0
                if not (gaps > rhs):
                    all_ok = False

    checker.check(
        f'all {v2_tested} tested (V2) rational orbits satisfy y_0 >= 2, m >= 1, and clause (2)',
        v2_tested > 0 and all_ok,
    )


def main() -> int:
    """Run every check and return the Checker exit status."""
    args = evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()
    check_constants(checker)
    check_orbits(checker, quick=args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
