#!/usr/bin/env python3
"""Evidence for L150 (faces-only pessimal exponent).

What this checks
----------------
1. The four mass certificates of claims (2)-(3), by exact rational
   brackets: M(407/1024) > 1 and M(51/128) < 1 (the theta* bracket,
   claim (2)); M(27/64) < 1 and M(21/32) < 0.5003 (claim (3)). Each
   bracket endpoint is an exact rational verified by q-th powering
   (decimal seeds only PROPOSE candidates; exact integer powering
   DECIDES), and M is increasing in each placeholder (z and 3^theta)
   separately, so endpoint substitution bounds it soundly. No
   floating point in any decided inequality.
2. Realization lemma (Lemma 1), census: for every fertile odd
   w <= N, the admissible shifts (k with (2^k w - 1)/3 a positive
   odd integer) have the parity forced by w mod 3, the least is
   k0(w) = 1 (w == 2 mod 3) or 2 (w == 1 mod 3), and NO fertile odd
   w has a menu starting at 4 or higher -- the start-4 triple
   grouping of the refuted relabel rider is realized nowhere.
3. Sterility phase (Lemma 2), census: along each fertile odd w's
   menu the successive predecessors satisfy n_{j+1} == n_j + 1
   (mod 3), and each 3 consecutive menu positions carry exactly one
   sterile predecessor.
4. Placement structure (Lemma 3): the three 2-of-3 placements of
   the p = 2 menu survive as exponent pairs {4,6}, {2,6}, {2,4} per
   period 6; the kill-smallest f_1 is the exact termwise minimum at
   every bracket rational used in leg 1; and the struck successor
   numerator z^6 + z^8 is NOT one of the three placements (it
   double-kills the first triple).
5. Any-placement floor (section 7 of _proof.md): the alternative
   placements f_2 = (z^2+z^6)/(1-z^6) and f_3 = (z^2+z^4)/(1-z^6)
   are certified SUPERCRITICAL at all three question points, with
   safe exact margins M_2 > (1.40, 1.02, 1.46) and
   M_3 > (1.66, 1.24, 1.73) at (27/64, 21/32, 51/128) -- neither
   alternative can move the bracket downward.
6. Consequence control: the struck f_min = (z^6+z^8)/(1-z^6) recipe
   is far subcritical at 407/1024 (certified M_fmin < 0.6 there) --
   had it been consumed it would have relocated the bracket, so the
   strike is consequential, not cosmetic.

Exact integer/Fraction arithmetic in every decided inequality.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.3 s (--quick), ~1.5 s (default = full; the cost is the
census range N = 10^6 for legs 2-3).
"""

from __future__ import annotations

import decimal
import sys
from fractions import Fraction
from itertools import pairwise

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

    M(p/q) = 3^(p/q) * (sum of z^e) / (1 - z^6), z = 2^(-p/q), for
    the placement whose per-period surviving exponents are given.
    M is increasing in both placeholders (z and 3^theta) separately,
    so endpoint substitution is sound.
    """
    z_lo, z_hi = power_bracket(1, 2, p, q)
    t_lo, t_hi = power_bracket(3, 1, p, q)
    lo = t_lo * sum(z_lo**e for e in numerator_exponents) / (1 - z_lo**6)
    hi = t_hi * sum(z_hi**e for e in numerator_exponents) / (1 - z_hi**6)
    return lo, hi


KILL_SMALLEST = (4, 6)  # f_1: kill-{2, 8, 14, ...}, the claim's f
KILL_MIDDLE = (2, 6)  # f_2: kill-{4, 10, 16, ...}
KILL_LARGEST = (2, 4)  # f_3: kill-{6, 12, 18, ...}
STRUCK_FMIN = (6, 8)  # the struck rider recipe -- NOT a placement

THETA_BRACKET_LO = (407, 1024)
THETA_BRACKET_HI = (51, 128)
QUESTION_POINTS = ((27, 64), (21, 32))


def check_mass_certificates(checker: Checker) -> None:
    """Check leg 1: claims (2)-(3) as exact bracket certificates."""
    lo, _ = mass_bracket(KILL_SMALLEST, *THETA_BRACKET_LO)
    checker.check(
        'claim (2): M(407/1024) > 1.0023 > 1 (certified lower '
        'bracket, the _proof.md margin)',
        lo > Fraction(10023, 10000),
    )
    _, hi = mass_bracket(KILL_SMALLEST, *THETA_BRACKET_HI)
    checker.check(
        'claim (2): M(51/128) < 0.9993 < 1 (certified upper '
        'bracket, the _proof.md margin)',
        hi < Fraction(9993, 10000),
    )
    _, hi2764 = mass_bracket(KILL_SMALLEST, 27, 64)
    checker.check('claim (3): M(27/64) < 0.9293 < 1', hi2764 < Fraction(9293, 10000))
    _, hi2132 = mass_bracket(KILL_SMALLEST, 21, 32)
    checker.check(
        'claim (3): M(21/32) < 0.50022 < 0.5003 (factor-2 miss)',
        hi2132 < Fraction(50022, 100000),
    )


# ------------------------------------------------- backward-step algebra


def admissible_shifts(w: int, k_max: int) -> list[int]:
    """Return shifts k <= k_max whose backward odd step lands on a positive odd int.

    That is, n = (2^k w - 1)/3 in Z_{>=1}, n odd.
    """
    out = []
    for k in range(1, k_max + 1):
        n, rem = divmod(2**k * w - 1, 3)
        if rem == 0 and n >= 1 and n % 2 == 1:
            out.append(k)
    return out


def check_realization(checker: Checker, n_max: int, k_max: int = 9) -> None:
    """Check legs 2-3: Lemma 1 and Lemma 2 over every fertile odd w <= n_max.

    Verifies menus start at 1 or 2 with step 2 (never at 4) and predecessors
    step by +1 mod 3 with one sterile per triple.
    """
    menus_ok = phase_ok = True
    for w in range(1, n_max + 1, 2):
        if w % 3 == 0:
            if admissible_shifts(w, k_max):
                menus_ok = False  # sterile w admits no backward odd step
            continue
        menu = admissible_shifts(w, k_max)
        k0 = 1 if w % 3 == 2 else 2
        if menu != list(range(k0, k_max + 1, 2)):
            menus_ok = False
        preds = [(2**k * w - 1) // 3 for k in menu]
        if any((b - a) % 3 != 1 for a, b in pairwise(preds)):
            phase_ok = False
        for j in range(len(preds) - 2):
            if sum(1 for n in preds[j : j + 3] if n % 3 == 0) != 1:
                phase_ok = False
    checker.check(
        f'Lemma 1: menus are k0 + 2Z, k0 in {{1, 2}} by w mod 3, '
        f'never start-4 (fertile odd w <= {n_max})',
        menus_ok,
    )
    checker.check(
        f'Lemma 2: predecessors step +1 mod 3, exactly one '
        f'sterile per consecutive triple (w <= {n_max})',
        phase_ok,
    )


# --------------------------------------------------- placement structure


def check_placements(checker: Checker) -> None:
    """Check legs 4-6: placement inventory, minimality, and alternatives.

    Checks termwise minimality of kill-smallest, the struck recipe's
    non-membership and its consequence control, and supercritical alternatives.
    """
    placements = {KILL_SMALLEST, KILL_MIDDLE, KILL_LARGEST}
    checker.check(
        'the three 2-of-3 placements survive as {4,6}, {2,6}, '
        '{2,4} per period; struck z^6+z^8 is NOT one of them',
        len(placements) == 3 and STRUCK_FMIN not in placements,
    )

    # termwise minimality at every bracket rational used in leg 1
    minimal = True
    for p, q in (THETA_BRACKET_LO, THETA_BRACKET_HI, *QUESTION_POINTS):
        for z in power_bracket(1, 2, p, q):
            f1 = z**4 + z**6
            f2 = z**2 + z**6
            f3 = z**2 + z**4
            if not f1 < f2 < f3:
                minimal = False
    checker.check(
        'Lemma 3: kill-smallest numerator is the strict termwise '
        'minimum at every certificate rational',
        minimal,
    )

    # alternative placements supercritical at all three question points
    margins = {
        KILL_MIDDLE: (Fraction(140, 100), Fraction(102, 100), Fraction(146, 100)),
        KILL_LARGEST: (Fraction(166, 100), Fraction(124, 100), Fraction(173, 100)),
    }
    points = (QUESTION_POINTS[0], QUESTION_POINTS[1], THETA_BRACKET_HI)
    for exponents, floors in margins.items():
        for (p, q), floor in zip(points, floors):
            lo, _ = mass_bracket(exponents, p, q)
            checker.check(
                f'any-placement floor: M_{exponents}({p}/{q}) > '
                f'{float(floor)} > 1 (supercritical)',
                lo > floor,
            )

    # consequence control: the struck recipe is far subcritical at the
    # certified bracket's lower end
    _, hi = mass_bracket(STRUCK_FMIN, *THETA_BRACKET_LO)
    checker.check(
        'control: struck f_min recipe is subcritical at 407/1024 '
        '(M_fmin < 0.6) -- the strike was consequential',
        hi < Fraction(6, 10),
    )


# ----------------------------------------------------------------- main


def main() -> int:
    """Run all L150 verification checks."""
    arguments = evidence_parser(
        'Verify L150: faces-only pessimal exponent bracket, the NOs, the '
        'realization and phase lemmas, and the placement structure.'
    ).parse_args()
    checker = Checker()
    check_mass_certificates(checker)
    n_max = 10**4 if arguments.quick else 10**6
    check_realization(checker, n_max)
    check_placements(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
