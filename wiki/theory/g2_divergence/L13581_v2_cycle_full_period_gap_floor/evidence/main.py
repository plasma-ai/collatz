#!/usr/bin/env python3
"""Exact constant and cycle-phase checks for L13581 (full-period (GF+) on (V2) cycles).

Checks:

1. 100-digit Decimal checks of every intermediate inequality in clause (1)
   for m = 1 (f(97) > 0, f'(K) > 0.8) and m >= 2 (107.78 + 14.3 + 17.7 =
   139.78 < 200, coefficient < 273), plus direct evaluation for m = 2..500.
2. 100-digit checks of log2(2184) < 11.1 and 1/log2(alpha) < 2, plus exact
   phase-by-phase gap counts on sample primitive (V2) cycles for m = 1..4.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/evidence/main.py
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


def check_clause1_constants(checker: Checker, quick: bool) -> None:
    """Verify every intermediate constant of clause (1) in 100-digit Decimal."""
    with localcontext() as ctx:
        ctx.prec = 100
        alpha = log2_dec(Decimal(3))
        ln2 = Decimal(2).ln()
        log2_alpha = log2_dec(alpha)
        exp_133 = Decimal(133) / Decimal(10)

        rhs1 = log2_dec(
            Decimal(1) + (Decimal(360) / ln2) * pow_dec(Decimal(97), exp_133)
        )
        deriv_lb = Decimal(1) - exp_133 / (Decimal(97) * ln2)
        checker.check(
            "m = 1 satisfies f(97) > 0 and f'(K) > 0.8 for all K >= 97",
            rhs1 < Decimal(97) and deriv_lb > Decimal('0.8'),
        )

        step_checks = (
            Decimal(1) / (alpha - Decimal(1)) < Decimal('1.71')
            and log2_dec(Decimal('1.71')) < Decimal('0.78')
            and log2_alpha < Decimal('0.665')
            and Decimal(360) / ln2 < Decimal(520)
            and log2_dec(Decimal(521)) < Decimal('9.03')
            and exp_133 * log2_dec(Decimal(100)) < Decimal('88.37')
            and exp_133 * Decimal('0.78') < Decimal('10.38')
            and exp_133 * Decimal('0.665') < Decimal('8.85')
            and Decimal('9.03') + Decimal('88.37') + Decimal('10.38')
            == Decimal('107.78')
            and Decimal('107.78') + Decimal('14.3') + Decimal('17.7')
            == Decimal('139.78')
            and Decimal('139.78') < Decimal(200)
            and exp_133 / ln2 < Decimal('19.2')
            and Decimal('14.3') / (Decimal(2) * ln2) + Decimal('8.85') < Decimal('19.2')
        )
        checker.check(
            'all intermediate m >= 2 inequalities hold with strict margin', step_checks
        )

        coeff_n = Decimal(100) * alpha / (alpha - Decimal(1)) + Decimal(1) / (
            alpha * ln2
        )
        checker.check(
            'period coefficient satisfies 100*alpha/(alpha - 1) + 1/(alpha*ln 2) < 273',
            coeff_n < Decimal(273),
        )

        m_lim = 100 if quick else 500
        direct_ok = True
        for m in range(2, m_lim + 1):
            s_m = (pow_dec(alpha, Decimal(m)) - Decimal(1)) / (alpha - Decimal(1))
            k_test = Decimal(100 * m) * s_m
            rhs = s_m * log2_dec(
                Decimal(1)
                + (Decimal(360) / ln2) * Decimal(m) * pow_dec(k_test, exp_133)
            )
            if not (rhs < k_test):
                direct_ok = False
                break
        checker.check(
            f'direct 100-digit check confirms RHS(100 m S_m) < 100 m S_m for all 2 <= m <= {m_lim}',
            direct_ok,
        )


def check_clause2_and_phases(checker: Checker) -> None:
    """Verify clause (2) constants and test every starting phase of sample (V2) cycles."""
    with localcontext() as ctx:
        ctx.prec = 100
        alpha = log2_dec(Decimal(3))
        log2_alpha = log2_dec(alpha)
        checker.check(
            'log2(2184) < 11.1 and 1/log2(alpha) < 2',
            log2_dec(Decimal(2184)) < Decimal('11.1')
            and Decimal(1) / log2_alpha < Decimal(2),
        )

    # Sample primitive (V2) cycles for m = 1, 2, 3, 4 (parity words: 1 = odd, 0 = even)
    cycles = [
        ((1,), (1,)),
        ((1, 4), (2, 1)),
        ((5, 5, 7), (1, 2, 7)),
        ((6, 9, 13, 13), (1, 1, 1, 21)),
    ]
    log2_alpha_f = math.log2(math.log2(3))
    all_ok = True
    for ks, ls in cycles:
        m = len(ks)
        word: list[int] = []
        for k_i, l_i in zip(ks, ls):
            word.extend([1] * k_i)
            word.extend([0] * l_i)
        n = len(word)
        for phase in range(n):
            for mult in (1, 2, 5, 20):
                for extra in (0, 1, n // 2):
                    n_steps = max(4, mult * n + extra)
                    gaps = 0
                    in_gap = False
                    for t in range(n_steps):
                        if word[(phase + t) % n] == 0:
                            if not in_gap:
                                gaps += 1
                                in_gap = True
                        else:
                            in_gap = False
                    if gaps < (n_steps // n) * m:
                        all_ok = False
                    rhs = (
                        math.log2(n_steps) - 2.0 * math.log2(math.log2(n_steps)) - 11.1
                    ) / log2_alpha_f
                    if not (gaps > rhs):
                        all_ok = False
    checker.check(
        'all starting phases and full-period lengths on sample m = 1..4 (V2) cycles satisfy clause (2)',
        all_ok,
    )


def main() -> int:
    """Run every check and return the Checker exit status."""
    args = evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()
    check_clause1_constants(checker, quick=args.quick)
    check_clause2_and_phases(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
