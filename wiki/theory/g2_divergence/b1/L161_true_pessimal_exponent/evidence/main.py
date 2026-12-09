#!/usr/bin/env python3
"""Evidence for L161 (true pessimal exponent -- refuted as stated).

What this checks
----------------
1. The fence-failure witness and census (refutation, Lemma R1):
   17 = (2^2 * 13 - 1)/3 is a genuine shift-2 backward odd step, and
   for every fertile odd w <= N the admissible shift menu is
   k0(w) + 2Z with k0(w) in {1, 2} -- no menu starts at 4, so the
   claim's {4, 6, 8, ...} fence is realized by no fertile root.
2. The gap identity (Lemma R2): at every certificate rational,
   (z^4+z^6)/(1-z^6) - (z^6+z^8)/(1-z^6) = z^4(1-z^4)/(1-z^6) > 0
   exactly -- the claimed f_min sits strictly below every realizable
   canonical placement.
3. The refutation's bracket comparison: 147/512 < 407/1024 exactly
   (the claimed bracket is disjoint from and strictly below the
   canonical floor bracket), and the canonical floor endpoints are
   re-certified: M(407/1024) > 1.0023 > 1 > 0.9993 > M(51/128) for
   f = (z^4+z^6)/(1-z^6).
4. The four surviving mass certificates about f_min, the other two
   of the six being leg 3's canonical floor endpoints (exact rational
   brackets with denominator 10^80 from 80-digit decimal seeds, decided
   by exact q-th powering, endpoint substitution sound by separate
   monotonicity in z and 3^theta):
   M_min(293/1024) > 1.0014 > 1 > 0.9962 > M_min(147/512);
   M_min(27/64) < 0.518; M_min(21/32) < 0.202.
5. The placement-minimum mechanism (Lemma S1), both groupings:
   termwise minimality/maximality per triple checked exhaustively
   over all 3^8 placements of the first 8 triples at the exact
   sample values z = 1/2, 7/10, 9/10, for the start-4 grouping
   (claim (i)) AND the canonical grouping (which re-derives the L150
   reading).
6. Atlas identities (surviving arithmetic): all six exact rational
   endpoint identities; plus the killed consequence control -- the
   realized friendliest placement (z^2+z^4)/(1-z^6) is certified
   supercritical at 27/64 (M > 1.66), so no faces-only NO at 27/64
   from the friendliest side.

Exact integer/Fraction arithmetic in every decided inequality.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.5 s (--quick, census N = 10^4), ~2 s (default, N = 10^6).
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


CLAIMED_FMIN = (6, 8)  # the claim's kill-smallest, start-4 grouping
CANONICAL_FLOOR = (4, 6)  # canonical kill-smallest (the L150 reading)
CANONICAL_FRIENDLIEST = (2, 4)  # canonical kill-largest

CLAIMED_BRACKET = ((293, 1024), (147, 512))
FLOOR_BRACKET = ((407, 1024), (51, 128))
QUESTION_POINTS = ((27, 64), (21, 32))
CERT_RATIONALS = CLAIMED_BRACKET + FLOOR_BRACKET + QUESTION_POINTS


# ------------------------------------------------------- refutation legs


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


def check_fence_failure(checker: Checker, n_max: int, k_max: int = 9) -> None:
    """Check leg 1: the shift-2 witness and the never-start-4 census."""
    checker.check(
        'witness: (2^2 * 13 - 1)/3 = 17, a positive odd integer '
        '(genuine shift-2 backward odd step)',
        (2**2 * 13 - 1) % 3 == 0 and (2**2 * 13 - 1) // 3 == 17 and 17 % 2 == 1,
    )
    menus_ok = True
    for w in range(1, n_max + 1, 2):
        if w % 3 == 0:
            continue
        k0 = 1 if w % 3 == 2 else 2
        if admissible_shifts(w, k_max) != list(range(k0, k_max + 1, 2)):
            menus_ok = False
    checker.check(
        f'census: every fertile odd w <= {n_max} has menu '
        f'k0 + 2Z, k0 in {{1, 2}} -- never start-4',
        menus_ok,
    )


def check_gap_and_floor(checker: Checker) -> None:
    """Check legs 2-3: gap identity, bracket disjunction, and floor endpoints."""
    gap_ok = True
    for p, q in CERT_RATIONALS:
        for z in power_bracket(1, 2, p, q):
            lhs = (z**4 + z**6) / (1 - z**6) - (z**6 + z**8) / (1 - z**6)
            if lhs != z**4 * (1 - z**4) / (1 - z**6) or lhs <= 0:
                gap_ok = False
    checker.check(
        'Lemma R2 gap identity: canonical floor minus claimed '
        'f_min = z^4(1-z^4)/(1-z^6) > 0 at every certificate '
        'rational',
        gap_ok,
    )
    checker.check(
        'bracket disjunction: 147/512 < 407/1024 (claimed bracket '
        'strictly below the canonical floor bracket)',
        Fraction(147, 512) < Fraction(407, 1024),
    )
    lo, _ = mass_bracket(CANONICAL_FLOOR, *FLOOR_BRACKET[0])
    checker.check(
        'canonical floor: M(407/1024) > 1.0023 > 1', lo > Fraction(10023, 10000)
    )
    _, hi = mass_bracket(CANONICAL_FLOOR, *FLOOR_BRACKET[1])
    checker.check('canonical floor: M(51/128) < 0.9993 < 1', hi < Fraction(9993, 10000))


# --------------------------------------------------------- survivors


def check_mass_certificates(checker: Checker) -> None:
    """Check leg 4: the four surviving certificates about f_min."""
    lo, _ = mass_bracket(CLAIMED_FMIN, *CLAIMED_BRACKET[0])
    checker.check(
        'survivor (ii): M_min(293/1024) > 1.0014 > 1', lo > Fraction(10014, 10000)
    )
    _, hi = mass_bracket(CLAIMED_FMIN, *CLAIMED_BRACKET[1])
    checker.check(
        'survivor (ii): M_min(147/512) < 0.9962 < 1', hi < Fraction(9962, 10000)
    )
    _, hi2764 = mass_bracket(CLAIMED_FMIN, *QUESTION_POINTS[0])
    checker.check(
        'survivor (iv): M_min(27/64) < 0.518 < 1', hi2764 < Fraction(518, 1000)
    )
    _, hi2132 = mass_bracket(CLAIMED_FMIN, *QUESTION_POINTS[1])
    checker.check(
        'survivor (iv): M_min(21/32) < 0.202 < 1', hi2132 < Fraction(202, 1000)
    )


def check_placement_minimum(checker: Checker) -> None:
    """Check leg 5: Lemma S1 exhaustively over all 3^8 placements of 8 triples."""
    for label, start in (
        ('start-4 grouping (claim (i))', 4),
        ('canonical grouping (L150 reading)', 2),
    ):
        triples = [
            (start + 6 * j, start + 6 * j + 2, start + 6 * j + 4) for j in range(8)
        ]
        ok = True
        for z in (Fraction(1, 2), Fraction(7, 10), Fraction(9, 10)):
            fmin = sum(z ** t[1] + z ** t[2] for t in triples)
            fmax = sum(z ** t[0] + z ** t[1] for t in triples)
            for kills in product(range(3), repeat=8):
                f = sum(
                    sum(z ** t[i] for i in range(3) if i != kill)
                    for t, kill in zip(triples, kills)
                )
                if not fmin <= f <= fmax:
                    ok = False
        checker.check(
            f'Lemma S1, {label}: kill-smallest/-largest are the '
            f'termwise min/max over all 3^8 placements of 8 '
            f'triples at exact sample rationals z = 1/2, 7/10, '
            f'9/10',
            ok,
        )


def check_atlas(checker: Checker) -> None:
    """Check leg 6: the six exact identities and the killed consequence."""
    identities = (
        (Fraction(407, 1024) - Fraction(147, 512), Fraction(113, 1024)),
        (Fraction(51, 128) - Fraction(293, 1024), Fraction(115, 1024)),
        (Fraction(149, 256) - Fraction(147, 512), Fraction(151, 512)),
        (Fraction(149, 256) - Fraction(293, 1024), Fraction(303, 1024)),
        (Fraction(149, 256) - Fraction(51, 128), Fraction(47, 256)),
        (Fraction(149, 256) - Fraction(407, 1024), Fraction(189, 1024)),
    )
    checker.check(
        'atlas: all six endpoint identities hold as exact '
        'rational arithmetic (channel-3 semantics only survives)',
        all(got == want for got, want in identities),
    )
    lo, _ = mass_bracket(CANONICAL_FRIENDLIEST, *QUESTION_POINTS[0])
    checker.check(
        'killed consequence: realized friendliest placement is '
        'supercritical at 27/64, M > 1.66 (no faces-only NO '
        'there)',
        lo > Fraction(166, 100),
    )


def main() -> int:
    """Run all L161 verification checks."""
    arguments = evidence_parser(
        'Verify L161 (refuted as stated): the fence-failure witness and '
        'census, the gap identity, the canonical floor endpoints, the four '
        'surviving f_min mass certificates, the placement-minimum '
        'mechanism, and the atlas identities.'
    ).parse_args()
    checker = Checker()
    n_max = 10**4 if arguments.quick else 10**6
    check_fence_failure(checker, n_max)
    check_gap_and_floor(checker)
    check_mass_certificates(checker)
    check_placement_minimum(checker)
    check_atlas(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
