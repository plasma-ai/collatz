#!/usr/bin/env python3
"""Fresh finite checks for the repaired L403 pointwise-strata package.

The mathematics in the claim is proved algebraically in ``_proof.md``.  This
program independently exercises every finite-checkable seam:

* the signed affine fold, suffix pinning, and NPT congruence/floor;
* positive integral fixed points versus exact realized cycles, for both signs;
* an exhaustive cycle-minimum census below a stated finite bound;
* the BTF pivot congruence, integrality, floor, and actual-follower exception;
* K-RUN/K-TAIL positivity, divisibility, transport, and the DIV algebra;
* both arbitrary-alphabet and {1,2}-alphabet subcritical SI-window bounds;
* the two wording-regression witnesses: the 3n-1 17-cycle and the contracting
  ``(2)^m`` tail at ``y = 1``;
* the F1 representative formula and coset-segment identity.

All discrete and logarithmic checks use exact integer/Fraction arithmetic
through the shared ``tools`` evidence harness; ``Decimal`` logarithms are used
only to format the displayed tightest DIV log margin in the summary line.
``--quick`` reduces the exhaustive ranges.  Expected runtime is under ten
seconds in either mode on a laptop.  Exit 0 means every stated finite check
passed; it does not turn finite tests into a proof of the quantified theorems.
"""

from __future__ import annotations

import itertools
import random
import sys
import time
from collections.abc import Callable, Iterator, Sequence
from decimal import Decimal, localcontext
from fractions import Fraction

from tools import Checker, evidence_parser

Word = tuple[int, ...]


class Requirements:
    """Count substantive assertions and raise (never ``assert``) on failure."""

    def __init__(self) -> None:
        """Initialize the instance."""
        self.assertions = 0

    def require(self, condition: bool, message: object = '') -> None:
        """Raise on a failed finite check and count successful assertions."""

        if not condition:
            raise AssertionError(message)
        self.assertions += 1


CHECKS = Requirements()


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer."""

    if n <= 0:
        raise ValueError(f'v2 expects a positive integer, got {n}')
    return (n & -n).bit_length() - 1


def fold(word: Sequence[int], sign: int = 1) -> tuple[int, int]:
    """Return ``(A_w,c_w)`` for ``(3^len(w) x + c_w)/2^A_w``."""

    if sign not in (-1, 1):
        raise ValueError(f'sign must be +-1, got {sign}')
    budget = 0
    carry = 0
    for exponent in word:
        if exponent < 1:
            raise ValueError(f'word exponent must be >= 1, got {exponent}')
        carry = 3 * carry + sign * (1 << budget)
        budget += exponent
    return budget, carry


def affine_value(word: Sequence[int], x: Fraction, sign: int = 1) -> Fraction:
    """Apply the formal signed word map to a rational value."""

    budget, carry = fold(word, sign)
    return (3 ** len(word) * x + carry) / (1 << budget)


def odd_step(x: int, sign: int = 1) -> tuple[int, int]:
    """One exact signed odd-only Syracuse step, returning value and exponent."""

    if x <= 0 or x % 2 != 1:
        raise ValueError(f'odd_step expects a positive odd integer, got {x}')
    numerator = 3 * x + sign
    if numerator <= 0:
        raise ValueError(f'odd_step numerator must be positive, got {numerator}')
    exponent = v2(numerator)
    return numerator >> exponent, exponent


def follow(x: int, word: Sequence[int], sign: int = 1) -> int | None:
    """Follow ``word`` iff every prescribed exponent is exact."""

    if x <= 0 or x % 2 == 0:
        return None
    for exponent in word:
        numerator = 3 * x + sign
        if numerator <= 0 or v2(numerator) != exponent:
            return None
        x = numerator >> exponent
    return x


def orbit_values(x: int, word: Sequence[int], sign: int = 1) -> list[int]:
    """Return all values along an exact follower, including both endpoints."""

    values = [x]
    for exponent in word:
        numerator = 3 * x + sign
        if numerator <= 0 or v2(numerator) != exponent:
            raise AssertionError(('exact follower mismatch', x, exponent, sign))
        x = numerator >> exponent
        values.append(x)
    return values


def gamma(word: Sequence[int], sign: int = 1, depth: int | None = None) -> int:
    """Least nonnegative residue of the end class at the requested depth."""

    if depth is None:
        depth = len(word)
    if not (1 <= depth <= len(word)):
        raise ValueError(f'depth {depth} out of range for word length {len(word)}')
    budget, carry = fold(word, sign)
    modulus = 3**depth
    return carry * pow(1 << budget, -1, modulus) % modulus


def representative(word: Sequence[int], sign: int = 1, depth: int | None = None) -> int:
    """Least positive representative of the end class."""

    if depth is None:
        depth = len(word)
    residue = gamma(word, sign, depth)
    CHECKS.require(residue != 0, ('nonunit end class', word, sign, depth))
    return residue


def minimal_follower(word: Sequence[int], sign: int = 1) -> int:
    """Least positive exact follower in its class modulo ``2^(A+1)``."""

    budget, carry = fold(word, sign)
    modulus = 1 << (budget + 1)
    residue = (pow(3, -len(word), modulus) * ((1 << budget) - carry)) % modulus
    CHECKS.require(0 < residue < modulus and residue % 2 == 1)
    CHECKS.require(follow(residue, word, sign) is not None, (word, sign, residue))
    return residue


def positive_compositions(total: int, parts: int) -> Iterator[Word]:
    """Generate every ordered positive composition."""

    if parts == 1:
        if total >= 1:
            yield (total,)
        return
    for first in range(1, total - parts + 2):
        for rest in positive_compositions(total - first, parts - 1):
            yield (first, *rest)


def fixed_point(period: Sequence[int], sign: int = 1) -> Fraction:
    """The formal fixed point of the period map."""

    budget, carry = fold(period, sign)
    return Fraction(carry, (1 << budget) - 3 ** len(period))


def check_fold_and_suffix() -> str:
    """Check affine folds, concatenation, and signed suffix pinning."""

    rng = random.Random(0x403A)
    count = 0
    for sign in (-1, 1):
        for _ in range(1200):
            length = rng.randint(2, 12)
            word = tuple(rng.randint(1, 6) for _ in range(length))
            split = rng.randint(1, length - 1)
            left, right = word[:split], word[split:]
            budget, carry = fold(word, sign)
            a_left, c_left = fold(left, sign)
            a_right, c_right = fold(right, sign)
            CHECKS.require(budget == a_left + a_right)
            CHECKS.require(carry == 3 ** len(right) * c_left + (1 << a_left) * c_right)
            x = Fraction(rng.randrange(1, 1000, 2))
            CHECKS.require(
                affine_value(word, x, sign)
                == affine_value(right, affine_value(left, x, sign), sign)
            )
            CHECKS.require(gamma(word, sign, len(right)) == gamma(right, sign))
            count += 1
    return f'{count} signed words'


def npt_case(period: Word, repetitions: int, prefix: Word, sign: int) -> int:
    """Check all selected representatives for one NPT configuration."""

    p = len(period)
    budget, carry = fold(period, sign)
    denominator = (1 << budget) - 3**p
    modulus = 3 ** (p * repetitions)
    word = prefix + period * repetitions
    residue = representative(word, sign, p * repetitions)
    actual_start = minimal_follower(word, sign)
    actual_end = follow(actual_start, word, sign)
    if actual_end is None:
        raise AssertionError(('minimal follower failed to realize word', word, sign))
    candidates = {residue, residue + modulus, residue + 2 * modulus, actual_end}
    x_star = Fraction(carry, denominator)
    if x_star.denominator == 1 and x_star > 0:
        candidates.add(x_star.numerator)

    tested = 0
    for y in candidates:
        CHECKS.require(y > 0)
        CHECKS.require((denominator * y - carry) % modulus == 0)
        exception = x_star.denominator == 1 and y == x_star.numerator
        if exception:
            CHECKS.require(follow(y, period, sign) == y)
        else:
            CHECKS.require(abs(denominator) * y >= modulus - abs(carry))
        tested += 1
    return tested


def check_npt(quick: bool) -> str:
    """Exercise NPT over exhaustive small and deterministic wide cases."""

    rng = random.Random(0x403B)
    periods: list[Word] = []
    max_exhaustive_length = 2 if quick else 3
    for length in range(1, max_exhaustive_length + 1):
        periods.extend(itertools.product(range(1, 5), repeat=length))
    for _ in range(80 if quick else 400):
        periods.append(tuple(rng.randint(1, 7) for _ in range(rng.randint(1, 6))))

    tested = 0
    max_repetitions = 4 if quick else 7
    for sign in (-1, 1):
        for period in periods:
            for repetitions in range(1, max_repetitions + 1):
                prefix = tuple(rng.randint(1, 5) for _ in range(rng.randint(0, 3)))
                tested += npt_case(period, repetitions, prefix, sign)
    return f'{tested} signed representatives, any letters through 7'


def check_fixed_point_classification(quick: bool) -> str:
    """Enumerate positive integral formal fixed points and realize each cycle."""

    # Period 7 is needed for the 17-cycle wording-regression witness.
    max_period = 8
    max_budget = 15 if quick else 20
    word_count = 0
    exception_count = 0
    values: dict[int, set[int]] = {-1: set(), 1: set()}
    for period_length in range(1, max_period + 1):
        for budget in range(period_length, max_budget + 1):
            for period in positive_compositions(budget, period_length):
                word_count += 1
                for sign in (-1, 1):
                    x_star = fixed_point(period, sign)
                    if x_star.denominator == 1 and x_star > 0:
                        x = x_star.numerator
                        CHECKS.require(follow(x, period, sign) == x, (period, sign, x))
                        values[sign].add(x)
                        exception_count += 1
    CHECKS.require(values[1] == {1}, values[1])
    CHECKS.require(
        values[-1] == {1, 5, 7, 17, 25, 37, 41, 55, 61, 91},
        values[-1],
    )
    return (
        f'{word_count} words x both signs; {exception_count} fixed-point hits; '
        f'values plus={sorted(values[1])}, minus={sorted(values[-1])}'
    )


def canonical_cycle(cycle: list[int]) -> tuple[int, ...]:
    """Rotate a cycle so its least value is first."""

    least = min(cycle)
    index = cycle.index(least)
    return tuple(cycle[index:] + cycle[:index])


def cycle_census(bound: int, sign: int) -> tuple[set[tuple[int, ...]], int, int]:
    """Exhaust all odd candidate minima below ``bound`` by exact descent.

    For a starting value ``s``, iterate until the orbit either falls below
    ``s`` (so ``s`` cannot be a cycle minimum) or repeats.  Thus every cycle
    whose least odd value is below ``bound`` is found when ``s`` equals that
    least value.  The 10,000-step assertion is only a termination guard; the
    returned maximum shows how far the completed exhaustive run actually went.
    """

    cycles: set[tuple[int, ...]] = set()
    maximum_steps = 0
    maximum_value = 0
    for start in range(1, bound, 2):
        x = start
        positions: dict[int, int] = {}
        path: list[int] = []
        while x >= start and x not in positions:
            positions[x] = len(path)
            path.append(x)
            maximum_value = max(maximum_value, x)
            x, _ = odd_step(x, sign)
            if len(path) > 10_000:  # termination guard, not a counted check
                raise AssertionError(('descent guard exceeded', start, sign, x))
        maximum_steps = max(maximum_steps, len(path))
        if x in positions:
            cycles.add(canonical_cycle(path[positions[x] :]))
    return cycles, maximum_steps, maximum_value


def cycle_word(cycle: Sequence[int], sign: int) -> Word:
    """Return the exact exponent word around a displayed cycle."""

    exponents = []
    for index, x in enumerate(cycle):
        y, exponent = odd_step(x, sign)
        CHECKS.require(y == cycle[(index + 1) % len(cycle)])
        exponents.append(exponent)
    return tuple(exponents)


def check_cycle_census(quick: bool) -> str:
    """Run the bounded both-sign census and wording regression witnesses."""

    bound = 50_000 if quick else 2_000_000
    plus, plus_steps, plus_peak = cycle_census(bound, 1)
    minus, minus_steps, minus_peak = cycle_census(bound, -1)
    expected_plus = {(1,)}
    expected_minus = {
        (1,),
        (5, 7),
        (17, 25, 37, 55, 41, 61, 91),
    }
    CHECKS.require(plus == expected_plus, plus)
    CHECKS.require(minus == expected_minus, minus)

    plus_small_alphabet = {
        value
        for cycle in plus
        if set(cycle_word(cycle, 1)) <= {1, 2}
        for value in cycle
    }
    minus_small_alphabet = {
        value
        for cycle in minus
        if set(cycle_word(cycle, -1)) <= {1, 2}
        for value in cycle
    }
    CHECKS.require(plus_small_alphabet == {1})
    CHECKS.require(minus_small_alphabet == {1, 5, 7})

    cycle17 = (17, 25, 37, 55, 41, 61, 91)
    CHECKS.require(cycle_word(cycle17, -1) == (1, 1, 1, 2, 1, 1, 4))
    for repetitions in range(1, 8):
        CHECKS.require(follow(17, cycle_word(cycle17, -1) * repetitions, -1) == 17)

    # The second wording regression: (2)^m is contracting, and y=1 is the
    # realized NPT exception at every depth.  K-TAIL must not quantify over it.
    for repetitions in range(1, 15):
        period = (2,)
        CHECKS.require(follow(1, period * repetitions, 1) == 1)
        CHECKS.require(fixed_point(period, 1) == 1)
        budget, _ = fold(period)
        CHECKS.require(3 ** len(period) - (1 << budget) < 0)

    return (
        f'candidate minima < {bound}: plus {sorted(plus)}, minus {sorted(minus)}; '
        f'max steps {plus_steps}/{minus_steps}, peaks {plus_peak}/{minus_peak}'
    )


def concatenate_runs(periods: Sequence[Word], multiplicities: Sequence[int]) -> Word:
    """Concatenate ``P_i^m_i`` in time order."""

    result: Word = ()
    for period, multiplicity in zip(periods, multiplicities, strict=True):
        result += period * multiplicity
    return result


def btf_pivot(
    word: Word,
    prefix_length: int,
    periods: Sequence[Word],
    multiplicities: Sequence[int],
    pivot: int,
    sign: int,
    y: int,
) -> tuple[bool, int, int, int]:
    """Check one BTF pivot; return equality and its integer data."""

    period = periods[pivot]
    multiplicity = multiplicities[pivot]
    p_budget, p_carry = fold(period, sign)
    denominator = (1 << p_budget) - 3 ** len(period)

    outer = concatenate_runs(periods[pivot + 1 :], multiplicities[pivot + 1 :])
    outer_budget, outer_carry = fold(outer, sign)
    outer_length = len(outer)
    witness = (3**outer_length * Fraction(p_carry, denominator) + outer_carry) / (
        1 << outer_budget
    )
    scale = abs(denominator) * (1 << outer_budget)
    scaled_witness = scale * witness
    CHECKS.require(scaled_witness.denominator == 1)
    U = scaled_witness.numerator
    depth = len(period) * multiplicity + outer_length
    modulus = 3**depth
    CHECKS.require((scale * y - U) % modulus == 0)
    equality = scale * y == U
    if not equality:
        CHECKS.require(scale * y >= modulus - abs(U))

    # If y is the end of the supplied actual follower, equality is exactly
    # entry into the pivot run at its fixed point.
    start = minimal_follower(word, sign)
    values = orbit_values(start, word, sign)
    before_pivot = prefix_length + sum(
        len(periods[i]) * multiplicities[i] for i in range(pivot)
    )
    actual_end = values[-1]
    if y == actual_end:
        x_star = Fraction(p_carry, denominator)
        actual_exception = Fraction(values[before_pivot]) == x_star
        CHECKS.require(equality == actual_exception)
    return equality, scale, U, modulus


def check_btf(quick: bool) -> str:
    """Exercise signed BTF integrality, congruences, floors, and exceptions."""

    rng = random.Random(0x403C)
    trials = 350 if quick else 1800
    pivots = 0
    equality_cases = 0
    for _ in range(trials):
        sign = rng.choice((-1, 1))
        run_count = rng.randint(2, 4)
        periods = [
            tuple(rng.randint(1, 5) for _ in range(rng.randint(1, 3)))
            for _ in range(run_count)
        ]
        multiplicities = [rng.randint(1, 5) for _ in range(run_count)]
        prefix = tuple(rng.randint(1, 5) for _ in range(rng.randint(0, 3)))
        tail = concatenate_runs(periods, multiplicities)
        word = prefix + tail
        start = minimal_follower(word, sign)
        actual_end = follow(start, word, sign)
        if actual_end is None:
            raise AssertionError(
                ('minimal follower failed to realize word', word, sign)
            )

        for pivot in range(run_count):
            depth = sum(
                len(periods[i]) * multiplicities[i] for i in range(pivot, run_count)
            )
            residue = representative(word, sign, depth)
            candidates = {residue, residue + 3**depth, actual_end}

            period = periods[pivot]
            x_star = fixed_point(period, sign)
            outer = concatenate_runs(periods[pivot + 1 :], multiplicities[pivot + 1 :])
            if x_star.denominator == 1 and x_star > 0:
                abstract_exception = affine_value(outer, x_star, sign)
                if abstract_exception.denominator == 1 and abstract_exception > 0:
                    candidates.add(abstract_exception.numerator)

            for y in candidates:
                equality, _, _, _ = btf_pivot(
                    word,
                    len(prefix),
                    periods,
                    multiplicities,
                    pivot,
                    sign,
                    y,
                )
                equality_cases += int(equality)
                pivots += 1
    return f'{pivots} signed (configuration,pivot,y) cases; {equality_cases} equalities'


def expanding_periods() -> list[Word]:
    """A deterministic pool of small expanding periods."""

    result = []
    for length in range(1, 5):
        for period in itertools.product(range(1, 5), repeat=length):
            budget, _ = fold(period)
            if 3**length > (1 << budget):
                result.append(period)
    return result


def log2_decimal(value: Decimal) -> Decimal:
    """High-precision base-2 logarithm in the caller's decimal context."""

    return value.ln() / Decimal(2).ln()


def is_subcritical(word: Sequence[int], c0: int) -> bool:
    """Check ``A_i <= i*log2(3)+c0`` without floating-point arithmetic."""

    budget = 0
    for index, exponent in enumerate(word, start=1):
        budget += exponent
        if (1 << budget) > 3**index * (1 << c0):
            return False
    return True


def check_si_windows(quick: bool) -> str:
    """Check both explicit subcritical epsilon bounds by exact products."""

    tested_general = 0
    tested_small_alphabet = 0
    general_length = 4 if quick else 6
    small_length = 11 if quick else 15

    for length in range(1, general_length + 1):
        for word in itertools.product(range(1, 6), repeat=length):
            for c0 in (2, 4):
                if not is_subcritical(word, c0):
                    continue
                start = minimal_follower(word)
                budget, carry = fold(word)
                Q = carry + (1 << budget) - 3**length
                epsilon_factor = Fraction(
                    3**length * (start + 1) + Q,
                    3**length * (start + 1),
                ) * Fraction(start + 1, start)
                general_cap = 2 * (1 + length * (1 << (c0 - 1)))
                CHECKS.require(epsilon_factor <= general_cap)
                tested_general += 1

    for length in range(1, small_length + 1):
        for word in itertools.product((1, 2), repeat=length):
            for c0 in (2, 4):
                if not is_subcritical(word, c0):
                    continue
                start = minimal_follower(word)
                budget, carry = fold(word)
                Q = carry + (1 << budget) - 3**length
                epsilon_factor = Fraction(
                    3**length * (start + 1) + Q,
                    3**length * (start + 1),
                ) * Fraction(start + 1, start)
                sharper_cap = 2 * (1 + length * (1 << (c0 - 2)))
                CHECKS.require(epsilon_factor <= sharper_cap)
                tested_small_alphabet += 1

    return (
        f'{tested_general} general-alphabet and '
        f'{tested_small_alphabet} {{1,2}} subcritical words'
    )


def check_ktail_and_div(quick: bool) -> str:
    """Check K-TAIL transport and the exact DIV inequality on actual followers."""

    rng = random.Random(0x403D)
    periods = expanding_periods()
    trials = 500 if quick else 2500
    tested = 0
    tightest_margin: Decimal | None = None
    for _ in range(trials):
        period = rng.choice(periods)
        repetitions = rng.randint(1, 8)
        prefix = tuple(rng.randint(1, 6) for _ in range(rng.randint(0, 4)))
        tail = tuple(rng.randint(1, 6) for _ in range(rng.randint(0, 4)))
        word = prefix + period * repetitions + tail
        start = minimal_follower(word, 1)
        values = orbit_values(start, word, 1)
        x_mid = values[len(prefix) + len(period) * repetitions]
        x_end = values[-1]

        alpha, c_period = fold(period)
        tail_budget, c_tail = fold(tail)
        ell = len(period)
        tail_length = len(tail)
        v = 3**ell - (1 << alpha)
        CHECKS.require(v > 0 and c_period > 0)
        run_depth = ell * repetitions
        total_depth = run_depth + tail_length
        run_pin = v * x_mid + c_period
        CHECKS.require(run_pin > 0 and run_pin % (3**run_depth) == 0)

        W = v * (1 << tail_budget) * x_end + 3**tail_length * c_period - v * c_tail
        CHECKS.require(3**tail_length * run_pin == W)
        CHECKS.require(W > 0 and W % (3**total_depth) == 0)
        CHECKS.require(
            v * (1 << tail_budget) * x_end
            >= 3**total_depth - 3**tail_length * c_period + v * c_tail
        )

        # Exact shifted SI identity and the high-precision logarithmic DIV
        # consequence.  The latter is checked only where r_k is defined.
        budget, carry = fold(word)
        shifted_carry = carry + (1 << budget) - 3 ** len(word)
        CHECKS.require(shifted_carry >= 0)
        CHECKS.require(
            (1 << budget) * (x_end + 1) == 3 ** len(word) * (start + 1) + shifted_carry
        )
        if 3**run_depth > c_period:
            prefix_budget, _ = fold(prefix)
            # Exact exponentiated DIV inequality:
            # 2^(prefix_budget + alpha * repetitions)
            #   <= start * 3^len(prefix) * v * 2^eps * 2^remainder.
            eps_factor = Fraction(
                3 ** len(word) * (start + 1) + shifted_carry,
                3 ** len(word) * (start + 1),
            ) * Fraction(start + 1, start)
            remainder_factor = Fraction(3**run_depth, 3**run_depth - c_period)
            rhs_pow2 = (
                Fraction(start * 3 ** len(prefix) * v) * eps_factor * remainder_factor
            )
            lhs_pow2 = Fraction(1 << (prefix_budget + alpha * repetitions))
            CHECKS.require(rhs_pow2 >= lhs_pow2, (rhs_pow2, lhs_pow2))
            # Display-only log2 margin computed from the exact certified ratio.
            ratio = rhs_pow2 / lhs_pow2
            with localcontext() as context:
                context.prec = 80
                margin = log2_decimal(Decimal(ratio.numerator)) - log2_decimal(
                    Decimal(ratio.denominator)
                )
                if tightest_margin is None or margin < tightest_margin:
                    tightest_margin = margin
        tested += 1

    if tightest_margin is None:
        raise AssertionError('no DIV trial satisfied 3**run_depth > c_period')
    return (
        f'{tested} expanding-tail followers; minimum DIV log margin '
        f'{tightest_margin:.8E}'
    )


def check_f1(quick: bool) -> str:
    """Check F1 and its exact finite-segment coset-minimum dictionary."""

    limit = 18 if quick else 55
    points = 0
    for k1 in range(1, limit + 1):
        conductor = 3 ** (2 * k1)
        order8 = 2 * 3 ** (2 * k1 - 2)
        normalized: list[int] = []
        reconstructed: list[int] = []
        for k2 in range(0, limit + 1):
            word = (1, 2) * k1 + (2,) + (1, 2) * k2
            g = k1 + k2
            tau = 2 * g + 1
            exponent = 2 * k2 + 1
            dual_depth = 3 * k2 + 1
            modulus = 3**tau
            gamma_value = representative(word)
            unit = pow(2, -dual_depth, conductor)
            CHECKS.require((gamma_value + 5 - 3**exponent * unit) % modulus == 0)
            CHECKS.require(gamma_value + 5 == 3**exponent * unit)
            CHECKS.require(unit >= 2)
            # Exact exponentiated form of the logarithmic deficiency identity:
            # tau * log2(3) - log2(gamma + 5) == 2*k1 * log2(3) - log2(unit).
            CHECKS.require(3**tau * unit == (gamma_value + 5) * 3 ** (2 * k1))

            coset_exponent = (-1 - k2) % order8
            CHECKS.require(unit == 4 * pow(8, coset_exponent, conductor) % conductor)
            normalized.append((gamma_value + 5) // (3**exponent))
            reconstructed.append(unit)
            points += 1
        CHECKS.require(normalized == reconstructed)
        CHECKS.require(min(normalized) == min(reconstructed))
    return f'{points} exact f=1 points at conductors through 3^{2 * limit}'


def record(checker: Checker, name: str, function: Callable[[], str]) -> None:
    """Run one assertion-based check group and report it through the harness."""

    try:
        detail = function()
    except AssertionError as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)
        print(f'    {detail}')


def main() -> None:
    """Run the complete fresh finite-check suite."""

    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    started = time.monotonic()
    record(checker, 'signed affine fold and suffix pin', check_fold_and_suffix)
    record(checker, 'NPT congruence and pointwise floor', lambda: check_npt(args.quick))
    record(
        checker,
        'fixed-point exception classification in range',
        lambda: check_fixed_point_classification(args.quick),
    )
    record(
        checker,
        'bounded cycle census and repaired-wording witnesses',
        lambda: check_cycle_census(args.quick),
    )
    record(checker, 'BTF pivot package', lambda: check_btf(args.quick))
    record(
        checker,
        'K-TAIL transport and Corollary DIV',
        lambda: check_ktail_and_div(args.quick),
    )
    record(
        checker, 'subcritical SI-window bounds', lambda: check_si_windows(args.quick)
    )
    record(checker, 'F1 coset-segment identity', lambda: check_f1(args.quick))
    elapsed = time.monotonic() - started
    print(
        f'L548 finite checks completed in {elapsed:.3f}s; '
        f'{CHECKS.assertions} substantive assertions, '
        f'mode={"quick" if args.quick else "full"}'
    )
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
