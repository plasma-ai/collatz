#!/usr/bin/env python3
"""Evidence for L173 (canonical pessimal fence -- thin harness).

What this checks
----------------
Re-certifies the four legs' certified endpoints only; the full
refutation-and-survivor estate lives with L161's evidence and is not
duplicated here.

1. Leg (1): kill-smallest is the termwise minimum over all 3^8
   placements of the first 8 canonical triples at exact sample
   rationals, and the floor series sums to (z^4+z^6)/(1-z^6).
2. Leg (2): M(407/1024) > 1.00233473 > 1 > 0.99924336 > M(51/128)
   for the canonical floor f = (z^4+z^6)/(1-z^6) (exact rational
   brackets with denominator 10^80 from 80-digit decimal seeds,
   decided by exact q-th powering, endpoint substitution sound by
   separate monotonicity in z and 3^theta).
3. Leg (3): the two exact channel identities
   149/256 - 51/128 = 47/256 and 149/256 - 407/1024 = 189/1024.
4. Leg (4): the sub-inventory crossing endpoints for
   g = (z^6+z^8)/(1-z^6) -- M_g(293/1024) > 1.0014 > 1 and
   M_g(147/512) < 0.9962 < 1 -- plus the gap identity
   (z^4+z^6)/(1-z^6) - g(z) = z^4(1-z^4)/(1-z^6) > 0 at every
   certificate rational (g is unrealized).

Exact integer/Fraction arithmetic in every decided inequality.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~1 s (--quick and default identical; no census here).
"""

from __future__ import annotations

import decimal
import sys
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

# --------------------------------------------- exact rational brackets

BRACKET_PRECISION = 80


def power_bracket(
    base_num: int, base_den: int, p: int, q: int
) -> tuple[Fraction, Fraction]:
    """Return exact rationals lo < (base_num/base_den)^(p/q) < hi.

    PROVED by exact q-th powering; the decimal seed only proposes candidates.
    """
    decimal.getcontext().prec = BRACKET_PRECISION + 20
    den = 10**BRACKET_PRECISION
    seed = (decimal.Decimal(base_num) / decimal.Decimal(base_den)) ** (
        decimal.Decimal(p) / q
    )
    center = int(seed * den)
    lo, hi = Fraction(center - 3, den), Fraction(center + 3, den)
    target = Fraction(base_num, base_den) ** p
    if not (lo > 0 and lo**q < target < hi**q):
        raise RuntimeError(
            f'power bracket failed for ({base_num}/{base_den})^({p}/{q})'
        )
    return lo, hi


def mass_bracket(
    numerator_exponents: tuple[int, ...], p: int, q: int
) -> tuple[Fraction, Fraction]:
    """Return exact rational [lo, hi] containing M(p/q).

    M(p/q) = 3^(p/q) * (sum of z^e) / (1 - z^6), z = 2^(-p/q). M is
    increasing in both placeholders (z and 3^theta) separately, so
    endpoint substitution is sound.
    """
    z_lo, z_hi = power_bracket(1, 2, p, q)
    t_lo, t_hi = power_bracket(3, 1, p, q)
    lo = t_lo * sum(z_lo**e for e in numerator_exponents) / (1 - z_lo**6)
    hi = t_hi * sum(z_hi**e for e in numerator_exponents) / (1 - z_hi**6)
    return lo, hi


CANONICAL_FLOOR = (4, 6)  # canonical kill-smallest survivors per period
SUB_INVENTORY = (6, 8)  # the unrealized g = (z^6+z^8)/(1-z^6)

FLOOR_BRACKET = ((407, 1024), (51, 128))
SUB_BRACKET = ((293, 1024), (147, 512))


def check_leg1(checker: Checker) -> None:
    """Check leg (1): placement minimum at the canonical fence."""
    triples = [(6 * j - 4, 6 * j - 2, 6 * j) for j in range(1, 9)]
    ok = True
    for z in (Fraction(1, 2), Fraction(7, 10), Fraction(9, 10)):
        floor = sum(z ** t[1] + z ** t[2] for t in triples)
        for kills in product(range(3), repeat=8):
            f = sum(
                sum(z ** t[i] for i in range(3) if i != kill)
                for t, kill in zip(triples, kills)
            )
            if not floor <= f:
                ok = False
    checker.check(
        'leg 1: kill-smallest is the termwise minimum over all '
        '3^8 placements of 8 canonical triples at exact sample '
        'rationals z = 1/2, 7/10, 9/10',
        ok,
    )
    z = Fraction(3, 5)
    partial = sum(z ** (6 * j - 2) + z ** (6 * j) for j in range(1, 60))
    closed = (z**4 + z**6) / (1 - z**6)
    checker.check(
        'leg 1: floor series sums to (z^4+z^6)/(1-z^6) '
        '(60-period partial sum within z^354 of the closed form '
        'at z = 3/5)',
        0 < closed - partial < z**354,
    )


def check_leg2(checker: Checker) -> None:
    """Check leg (2): the canonical floor endpoints, safe certified margins."""
    lo, _ = mass_bracket(CANONICAL_FLOOR, *FLOOR_BRACKET[0])
    checker.check(
        'leg 2: M(407/1024) > 1.00233473 > 1', lo > Fraction(100233473, 10**8)
    )
    _, hi = mass_bracket(CANONICAL_FLOOR, *FLOOR_BRACKET[1])
    checker.check('leg 2: M(51/128) < 0.99924336 < 1', hi < Fraction(99924336, 10**8))


def check_leg3(checker: Checker) -> None:
    """Check leg (3): the two exact channel identities."""
    checker.check(
        'leg 3: 149/256 - 51/128 = 47/256 exactly',
        Fraction(149, 256) - Fraction(51, 128) == Fraction(47, 256),
    )
    checker.check(
        'leg 3: 149/256 - 407/1024 = 189/1024 exactly',
        Fraction(149, 256) - Fraction(407, 1024) == Fraction(189, 1024),
    )


def check_leg4(checker: Checker) -> None:
    """Check leg (4): sub-inventory crossing endpoints and the gap identity."""
    lo, _ = mass_bracket(SUB_INVENTORY, *SUB_BRACKET[0])
    checker.check('leg 4: M_g(293/1024) > 1.0014 > 1', lo > Fraction(10014, 10000))
    _, hi = mass_bracket(SUB_INVENTORY, *SUB_BRACKET[1])
    checker.check('leg 4: M_g(147/512) < 0.9962 < 1', hi < Fraction(9962, 10000))
    gap_ok = True
    for p, q in FLOOR_BRACKET + SUB_BRACKET:
        for z in power_bracket(1, 2, p, q):
            lhs = (z**4 + z**6) / (1 - z**6) - (z**6 + z**8) / (1 - z**6)
            if lhs != z**4 * (1 - z**4) / (1 - z**6) or lhs <= 0:
                gap_ok = False
    checker.check(
        'leg 4: gap identity floor - g = z^4(1-z^4)/(1-z^6) > 0 '
        'at every certificate rational (g unrealized)',
        gap_ok,
    )


def main() -> int:
    """Run all L173 verification checks."""
    evidence_parser(
        'Verify L173: the four canonical-fence legs at their certified '
        'endpoints -- placement minimum, floor bracket, channel '
        'identities, and the fenced sub-inventory crossing.'
    ).parse_args()
    checker = Checker()
    check_leg1(checker)
    check_leg2(checker)
    check_leg3(checker)
    check_leg4(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
