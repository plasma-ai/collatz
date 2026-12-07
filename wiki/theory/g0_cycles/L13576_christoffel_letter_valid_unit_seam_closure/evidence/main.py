#!/usr/bin/env python3
"""Exact checks for L13576 (Christoffel dictionary and letter-valid unit-seam closure).

Checks:

1. Exact 1-step Christoffel rotation identity R(s_j) in {c_lo, c_hi} for
   convergent levels j = 2..11.
2. Exact-value analytic margins at j = 5, 6, 7 for r = 1, 2, 3, and the
   monotone L328 lower bound > 4 at q_8 = 665 covering all j >= 8.
3. Exhaustive exact integer verification of all 515 letter-valid unit-seam
   configurations at j = 3 (6, 15, 18; min q = 13) and j = 4 (14, 92, 370;
   min q = 23), confirming 0 divisibility hits.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/evidence/main.py
"""

from __future__ import annotations

import math
import sys
from decimal import Decimal, localcontext
from itertools import combinations, product

from tools import Checker, evidence_parser


def log2_dec(x: Decimal) -> Decimal:
    """Return log2(x) in the active Decimal context."""
    return x.ln() / Decimal(2).ln()


def exp2_dec(x: Decimal) -> Decimal:
    """Return 2^x in the active Decimal context."""
    return (x * Decimal(2).ln()).exp()


def convergents_log2_3(count: int = 16) -> list[tuple[int, int, int]]:
    """Return the first count convergents (p_j, q_j, a_j) of log2(3)."""
    with localcontext() as ctx:
        ctx.prec = 100
        cur = log2_dec(Decimal(3))
        terms: list[int] = []
        for _ in range(count):
            ai = int(cur)
            terms.append(ai)
            cur = Decimal(1) / (cur - Decimal(ai))
    p = [0, 1]
    q = [1, 0]
    out: list[tuple[int, int, int]] = []
    for ai in terms:
        p.append(ai * p[-1] + p[-2])
        q.append(ai * q[-1] + q[-2])
        out.append((p[-1], q[-1], ai))
    return out


def standard_word(j: int, convs: list[tuple[int, int, int]]) -> tuple[int, ...]:
    """Return the j-th standard exponent word s_j over {1, 2}."""
    words: list[tuple[int, ...]] = [(1,), (2,)]
    for idx in range(2, j + 1):
        words.append(words[idx - 1] * convs[idx][2] + words[idx - 2])
    return words[j]


def christoffel_lower(p: int, q: int) -> tuple[int, ...]:
    """Return c_lo(p, q)."""
    return tuple(((i + 1) * p) // q - (i * p) // q for i in range(q))


def christoffel_upper(p: int, q: int) -> tuple[int, ...]:
    """Return c_hi(p, q)."""
    return tuple(((i + 1) * p + q - 1) // q - (i * p + q - 1) // q for i in range(q))


def rho_of_positions(positions: list[int]) -> int:
    """Return rho(w) = sum_{r=0}^{K-1} 3^{K-1-r} 2^{P_r} exactly."""
    k = len(positions)
    total = 0
    for r, pos in enumerate(positions):
        total += (3 ** (k - 1 - r)) << pos
    return total


def check_christoffel(checker: Checker, convs: list[tuple[int, int, int]]) -> None:
    """Verify R(s_j) in {c_lo, c_hi} for j = 2..11."""
    ok = True
    for j in range(2, 12):
        pj, qj, _ = convs[j]
        sj = standard_word(j, convs)
        rot1 = (sj[-1], *sj[:-1])
        expected = (
            christoffel_lower(pj, qj) if j % 2 == 0 else christoffel_upper(pj, qj)
        )
        if rot1 != expected:
            ok = False
            break
    checker.check(
        'R(s_j) equals c_lo(p_j, q_j) (even j) or c_hi(p_j, q_j) (odd j) for j = 2..11',
        ok,
    )


def check_analytic_thresholds(
    checker: Checker, convs: list[tuple[int, int, int]]
) -> None:
    """Verify exact-t closure for j = 5, 6, 7 and monotone L328 closure for j >= 8."""
    with localcontext() as ctx:
        ctx.prec = 100
        alpha = log2_dec(Decimal(3))
        ok_567 = True
        for j in (5, 6, 7):
            pj, qj, _ = convs[j]
            t = exp2_dec(Decimal(pj) / Decimal(qj)) / Decimal(3)
            log2_h_ub = log2_dec(Decimal(4) * t / abs(t - Decimal(1)))
            for r in (1, 2, 3):
                lrep_lb = (pj + r) // (r + 1) - 2
                if Decimal(lrep_lb) <= log2_h_ub:
                    ok_567 = False
        checker.check(
            'exact-t analytic closure holds at j = 5, 6, 7 for r = 1, 2, 3', ok_567
        )

        p8, q8, _ = convs[8]
        _p9, q9, _ = convs[9]
        convergent_ok = (
            (p8, q8) == (1054, 665)
            and q9 == 15601
            and Decimal(1) / Decimal(q8 * q9) < Decimal('1e-7')
            and alpha - Decimal('1e-7') > Decimal('1.5849')
        )
        checker.check(
            'convergent bound gives p_j > 1.5849 q_j > 1.584 q_j for all j >= 8',
            convergent_ok,
        )

        val_min = (Decimal(665) * Decimal('1.584')) / (
            Decimal('14.3') * log2_dec(Decimal(665)) + Decimal('13.028')
        )
        checker.check(
            'monotone L328 ratio 1.584 q / (14.3 log2 q + 13.028) > 4 at q = 665',
            val_min > Decimal(4),
        )


def check_small_levels(checker: Checker, convs: list[tuple[int, int, int]]) -> None:
    """Exhaustively check all 515 letter-valid unit-seam moves at j = 3 and j = 4."""
    expected_counts = {
        (3, 1): (6, 13),
        (3, 2): (15, 13),
        (3, 3): (18, 13),
        (4, 1): (14, 23),
        (4, 2): (92, 23),
        (4, 3): (370, 23),
    }
    total_valid = 0
    all_ok = True
    for j in (3, 4):
        pj, qj, _ = convs[j]
        p_base = [(i * pj) // qj for i in range(qj)]
        abs_delta = abs((1 << pj) - 3**qj)
        for r in (1, 2, 3):
            valid = 0
            hits = 0
            min_q = abs_delta
            for idxs in combinations(range(qj), r):
                for signs in product((-1, 1), repeat=r):
                    p_new = list(p_base)
                    for idx, sg in zip(idxs, signs, strict=True):
                        p_new[idx] += sg
                    if (
                        any(p_new[i] >= p_new[i + 1] for i in range(qj - 1))
                        or p_new[-1] >= p_new[0] + pj
                    ):
                        continue
                    valid += 1
                    shift = p_new[0]
                    rho = rho_of_positions([x - shift for x in p_new])
                    qw = abs_delta // math.gcd(abs_delta, rho)
                    if qw < min_q:
                        min_q = qw
                    if qw == 1:
                        hits += 1
            total_valid += valid
            exp_valid, exp_min_q = expected_counts[(j, r)]
            if hits != 0 or valid != exp_valid or min_q < exp_min_q:
                all_ok = False
    checker.check(
        'all 515 letter-valid configurations at j = 3 (6, 15, 18) and j = 4 (14, 92, 370) have 0 hits',
        all_ok and total_valid == 515,
    )


def main() -> int:
    """Run every check and return the Checker exit status."""
    evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()
    convs = convergents_log2_3(16)
    check_christoffel(checker, convs)
    check_analytic_thresholds(checker, convs)
    check_small_levels(checker, convs)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
