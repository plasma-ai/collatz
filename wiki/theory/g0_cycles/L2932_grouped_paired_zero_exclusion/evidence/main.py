"""Exact finite remainder for paired words 2^M 0^L in the source label alphabet.

The infinite reduction uses the author-recorded minimum bound L2921.
Labels two and zero mean exponent words (1,1,2,2) and (2,2).
"""

from __future__ import annotations

import json
from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECK = None


def require(condition: bool, explanation: str) -> None:
    """Record and enforce a required exact comparison."""
    if CHECK is not None:
        CHECK.check(explanation, bool(condition))
    if not condition:
        raise ValueError(explanation)


def main() -> int:
    """Check the infinite cap and complete finite candidate remainder."""
    global CHECK
    evidence_parser(__doc__, quick=False).parse_args()
    CHECK = Checker(quiet=True)
    cap = 8192
    require(3**24 > 2**38, 'M < 5L/2 sector comparison failed')
    require(
        54**3 * 2 ** (9 * cap) > 2**55299 * (12 * cap) ** 17,
        'infinite ordinary-minimum contradiction fails at cap',
    )
    require(512 * 3**17 > 4**17, 'infinite cap ratio is not increasing')
    # Maintain P=81^M,Q=64^M and increase M to the largest positive-conductor
    # candidate for each L. This uses exact integers, never a rounded logarithm.
    X = Y = P = Q = 1
    M = 0
    biggest_t = F(0)
    biggest_row = None
    rational_guard = None
    for L in range(1, cap):
        X *= 16
        Y *= 9
        require(X * Q > Y * P, 'previous maximal candidate no longer positive')
        while 64 * X * Q > 81 * Y * P:
            P *= 81
            Q *= 64
            M += 1
        D = X * Q - Y * P
        require(
            D > 0 and 64 * X * Q < 81 * Y * P,
            'candidate is not the last positive conductor',
        )
        require(2 * M < 5 * L, 'candidate exceeds elementary sector')
        # If a positive integer unit t existed, P/Q would lie in
        # [(17X+5)/(17Y+5), X/Y). This interval has multiplicative width
        # less than 81/64, so only the largest M needs checking.
        require(
            81 * Y * (17 * X + 5) > 64 * X * (17 * Y + 5),
            'more than one possible integer-unit candidate',
        )
        numerator = 5 * (P - Q)
        denominator = 17 * D
        require(
            0 < numerator < denominator,
            f'integer-unit size exclusion failed at L={L}, M={M}',
        )
        if numerator * biggest_t.denominator > denominator * biggest_t.numerator:
            biggest_t = F(numerator, denominator)
            biggest_row = (L, M)
        if L == 52:
            unit = F(numerator, denominator)
            w = Y * unit
            require(M == 127 and 143 < w < 144, 'rational high-minimum guard changed')
            rational_guard = {
                'L': L,
                'M': M,
                'unit_less_than_one': unit < 1,
                'w_min_between': [143, 144],
                'exact_w': str(w),
            }
    require(
        biggest_t == F(725, 6487) and biggest_row == (1, 2),
        'finite maximum receipt differs',
    )
    require(M == 20006, 'last candidate receipt differs')
    receipt = {
        'cap': cap,
        'finite_lengths': cap - 1,
        'last_M': M,
        'largest_unit': str(biggest_t),
        'largest_unit_at': biggest_row,
        'rational_guard': rational_guard,
        'dependency': 'L2921, author-recorded uniform cycle minimum bound',
    }
    print(
        json.dumps(
            {k: v for k, v in receipt.items() if k != 'rational_guard'}, indent=2
        )
    )

    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
