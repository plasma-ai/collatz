#!/usr/bin/env python3
"""Fresh finite checks for L557's any-defect and run-fraction package.

The quantified mathematics is proved in ``_proof.md``.  This program exercises
its finite-checkable seams:

* the affine recurrence where the ``+1`` enters;
* the any-defect congruence, unique least valuation, wrap exclusion, and exact
  least-representative identity;
* the f=1 coset formula and f=2 controlled perturbation;
* the unique power-of-three S-unit conductor in a bounded exponent box;
* the index-three inclusion ``<8> < <2>`` at small 3-power moduli; and
* the alpha-dependent DIV coefficient on every small expanding budget pair.

All structural checks use exact integer or ``Fraction`` arithmetic through the
shared ``tools`` evidence harness.  Decimal arithmetic at 90-digit precision
is only a redundant check of explicitly displayed logarithmic constants.
``--quick`` reduces the finite ranges.  The program deliberately uses
explicit raising checks rather than optimization-sensitive language.
"""

from __future__ import annotations

import itertools
import random
import sys
import time
from collections.abc import Callable, Iterable, Sequence
from decimal import Decimal, localcontext
from fractions import Fraction

from tools import Checker, evidence_parser

Word = tuple[int, ...]
G: Word = (1, 2)
F: Word = (2,)


class Requirements:
    """Count substantive successful checks and raise on the first failure."""

    def __init__(self) -> None:
        self.count = 0

    def require(self, condition: bool, message: object = '') -> None:
        """Record one mathematical check, raising independently of ``-O``."""

        if not condition:
            raise AssertionError(message)
        self.count += 1


CHECKS = Requirements()


def fold(word: Sequence[int]) -> tuple[int, int]:
    """Return ``(A_w,c_w)`` for the plus-map affine word."""

    budget = 0
    carry = 0
    for exponent in word:
        if exponent < 1:
            raise ValueError(('nonpositive exponent', word))
        carry = 3 * carry + (1 << budget)
        budget += exponent
    return budget, carry


def gamma_fraction(word: Sequence[int]) -> Fraction:
    """Return the rational value whose 3-adic image is ``gamma_w``."""

    budget, carry = fold(word)
    return Fraction(carry, 1 << budget)


def gamma_representative(word: Sequence[int]) -> int:
    """Return the least positive representative of ``gamma_w mod 3^|w|``."""

    budget, carry = fold(word)
    modulus = 3 ** len(word)
    residue = carry * pow(1 << budget, -1, modulus) % modulus
    CHECKS.require(residue != 0, ('zero gamma class', word))
    return residue


def gf_word(ks: Sequence[int]) -> Word:
    """Build ``G^k_0 F G^k_1 ... F G^k_f``."""

    word = G * ks[0]
    for exponent in ks[1:]:
        word += F + G * exponent
    return word


def closed_residue(ks: Sequence[int]) -> tuple[int, int]:
    """Return ``(H_w mod 3^tau,tau)`` from L557(a)'s displayed sum."""

    defects = len(ks) - 1
    total_runs = sum(ks)
    tau = 2 * total_runs + defects
    modulus = 3**tau
    residue = 0
    for j in range(1, defects + 1):
        suffix_runs = sum(ks[j:])
        exponent_three = 2 * suffix_runs + defects - j + 1
        exponent_two = 3 * suffix_runs + 2 * (defects - j) + 1
        residue += 3**exponent_three * pow(2, -exponent_two, modulus)
    residue %= modulus
    CHECKS.require(residue != 0, ('zero closed residue', tuple(ks)))
    return residue, tau


def valuation_three(value: int) -> int:
    """Return the exact 3-adic valuation of a positive integer."""

    if value <= 0:
        raise ValueError(('nonpositive valuation input', value))
    valuation = 0
    while value % 3 == 0:
        value //= 3
        valuation += 1
    return valuation


def check_affine_sign_site(quick: bool) -> str:
    """Check the one-letter recurrence and both shifted block maps exactly."""

    max_length = 3 if quick else 5
    words: list[Word] = [()]
    for length in range(1, max_length + 1):
        words.extend(itertools.product(range(1, 5), repeat=length))

    cases = 0
    for word in words:
        gamma = gamma_fraction(word)
        for exponent in range(1, 6):
            extended = gamma_fraction((*word, exponent))
            CHECKS.require(
                extended == Fraction(3, 1 << exponent) * gamma + Fraction(1, 1 << exponent),
                ('one-letter affine recurrence', word, exponent),
            )
            cases += 1

        shifted = gamma + 5
        CHECKS.require(gamma_fraction((*word, *G)) + 5 == Fraction(9, 8) * shifted)
        CHECKS.require(
            gamma_fraction((*word, *F)) + 5 == Fraction(3, 4) * shifted + Fraction(3, 2)
        )
    return f'{cases} appended-letter cases and {2 * len(words)} block maps'


def any_defect_case(ks: Sequence[int]) -> None:
    """Check every finite-checkable assertion of L557(a)--(b) in one case."""

    defects = len(ks) - 1
    if defects < 1 or ks[0] < 1 or min(ks[1:], default=0) < 0:
        raise ValueError(('outside L557 domain', tuple(ks)))
    word = gf_word(ks)
    total_runs = sum(ks)
    tau = 2 * total_runs + defects
    CHECKS.require(len(word) == tau, ('length', tuple(ks), len(word), tau))
    budget, _ = fold(word)
    CHECKS.require(budget == 3 * total_runs + 2 * defects, ('budget', tuple(ks)))

    modulus = 3**tau
    representative = gamma_representative(word)
    closed, closed_tau = closed_residue(ks)
    CHECKS.require(closed_tau == tau)
    CHECKS.require(
        (representative + 5 - closed) % modulus == 0,
        ('closed class', tuple(ks), representative, closed),
    )

    final_run = ks[-1]
    exponent = 2 * final_run + 1
    conductor_exponent = 2 * (total_runs - final_run) + defects - 1
    CHECKS.require(
        conductor_exponent == tau - exponent,
        ('conductor exponent', tuple(ks)),
    )
    CHECKS.require(
        conductor_exponent >= defects + 1,
        ('conductor floor', tuple(ks), conductor_exponent),
    )
    CHECKS.require(
        valuation_three(closed) == exponent,
        ('least valuation', tuple(ks), closed),
    )
    unit = closed // 3**exponent
    CHECKS.require(1 <= unit < 3**conductor_exponent, ('unit range', tuple(ks), unit))
    CHECKS.require(unit % 3 != 0, ('unit', tuple(ks), unit))
    CHECKS.require(
        unit % 3 == pow(2, -(3 * final_run + 1), 3),
        ('leading unit', tuple(ks), unit % 3),
    )

    if final_run == 0:
        CHECKS.require(unit % 3 == 2 and closed >= 6, ('zero-tail wrap floor', tuple(ks)))
    else:
        CHECKS.require(closed >= 27, ('positive-tail wrap floor', tuple(ks)))
    CHECKS.require(
        representative + 5 == closed,
        ('integer wrap', tuple(ks), representative + 5, closed),
    )

    if defects == 1:
        first_run, last_run = ks
        conductor = 3 ** (2 * first_run)
        expected_unit = pow(2, -(3 * last_run + 1), conductor)
        CHECKS.require(unit == expected_unit, ('one-defect unit', tuple(ks)))
        order_eight = 2 * 3 ** (2 * first_run - 2)
        coset_value = 4 * pow(8, (-1 - last_run) % order_eight, conductor) % conductor
        CHECKS.require(unit == coset_value, ('one-defect coset', tuple(ks)))

    if defects == 2:
        k0, k1, k2 = ks
        conductor = 3 ** (2 * (k0 + k1) + 1)
        lead = pow(2, -(3 * k2 + 1), conductor)
        perturbation = 1 + 3 ** (2 * k1 + 1) * pow(2, -(3 * k1 + 2), conductor)
        expected_unit = lead * perturbation % conductor
        CHECKS.require(unit == expected_unit, ('two-defect perturbation', tuple(ks)))


def exhaustive_ks(max_defects: int, max_run: int) -> Iterable[tuple[int, ...]]:
    """Yield the bounded rectangular grid with ``k_0>=1``."""

    for defects in range(1, max_defects + 1):
        for ks in itertools.product(range(max_run + 1), repeat=defects + 1):
            if ks[0] >= 1:
                yield ks


def check_any_defect(quick: bool) -> str:
    """Check two exhaustive grids and a deterministic off-grid sample."""

    grids = [(2, 4), (3, 2)] if quick else [(3, 6), (4, 3)]
    tested = 0
    for max_defects, max_run in grids:
        for ks in exhaustive_ks(max_defects, max_run):
            any_defect_case(ks)
            tested += 1

    rng = random.Random(0x557A11)
    random_cases = 60 if quick else 240
    for _ in range(random_cases):
        defects = rng.randint(1, 8)
        ks = [rng.randint(1, 18), *(rng.randint(0, 18) for _ in range(defects))]
        any_defect_case(ks)
        tested += 1
    return f'{tested} words, including {random_cases} deterministic off-grid cases'


def power_of_three_exponent(value: int) -> int | None:
    """Return q when ``value=3^q`` with q>=1, and otherwise return ``None``."""

    if value < 3:
        return None
    exponent = 0
    while value % 3 == 0:
        value //= 3
        exponent += 1
    return exponent if value == 1 else None


def cyclic_subgroup(base: int, modulus: int) -> set[int]:
    """Enumerate the subgroup generated by ``base`` modulo ``modulus``."""

    result: set[int] = set()
    value = 1
    while value not in result:
        result.add(value)
        value = value * base % modulus
    CHECKS.require(value == 1, ('subgroup did not return to identity', base, modulus))
    return result


def check_conductor_fence(quick: bool) -> str:
    """Check the unique exception and the index-three subgroup finite shadows."""

    exponent_bound = 30 if quick else 60
    matches: set[tuple[int, int, int]] = set()
    for exponent_two in range(exponent_bound + 1):
        for exponent_three in range(exponent_bound + 1):
            difference = abs((1 << exponent_two) - 3**exponent_three)
            power = power_of_three_exponent(difference)
            if power is not None:
                matches.add((power, exponent_two, exponent_three))
    CHECKS.require(matches == {(1, 2, 0)}, ('power-of-three S-units', sorted(matches)))

    parity_bound = 60 if quick else 160
    for exponent in range(1, parity_bound + 1):
        residue = (1 + 3**exponent) % 8
        CHECKS.require(residue == (4 if exponent % 2 else 2), ('mod-8 split', exponent))
        if exponent >= 2:
            value = 1 + 3**exponent
            CHECKS.require(value & (value - 1) != 0, ('unexpected power of two', exponent))

    max_modulus_exponent = 7 if quick else 10
    for exponent in range(2, max_modulus_exponent + 1):
        modulus = 3**exponent
        group_two = cyclic_subgroup(2, modulus)
        group_eight = cyclic_subgroup(8, modulus)
        phi = 2 * 3 ** (exponent - 1)
        CHECKS.require(len(group_two) == phi, ('order of 2', exponent, len(group_two)))
        CHECKS.require(
            len(group_eight) == phi // 3,
            ('order of 8', exponent, len(group_eight)),
        )
        CHECKS.require(group_eight < group_two, ('proper subgroup', exponent))

    return (
        f'exponents A,H<={exponent_bound}; sole match (q,A,H)=(1,2,0); '
        f'mod-8 split through q={parity_bound}; subgroups through 3^{max_modulus_exponent}'
    )


def log2_decimal(value: Decimal) -> Decimal:
    """High-precision base-two logarithm."""

    return value.ln() / Decimal(2).ln()


def check_run_fraction(quick: bool) -> str:
    """Check all displayed coefficient identities on small expanding budgets."""

    length_bound = 45 if quick else 120
    with localcontext() as context:
        context.prec = 90
        log_three = log2_decimal(Decimal(3))
        loss = log_three - 1
        upper = loss / log_three
        lower = loss / (2 * log_three - 1)
        second = (Decimal(2) * loss / 3) / (1 + Decimal(2) * loss / 3)
        tolerance = Decimal('1e-75')

        CHECKS.require(abs(loss / (1 + loss) - upper) < tolerance)
        CHECKS.require(abs(loss / (Decimal('1.5') + loss) - second) < tolerance)

        pairs = 0
        exact_second = 0
        for length in range(1, length_bound + 1):
            previous: Decimal | None = None
            for budget in range(length, 2 * length + 1):
                if (1 << budget) >= 3**length:
                    continue
                coefficient = Decimal(length) * loss / (
                    Decimal(budget) + Decimal(length) * loss
                )
                CHECKS.require(
                    lower < coefficient <= upper + tolerance,
                    ('coefficient interval', length, budget, coefficient),
                )
                if previous is not None:
                    CHECKS.require(
                        coefficient < previous,
                        ('strict budget monotonicity', length, budget),
                    )
                previous = coefficient
                if 2 * budget == 3 * length:
                    CHECKS.require(abs(coefficient - second) < tolerance)
                    exact_second += 1
                pairs += 1

        if pairs == 0 or exact_second == 0:
            raise RuntimeError(('empty run-fraction test domain', pairs, exact_second))
        return (
            f'{pairs} expanding integer (ell,alpha) pairs through ell={length_bound}; '
            f'{exact_second} exact alpha=3ell/2 pairs; coefficient interval '
            f'({lower:.10f},{upper:.10f}]'
        )


def record(checker: Checker, name: str, function: Callable[[], str]) -> None:
    """Run one group and report its verdict through ``Checker``."""

    try:
        detail = function()
    except AssertionError as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)
        print(f'    {detail}')


def main() -> None:
    """Run the complete deterministic suite."""

    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    started = time.monotonic()
    record(checker, 'affine plus-one sign-site', lambda: check_affine_sign_site(args.quick))
    record(checker, 'any-defect representative identity', lambda: check_any_defect(args.quick))
    record(checker, 'power-of-three conductor fence', lambda: check_conductor_fence(args.quick))
    record(checker, 'uniform-alpha run-fraction coefficient', lambda: check_run_fraction(args.quick))
    elapsed = time.monotonic() - started
    print(
        f'L557 finite checks completed in {elapsed:.3f}s; '
        f'{CHECKS.count} substantive checks; '
        f'mode={"quick" if args.quick else "full"}'
    )
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
