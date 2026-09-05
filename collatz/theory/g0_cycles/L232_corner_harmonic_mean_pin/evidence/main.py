#!/usr/bin/env python3
"""Evidence for L232 (composite C3: harmonic-mean pin / forced spread).

What this checks
----------------
The pin clause consumes the corner cell and the C2 floor pin ONLY;
the spread clause adds L229's window. This leg certifies exactly the
numeric facts the proof consumes, then runs the twin gate:

1. The convergent chain reproduces the pinned corner cell (q', p'),
   and the margin Lambda(q') is certified strictly positive inside
   the pinned enclosure [8.900755224e-23, 8.900755225e-23].
2. The squeeze slack, exact rationals end to end:
   0.51/(3(X0+1)) = 7.200e-23 <= 2^-73 = 1.059e-22.
3. The pin q'/(3 Lambda(q')) = 7.700928e41 and its certified floor
   H_min = q'/(3 Lambda(q')(1 + 2^-73)) > 7.70092775e41 (a strict
   lower bound prints rounded DOWN; 10-digit half-up value
   7.700927756e41), with H_min > 2^139.14 (the threshold separation)
   and the pin below 2^139.145 (so the printed exponent 139.14 is
   the correct two-decimal rounding).
4. The spread arithmetic against L229's window upper end:
   1.723356e22 < 2^73.87 and H_min > 2^65 * 1.723356e22, so any
   corner cycle spans at least 65 bits internally.
5. The twin gate (the identity finds, never excludes), on cycles
   WALKED from their seeds (not hardcoded element lists): Lemma 1
   holds with zero width on the 3n+1 trivial cycle, Lemma 1' on all
   three realized 3n-1 cycles; the 17-cycle's reciprocal sum
   7708366599/39367553225 = 0.195805... and harmonic mean
   275572872575/7708366599 ≈ 35.75 (35.749839...) reproduce exactly; the mirrored
   enclosure admits the cycle (0.195805 <= 3|Lambda'| = 0.197001).

Exact arithmetic only (integers and Fractions; the interval endpoints
are outward-rounded dyadics).  Deterministic.  Order predicates raise
on straddle rather than guess.  Exit 0 iff all checks pass.

Runtime: ~0.5 s at the default BITS = 500 (--quick is accepted for
harness uniformity and changes nothing; pass --bits 700 for the
stability rerun, ~1 s: every check must hold at both precisions).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

sys.path.insert(0, f'{__file__.rsplit("/", 1)[0]}/util')

from w92_core import (
    IV,
    P42,
    P43,
    P44,
    Q42,
    Q43,
    Q44,
    W92,
    X0,
    Pow2Ladder,
    matches_print,
    parse_dec,
)

# L229's window upper end (equal, up to the print's rounding, to
# X* + 1 for the closing price X* recorded on L230).
WINDOW_HI = parse_dec('1.723356e22')


def walk_cycle(seed, twin):
    """Walk the shortcut (twin) map from seed until it returns.

    Returns (odd_elements, K, A) for the cycle through seed; raises if
    the orbit fails to close within a small bound (these cycles have
    at most 11 steps).
    """
    odd_elements, steps, n = [], 0, seed
    while True:
        if n % 2:
            odd_elements.append(n)
            n = (3 * n - 1) // 2 if twin else (3 * n + 1) // 2
        else:
            n //= 2
        steps += 1
        if n == seed:
            return odd_elements, len(odd_elements), steps
        if steps > 20:
            raise AssertionError(f'orbit of {seed} did not close')


def ledger_product(odd_elements, twin):
    """The exact ledger product prod(1 -+ 1/(3x)) over the odd elements."""
    product = Fraction(1)
    for x in odd_elements:
        product *= 1 - Fraction(1, 3 * x) if twin else 1 + Fraction(1, 3 * x)
    return product


def main():
    parser = evidence_parser(
        'Verify L232: the harmonic-mean pin at the corner cell '
        "(q', p') over the C2 floor -- the squeeze slack, the pin "
        'and its 2^139.14 threshold, the 65-bit spread against '
        "L229's window -- and the twin gate on exact rationals."
    )
    parser.add_argument(
        '--bits',
        type=int,
        default=500,
        help='working precision in fractional bits (stability rerun: 700)',
    )
    arguments = parser.parse_args()
    bits = arguments.bits
    checker = Checker()

    # 1. the corner cell and its margin
    context = W92(bits=bits)
    checker.check(
        'certified convergent chain reproduces the pinned constants '
        '(p_42, q_42), (p_43, q_43), (p_44, q_44)',
        context.convergents[42] == (P42, Q42)
        and context.convergents[43] == (P43, Q43)
        and context.convergents[44] == (P44, Q44),
    )
    lam = context.lam(Q43)
    checker.check(
        "Lambda(q') certified strictly positive",
        lam.gt(0),
    )
    checker.check(
        "Lambda(q') inside the pinned enclosure "
        '[8.900755224e-23, 8.900755225e-23]',
        lam.gt(parse_dec('8.900755224e-23'))
        and lam.lt(parse_dec('8.900755225e-23')),
    )

    # 2. the squeeze slack (exact rationals end to end)
    slack = Fraction(51, 100) / (3 * (X0 + 1))
    two_to_minus_73 = Fraction(1, 2**73)
    checker.check(
        '0.51/(3(X0+1)) reproduces 7.200e-23',
        matches_print(IV.exact(slack, bits), '7.200e-23'),
    )
    checker.check(
        '2^-73 reproduces 1.059e-22',
        matches_print(IV.exact(two_to_minus_73, bits), '1.059e-22'),
    )
    checker.check(
        '0.51/(3(X0+1)) <= 2^-73 (exact rational comparison)',
        slack <= two_to_minus_73,
    )

    # 3. the pin and the threshold
    pin = Q43 / (lam * 3)
    h_min = Q43 / (lam * 3 * (1 + two_to_minus_73))
    checker.check(
        "pin q'/(3 Lambda(q')) reproduces 7.700928e41",
        matches_print(pin, '7.700928e41'),
    )
    checker.check(
        'H_min certified > 7.70092775e41 (lower bound, rounded-down print)',
        h_min.gt(parse_dec('7.70092775e41')),
    )
    checker.check(
        'H_min reproduces 7.700927756e41 (10-digit half-up)',
        matches_print(h_min, '7.700927756e41'),
    )
    ladder = Pow2Ladder(bits)
    checker.check(
        'H_min > 2^139.14 (certified threshold separation)',
        h_min.gt(ladder.at(Fraction(13914, 100))),
    )
    checker.check(
        'pin < 2^139.145 (the printed exponent 139.14 is the correct '
        'two-decimal rounding)',
        pin.lt(ladder.at(Fraction(139145, 1000))),
    )

    # 4. the spread arithmetic against L229's window upper end
    checker.check(
        "window upper end 1.723356e22 < 2^73.87 (certified)",
        IV.exact(WINDOW_HI, bits).lt(ladder.at(Fraction(7387, 100))),
    )
    checker.check(
        'H_min > 2^65 * 1.723356e22 (certified: at least 65 bits of '
        'internal spread)',
        h_min.gt(2**65 * WINDOW_HI),
    )

    # 5. the twin gate: walked cycles, zero-width ledger identities
    trivial_odd, trivial_k, trivial_a = walk_cycle(1, twin=False)
    checker.check(
        'the 3n+1 trivial cycle walks to (K, A) = (1, 2)',
        (trivial_odd, trivial_k, trivial_a) == ([1], 1, 2),
    )
    checker.check(
        'Lemma 1 zero-width on the trivial cycle: '
        'prod(1 + 1/(3x)) = 2^2/3^1 exactly',
        ledger_product(trivial_odd, twin=False)
        == Fraction(2**trivial_a, 3**trivial_k),
    )
    twin_cells = {}
    for seed in (1, 5, 17):
        odd_elements, k, a = walk_cycle(seed, twin=True)
        twin_cells[seed] = (odd_elements, k, a)
        checker.check(
            f'Lemma 1\' zero-width on the twin cycle through {seed}: '
            'prod(1 - 1/(3x)) = 2^A/3^K exactly',
            ledger_product(odd_elements, twin=True) == Fraction(2**a, 3**k),
        )
    checker.check(
        'the twin cycles walk to cells (1, 1), (2, 3), (7, 11)',
        (twin_cells[1][1:], twin_cells[5][1:], twin_cells[17][1:])
        == ((1, 1), (2, 3), (7, 11)),
    )

    # the 17-cycle's reciprocal sum and harmonic mean, exact
    odd_17 = twin_cells[17][0]
    checker.check(
        'the 17-cycle walks the odd elements {17, 25, 37, 55, 41, 61, 91}',
        sorted(odd_17) == [17, 25, 37, 41, 55, 61, 91],
    )
    recip_sum = sum(Fraction(1, x) for x in odd_17)
    checker.check(
        '17-cycle Sum 1/x = 7708366599/39367553225 exactly',
        recip_sum == Fraction(7708366599, 39367553225),
    )
    checker.check(
        '17-cycle Sum 1/x reproduces 0.195805',
        matches_print(IV.exact(recip_sum, bits), '0.195805'),
    )
    harmonic_mean = 7 / recip_sum
    checker.check(
        '17-cycle harmonic mean = 275572872575/7708366599 exactly',
        harmonic_mean == Fraction(275572872575, 7708366599),
    )
    checker.check(
        '17-cycle harmonic mean reproduces 35.75',
        matches_print(IV.exact(harmonic_mean, bits), '35.75'),
    )

    # the mirrored enclosure admits the 17-cycle
    twin_margin = context.ln2 * 11 - context.ln3 * 7
    checker.check(
        "twin margin Lambda' = 11 ln 2 - 7 ln 3 certified negative",
        twin_margin.lt(0),
    )
    admit_bound = -twin_margin * 3
    checker.check(
        "3|Lambda'| reproduces 0.197001",
        matches_print(admit_bound, '0.197001'),
    )
    checker.check(
        "mirrored enclosure admits the 17-cycle: Sum 1/x <= 3|Lambda'| "
        '(certified)',
        admit_bound.gt(recip_sum),
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
