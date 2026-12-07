#!/usr/bin/env python3
"""Exact constant, identity, and witness checks for L13582.

Checks:

1. 100-digit Decimal verification of every inequality feeding clauses (1) and
   (2) into the second branch of L13555 (a) (height < 0.1984, denominator plus
   loss < 0.00334, threshold implications 1/305 < 0.0033 and 1/630 < 0.0016,
   budget < 1e-4).
2. Exact Fraction verification of the rational grouped-gap and terminal-gap
   identities, 2^N Z_(2) divisibility, and real lower bounds C >= 2^(-kappa) y_0
   across sample odd-denominator rationals.
3. Exact integer and Fraction verification of the (RF_(c_0)) witness
   y_0 = 32768/5921 (x_0 = 26847/5921): E_98 = 20, 3^62 > 2^98, and
   (98 c_0 - 20) / 16 > 1.0105 > 1.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/evidence/main.py
"""

from __future__ import annotations

import math
import sys
from decimal import Decimal, localcontext
from fractions import Fraction

from tools import Checker, evidence_parser


def log2_dec(x: Decimal) -> Decimal:
    """Return log2(x) in the active Decimal context."""
    return x.ln() / Decimal(2).ln()


def exp2_dec(x: Decimal) -> Decimal:
    """Return 2^x in the active Decimal context."""
    return (x * Decimal(2).ln()).exp()


def check_l13555_constants(checker: Checker) -> None:
    """Check every rational constant against L13555 (a) second branch in 100-digit Decimal."""
    with localcontext() as ctx:
        ctx.prec = 100
        alpha = log2_dec(Decimal(3))
        q_grid = Decimal(1 << 20)
        eta = Decimal(1) / Decimal(1 << 32)
        inv_2_999 = exp2_dec(Decimal(-999))

        h_ratio = (Decimal(1) + eta) / Decimal('5.05') + Decimal(2) * (
            Decimal(1) + alpha
        ) / (Decimal(100) * q_grid)
        checker.check(
            'height ratio < 0.19803 < 0.1984',
            h_ratio < Decimal('0.19803') < Decimal('0.1984'),
        )

        r1 = Decimal('0.0033') / (Decimal(1) - eta)
        r2 = Decimal('0.0032') / (Decimal(1) - eta) + inv_2_999
        r3 = Decimal('0.0033') / (Decimal(1) - eta) + inv_2_999
        checker.check(
            'denominator + loss bounds < 0.00334 for clauses (1), (2i), (2ii)',
            r1 < Decimal('0.00334')
            and r2 < Decimal('0.00334')
            and r3 < Decimal('0.00334'),
        )

        checker.check(
            'unconditional threshold implications 1/305 < 0.0033 and 1/630 < 0.0016',
            Decimal(1) / Decimal(305) < Decimal('0.0033')
            and Decimal(1) / Decimal(630) < Decimal('0.0016'),
        )

        budget = (
            Decimal('1.01') * (Decimal(8) / q_grid + Decimal('0.00009') + eta)
            + Decimal(2) * eta
        )
        checker.check(
            'budget < 0.0000987 < 1e-4',
            budget < Decimal('0.0000987') < Decimal('0.0001'),
        )


def check_rational_identities(checker: Checker, quick: bool) -> None:
    """Verify the grouped-gap and terminal-gap identities in exact Fraction arithmetic."""
    r = Fraction(2, 3)
    samples: list[tuple[int, int]] = []
    q_lim = 15 if quick else 29
    for q in range(1, q_lim + 1, 2):
        for p0 in range(q + 1, q + 20):
            if math.gcd(p0, q) == 1:
                samples.append((p0, q))

    all_ok = True
    saw_terminal_gap = False
    saw_v2_terminal = False
    for p0, q in samples:
        for n_steps in (12, 25):
            cur = p0
            evens_pos: list[int] = []
            v2_ok = True
            for t in range(n_steps):
                tz = (cur & -cur).bit_length() - 1
                if (cur >> tz) < q:
                    v2_ok = False
                if (cur & 1) == 0:
                    cur = 3 * (cur >> 1)
                else:
                    evens_pos.append(t)
                    cur = (cur + q) >> 1
            y_n = Fraction(cur, q)
            y_0 = Fraction(p0, q)

            # Group evens_pos into maximal gaps
            gaps: list[tuple[int, int, int]] = []  # (sigma, g, j_before)
            idx = 0
            while idx < len(evens_pos):
                start = evens_pos[idx]
                j_before = idx
                g_len = 1
                while (
                    idx + g_len < len(evens_pos)
                    and evens_pos[idx + g_len] == start + g_len
                ):
                    g_len += 1
                gaps.append((start, g_len, j_before))
                idx += g_len

            # Clause (1) grouped identity
            e_tot = len(evens_pos)
            sigma_full = sum(
                (3**j_b) * (r**sig) * ((1 << g_len) - 1) for sig, g_len, j_b in gaps
            )
            lhs_full = Fraction(1 << n_steps, 3 ** (n_steps - e_tot)) * y_n
            if lhs_full != y_0 + sigma_full:
                all_ok = False
            if (lhs_full.numerator & ((1 << n_steps) - 1)) != 0 or (
                lhs_full.denominator & 1
            ) == 0:
                all_ok = False

            # Clause (2) terminal-gap subtraction when the window ends inside a gap
            if gaps and gaps[-1][0] + gaps[-1][1] == n_steps:
                saw_terminal_gap = True
                s0, _g_end, e_star = gaps[-1]
                sigma_pre = sum(
                    (3**j_b) * (r**sig) * ((1 << g_len) - 1)
                    for sig, g_len, j_b in gaps[:-1]
                )
                c_val = y_0 + sigma_pre - (3**e_star) * (r**s0)
                if (c_val.numerator & ((1 << n_steps) - 1)) != 0 or (
                    c_val.denominator & 1
                ) == 0:
                    all_ok = False
                if not (c_val > y_0 / Fraction(2 * q)):
                    all_ok = False
                if v2_ok and s0 >= 1:
                    saw_v2_terminal = True
                    if not (c_val >= Fraction(2, 3) * y_0):
                        all_ok = False

    checker.check(
        'exact Fraction grouped-gap and terminal-gap identities, 2^N Z_(2) divisibility, and lower bounds pass',
        all_ok and saw_terminal_gap and saw_v2_terminal,
    )


def check_rf_c0_witness(checker: Checker) -> None:
    """Certify y_0 = 32768/5921 (x_0 = 26847/5921) in exact int and Fraction arithmetic."""
    p0 = 32768
    q = 5921
    checker.check(
        'witness parameters: P_0 = 2^15, q = 5921 odd, gcd(P_0, q) = 1',
        p0 == (1 << 15) and (q & 1) == 1 and math.gcd(p0, q) == 1,
    )

    # Exact integer P_t stepping and independent Fraction x_t stepping
    cur_p = p0
    cur_x = Fraction(p0 - q, q)
    evens_p = 0
    evens_x = 0
    e98_p = -1
    e98_x = -1
    for t in range(1, 201):
        if (cur_p & 1) == 0:
            cur_p = 3 * (cur_p >> 1)
        else:
            evens_p += 1
            cur_p = (cur_p + q) >> 1

        if (cur_x.numerator & 1) == 1:
            cur_x = (3 * cur_x + 1) / 2
        else:
            evens_x += 1
            cur_x = cur_x / 2

        if Fraction(cur_p, q) != cur_x + 1:
            checker.check(
                'integer P_t and Fraction x_t orbits agree at every step', False
            )
            return
        if t == 98:
            e98_p = evens_p
            e98_x = evens_x

    checker.check(
        'exact int and Fraction iterations agree through t = 200 and give E_98(26847/5921) = 20',
        e98_p == 20 and e98_x == 20 and evens_p == evens_x,
    )
    checker.check(
        'exact integer certificate 3^62 > 2^98 (equivalent to (98 c_0 - 20)/16 > 1)',
        3**62 > 2**98,
    )

    with localcontext() as ctx:
        ctx.prec = 100
        c0 = Decimal(1) - Decimal(2).ln() / Decimal(3).ln()
        ratio = (Decimal(98) * c0 - Decimal(20)) / Decimal(16)
        checker.check(
            '(98 c_0 - 20) / 16 > 1.0105 > 1 in 100-digit Decimal',
            ratio > Decimal('1.0105') > Decimal(1),
        )


def main() -> int:
    """Run every check and return the Checker exit status."""
    args = evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()
    check_l13555_constants(checker)
    check_rational_identities(checker, quick=args.quick)
    check_rf_c0_witness(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
