#!/usr/bin/env python3
"""Evidence for L192 (extremal regime-I excursion profile).

What this checks
----------------
The bar itself is L189(2) verbatim (proved there; its machine leg
checks the corridor certificates on orbit data); what THIS claim
adds is the instrument surface -- the table, the cadence constants,
and the worked kill shapes -- checked exactly:

1. Every T(p) cell of the table, T(p) = (1000/4947) p^(5/6),
   certified as an enclosure by integer cross-multiplication
   (both bracket endpoints raised to the 6th power, denominators
   cleared).
2. The cadence constants as certified enclosures:
   6.8128 < 10^(5/6) < 6.8130 (per decade of p) and
   4.4509 < 6^(5/6) < 4.4511 (per factor 6 of p), plus the slope
   exactness identity (T(6p)/T(p))^6 = 6^5 as exact rational
   arithmetic at sample p.
3. The worked kill index: p*(703, 3) = 11,243,492 is minimal for
   the integer comparison p^5 1000^6 > (4947 * 703 * 6^3)^6, and
   the assembled contradiction inequality of L189's Step 3 holds at
   it -- so a candidate confined to all-window |D| <= 3 with seed
   x_0 <= 703 dies by that block (monotonicity in x_0: smaller
   seeds die no later, checked by p*(x0, 3) <= p*(703, 3) on a seed
   battery).
4. Anchor sanity on the 27 orbit: the full ride is 41 blocks, its
   max prefix ratio is exactly 3^32/2^44, and it clears the (weak)
   p = 41 demand at x_0 = 27 -- small-p demands are weak, the bar's
   teeth are asymptotic.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass. --quick and full are identical
(everything is fast).

Runtime: ~0.05 s.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, syr_step

# T(p) = (K_DEN/K_NUM) p^(5/6): the demand constant 4947/1000
K_NUM, K_DEN = 4947, 1000

# the table cells: (p, lower bracket, upper bracket) for T(p)
CELLS = ((10 ** 2, Fraction(9382, 10 ** 3), Fraction(9384, 10 ** 3)),
         (10 ** 3, Fraction(6392, 10 ** 2), Fraction(6393, 10 ** 2)),
         (10 ** 4, Fraction(4354, 10), Fraction(4356, 10)),
         (10 ** 5, Fraction(2966), Fraction(2968)),
         (10 ** 6, Fraction(20210), Fraction(20220)),
         (10 ** 8, Fraction(9382 * 10 ** 2), Fraction(9384 * 10 ** 2)),
         (10 ** 10, Fraction(4354 * 10 ** 4), Fraction(4356 * 10 ** 4)),
         (10 ** 12, Fraction(2021 * 10 ** 6), Fraction(2022 * 10 ** 6)),
         (10 ** 15, Fraction(6392 * 10 ** 8), Fraction(6393 * 10 ** 8)))


def encloses_t(p, lo, hi):
    """lo < (1000/4947) p^(5/6) < hi as pure integer comparisons
    (6th powers, denominators cleared)."""
    return (lo.numerator ** 6 * K_NUM ** 6
            < K_DEN ** 6 * p ** 5 * lo.denominator ** 6
            and K_DEN ** 6 * p ** 5 * hi.denominator ** 6
            < hi.numerator ** 6 * K_NUM ** 6)


def encloses_pow56(base, lo, hi):
    """lo < base^(5/6) < hi as pure integer comparisons."""
    return (lo.numerator ** 6 < base ** 5 * lo.denominator ** 6
            and base ** 5 * hi.denominator ** 6 < hi.numerator ** 6)


def iroot(n, k):
    """floor(n^(1/k)) for integers n >= 0, k >= 1 (Newton, exact)."""
    if n < 2:
        return n
    x = 1 << (-(-n.bit_length() // k))
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            return x
        x = y


def p_star(x0, w):
    """Least integer p >= 1 with p^5 * 1000^6 > (4947 x0 6^w)^6."""
    target = (K_NUM * x0 * 6 ** w) ** 6
    p = max(1, iroot(target // K_DEN ** 6, 5))
    while p ** 5 * K_DEN ** 6 <= target:
        p += 1
    return p


def main():
    evidence_parser(
        'Verify the instrument surface of L192: the demand-table '
        'cell enclosures, the cadence constants and slope exactness, '
        'the worked kill index p*(703, 3) = 11,243,492, and the '
        '27-orbit anchor sanity.').parse_args()
    checker = Checker()

    checker.check('table: every T(p) cell is a certified enclosure '
                  'of (1000/4947) p^(5/6)',
                  all(encloses_t(p, lo, hi) for p, lo, hi in CELLS))

    checker.check('cadence: 6.8128 < 10^(5/6) < 6.8130 (per decade)',
                  encloses_pow56(10, Fraction(68128, 10 ** 4),
                                 Fraction(68130, 10 ** 4)))
    checker.check('cadence: 4.4509 < 6^(5/6) < 4.4511 (per factor 6)',
                  encloses_pow56(6, Fraction(44509, 10 ** 4),
                                 Fraction(44511, 10 ** 4)))
    checker.check('slope exactness: (T(6p)/T(p))^6 = 6^5 at sample p',
                  all((Fraction(K_DEN ** 6 * (6 * p) ** 5, K_NUM ** 6)
                       / Fraction(K_DEN ** 6 * p ** 5, K_NUM ** 6))
                      == 6 ** 5 for p in (1, 41, 10 ** 6)))

    ps = p_star(703, 3)
    target = (K_NUM * 703 * 6 ** 3) ** 6
    checker.check('worked kill: p*(703, 3) = 11,243,492 is minimal',
                  ps == 11_243_492 and ps ** 5 * K_DEN ** 6 > target
                  and (ps - 1) ** 5 * K_DEN ** 6 <= target,
                  f'p* = {ps}')
    lin = 1 + Fraction(ps, 6 ** 3) / (3 * 703)
    checker.check('worked kill: the assembled contradiction holds at '
                  'p* (band |D| <= 3, seed 703)',
                  lin ** 6 > Fraction(1649, 1000) ** 6 * ps)
    checker.check('worked kill: smaller seeds die no later '
                  '(p*(x_0, 3) <= p*(703, 3) for a seed battery)',
                  all(p_star(x0, 3) <= ps for x0 in (1, 27, 255, 703)))

    xs, vs, x = [27], [], 27
    while x != 1:
        x, v = syr_step(x)
        xs.append(x)
        vs.append(v)
    rs, e = [Fraction(1)], 0
    for j, v in enumerate(vs):
        e += v
        rs.append(Fraction(3 ** (j + 1), 2 ** e))
    big = max(rs[:len(vs)])
    checker.check('anchor sanity: the 27 ride is 41 blocks with max '
                  'prefix ratio exactly 3^32/2^44',
                  len(vs) == 41 and big == Fraction(3 ** 32, 2 ** 44),
                  f'max R_j = {big}')
    checker.check('anchor sanity: the max clears the weak p = 41 '
                  'demand at x_0 = 27',
                  (big.numerator * 27 * K_NUM) ** 6
                  > 41 ** 5 * (K_DEN * big.denominator) ** 6)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
