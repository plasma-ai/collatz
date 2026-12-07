#!/usr/bin/env python3
"""Exact integer and 100-digit checks for L13575 (repeat-discrepancy denominator floor).

Checks:

1. Exact rotation recurrence, exact g-free height ceiling, L328 ceiling, and
   master forward-backward denominator floor on ten diverse primitive words
   (coprime, composite gcd(n, K), both signs of Delta, and K = 1 equality).
2. Constant inequalities for clauses (1) and (3): 360 / ln 2 < 520,
   log2(261) < 8.03, log2(2088) < 11.028, and the Hamming-2r bound on
   (485, 306) at r = 1.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/evidence/main.py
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


def rho_of_positions(positions: list[int]) -> int:
    """Return rho(w) = sum_{r=0}^{K-1} 3^{K-1-r} 2^{P_r} exactly."""
    k = len(positions)
    total = 0
    for r, pos in enumerate(positions):
        total += (3 ** (k - 1 - r)) << pos
    return total


def check_word(positions: list[int], n: int) -> bool:
    """Verify rotation recurrence, height ceilings, and master floor on one word."""
    k = len(positions)
    delta = (1 << n) - 3**k
    if delta == 0:
        return False
    abs_delta = abs(delta)

    word = [0] * n
    for pos in positions:
        word[pos] = 1
    ww = word + word
    if any(ww[s : s + n] == word for s in range(1, n)):
        return False

    rho0 = rho_of_positions(positions)
    qw = abs_delta // math.gcd(abs_delta, rho0)
    rhos = [rho0]
    cur = rho0
    for s in range(n - 1):
        if word[s] == 0:
            if cur & 1:
                return False
            cur >>= 1
        else:
            num = 3 * cur + delta
            if num & 1:
                return False
            cur = num >> 1
        rhos.append(cur)
    max_rho = max(rhos)

    p_ext = list(positions) + [pos + n for pos in positions]
    d_plus = Fraction(0)
    for i in range(k):
        for j in range(1, k + 1):
            val = Fraction(p_ext[i + j] - p_ext[i]) - Fraction(j * n, k)
            if val > d_plus:
                d_plus = val

    l_rep = 0
    best_pair = (0, 0)
    with localcontext() as ctx:
        ctx.prec = 100
        theta = log2_dec(Decimal(3))
        best_sep = Decimal(0)
        for i in range(n):
            for j in range(i + 1, n):
                fwd = 0
                while fwd < n and ww[i + fwd] == ww[j + fwd]:
                    fwd += 1
                if fwd > l_rep:
                    l_rep = fwd
                bwd_ones = 0
                step = 1
                while step <= n and ww[i + n - step] == ww[j + n - step]:
                    if ww[i + n - step] == 1:
                        bwd_ones += 1
                    step += 1
                sep = Decimal(fwd) + theta * Decimal(bwd_ones)
                if sep > best_sep:
                    best_sep = sep
                    best_pair = (fwd, bwd_ones)

        t = exp2_dec(Decimal(n) / Decimal(k)) / Decimal(3)
        d_dec = Decimal(d_plus.numerator) / Decimal(d_plus.denominator)
        rhs_exact = exp2_dec(d_dec - Decimal(1)) * (t / abs(t - Decimal(1)))
        h_dec = Decimal(max_rho) / Decimal(abs_delta)
        if h_dec > rhs_exact * (Decimal(1) + Decimal('1e-60')):
            return False

        g = math.gcd(n, k)
        k_red = k // g
        rhs_l328 = (
            Decimal(261)
            * exp2_dec(d_dec)
            * exp2_dec(Decimal('14.3') * log2_dec(Decimal(k_red)))
        )
        if not (h_dec < rhs_l328):
            return False

        fwd_best, bwd_best = best_pair
        if not (qw * max_rho > abs_delta * (1 << fwd_best) * (3**bwd_best)):
            return False
        if not (qw * max_rho > abs_delta * (1 << l_rep)):
            return False
    return True


def check_all_words(checker: Checker) -> None:
    """Run clause (1) checks across ten diverse primitive words."""
    cases = [
        (5, [0, 1, 3]),
        (8, [0, 1, 3, 4, 6]),
        (8, [0, 1, 2, 3, 7]),
        (10, [0, 1, 3, 5, 7, 8]),
        (16, [0, 1, 3, 4, 6, 8, 9, 11, 13, 14]),
        (11, [0, 1, 3, 4, 6, 7, 9]),
        (19, [(i * 19) // 12 for i in range(12)]),
        (14, [0, 2, 3, 5, 7, 8, 10, 11, 12]),
        (6, [0, 1, 2, 4]),
        (4, [0]),
    ]
    checker.check(
        'all ten primitive words (coprime, composite gcd, both signs of Delta, K = 1) pass clause (1)',
        all(check_word(positions, n) for n, positions in cases),
    )


def check_constants(checker: Checker) -> None:
    """Check the numerical constants of clauses (1) and (3)."""
    with localcontext() as ctx:
        ctx.prec = 100
        ln2 = Decimal(2).ln()
        checker.check('360 / ln 2 < 520', Decimal(360) / ln2 < Decimal(520))
        checker.check('log2(261) < 8.03', log2_dec(Decimal(261)) < Decimal('8.03'))
        checker.check(
            'log2(2088) < 11.028', log2_dec(Decimal(2088)) < Decimal('11.028')
        )

        # Clause (3a) at (485, 306), r = 1: l_rep >= ceil(484/3) - 1 = 161
        lrep_h1 = (485 - 1 + 2) // 3 - 1
        d_h1 = Decimal(2 * 485) / Decimal(306)
        log2_h = (
            log2_dec(Decimal(261)) + d_h1 + Decimal('14.3') * log2_dec(Decimal(306))
        )
        checker.check(
            'Hamming-2r bound at (485, 306), r = 1: l_rep >= 161 exceeds L328 log2 height ceiling',
            Decimal(lrep_h1) > log2_h,
        )


def main() -> int:
    """Run every check and return the Checker exit status."""
    evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()
    check_all_words(checker)
    check_constants(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
