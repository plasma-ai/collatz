"""Exact finite checks for the integer-flux research argument.

Run from the repository root:
    uv run --no-sync python wiki/research/spine_potential/integer_flux/evidence/main.py

The default runs every declared finite domain; there is no reduced mode.
Arithmetic is integer/Fraction throughout. Required numerical inputs are
embedded below; no generated output or external file is read. See _index.md
beside this file for domains, resource bounds, and limitations. The checks do
not establish an infinite potential bound or the Collatz conjecture.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache

from tools import Checker, evidence_parser

A, B, C = Q(9, 25), Q(63, 100), Q(59, 20)
Q_TOTAL = A + B
D = B * C
PAIR_SOURCE = C + 64 * (A + D)


class CheckFailure(RuntimeError):
    """An obligation or bounded-search guard failed."""


def require(checker: Checker, name: str, ok: bool) -> None:
    """Record an obligation and stop on failure, including under python -O."""
    if not checker.check(name, ok):
        raise CheckFailure(name)


def valuation(checker: Checker, value: int, prime: int = 3) -> int:
    """Return the valuation of a nonzero integer at the supplied prime."""
    require(checker, 'valuation has nonzero input', value != 0)
    require(checker, 'valuation divisor is at least two', prime >= 2)
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def rational_v3(checker: Checker, value: Q | int) -> int:
    """Evaluate v3 exactly on a nonzero rational."""
    value = Q(value)
    return valuation(checker, value.numerator) - valuation(checker, value.denominator)


def depth(checker: Checker, value: int) -> int:
    """Evaluate v3(value + 1) on positive integer targets."""
    require(checker, 'depth target is positive', value > 0)
    return valuation(checker, value + 1)


def step(value: int) -> int:
    """Apply the shortcut Collatz map."""
    return value // 2 if value % 2 == 0 else (3 * value + 1) // 2


def prefix_affine(checker: Checker, path: list[int]) -> tuple[int, int]:
    """Return p, intercept with T_word(x) = (p*x + intercept)/2**length."""
    slope_numerator, intercept = 1, 0
    for time, bit in enumerate(path):
        require(checker, 'affine path bit belongs to {0, 1}', bit in (0, 1))
        if bit:
            slope_numerator *= 3
            intercept = 3 * intercept + 2**time
    return slope_numerator, intercept


def rational_entrance(
    checker: Checker, exponent: int, *, max_steps: int = 100000
) -> tuple[int, list[int]]:
    """Follow 3**(-exponent)-1 until its ternary denominator disappears.

    The accepted path length is strictly less than max_steps, as in the
    finite calculation being checked. Exhaustion fails instead of returning
    a partial path.
    """
    require(checker, 'rational entrance exponent is positive', exponent > 0)
    require(checker, 'rational entrance cap is positive', max_steps > 0)
    numerator = 1 - 3**exponent
    denominator = 3**exponent
    remaining = exponent
    path: list[int] = []
    while remaining:
        if numerator % 2 == 0:
            path.append(0)
            numerator //= 2
        else:
            path.append(1)
            numerator = (numerator + denominator // 3) // 2
            denominator //= 3
            remaining -= 1
        require(checker, 'rational entrance denominator', denominator == 3**remaining)
        require(
            checker,
            'rational entrance remains reduced',
            remaining == 0 or numerator % 3 != 0,
        )
        require(checker, 'rational entrance step cap', len(path) < max_steps)
    return numerator, path


def check_candidate_and_entrances(checker: Checker) -> dict:
    """Check four one-pole failures and 200 rational entrance identities."""
    pole_base = Q(8, 3)

    def candidate(value: int) -> Q:
        return pole_base ** depth(checker, value) / value**2

    witnesses = []
    for exponent in (3, 5, 7, 9):
        predecessor = (3**exponent - 1) // 2
        target = (3 * predecessor + 1) // 2
        ratio = candidate(2 * predecessor) / candidate(target)
        require(checker, 'one-pole failure at an odd inverse gate', target % 3 == 2)
        require(checker, 'one-pole flux ratio exceeds one', ratio > 1)
        require(checker, 'one-pole target depth is one', depth(checker, target) == 1)
        require(
            checker,
            'one-pole numerator has the prescribed depth',
            valuation(checker, 2 * predecessor + 1) == exponent,
        )
        witnesses.append({'exponent': exponent, 'target': target, 'ratio': str(ratio)})

    counts: Counter[str] = Counter()
    longest = 0
    for exponent in range(1, 201):
        integer, path = rational_entrance(checker, exponent)
        slope_numerator, intercept = prefix_affine(checker, path)
        require(checker, 'rational entrance odd count', slope_numerator == 3**exponent)
        require(
            checker,
            'rational entrance affine identity',
            2 ** len(path) * integer + slope_numerator - intercept == 1,
        )
        counts[str(integer)] += 1
        longest = max(longest, len(path))
    require(
        checker,
        'all 200 rational entrance exponents checked',
        sum(counts.values()) == 200,
    )
    return {
        'candidate_witnesses': witnesses,
        'entrances': 200,
        'entrance_counts': dict(counts),
        'maximum_entrance_steps': longest,
    }


def check_pole_identities(checker: Checker) -> dict:
    """Compare disjoint enumeration with inverse gates and one-zero sums."""

    def total(length: int) -> Q:
        return (1 - Q_TOTAL ** (length + 1)) / (1 - Q_TOTAL)

    @lru_cache(None)
    def reverse(target: int, length: int) -> Q:
        value = C ** depth(checker, target)
        if length == 0:
            return value
        value += A * reverse(2 * target, length - 1)
        if target % 3 == 2:
            value += D * reverse((2 * target - 1) // 3, length - 1)
        else:
            value += B * total(length - 1)
        return value

    max_length = 8
    generation = [(Q(-1), Q(1))]
    poles = list(generation)
    for _ in range(max_length):
        next_generation = []
        for pole, weight in generation:
            next_generation.extend(
                ((pole / 2, weight * A), ((3 * pole + 1) / 2, weight * B))
            )
        generation = next_generation
        poles.extend(generation)
    require(checker, 'all 511 words through length eight enumerated', len(poles) == 511)
    require(
        checker,
        'enumerated pole mass',
        sum(weight for _, weight in poles) == total(max_length),
    )
    for target in range(1, 65):
        direct = sum(
            weight * C ** rational_v3(checker, target - pole) for pole, weight in poles
        )
        require(
            checker,
            'direct pole sum equals inverse-gate sum',
            direct == reverse(target, max_length),
        )
        if target % 3 == 0:
            require(
                checker,
                'multiple-of-three pole sum is constant',
                direct == total(max_length),
            )

    for target in range(1, 129):
        outer = depth(checker, target)
        unit = (target + 1) // 3**outer
        inner = valuation(checker, 2 ** (outer + 1) * unit - 1)
        partial = Q(0)
        for index in range(21):
            pole = -1 + Q(3**index, 2 ** (index + 1))
            actual = rational_v3(checker, target - pole)
            expected = (
                index if index < outer else (outer + inner if index == outer else outer)
            )
            require(checker, 'one-zero exact valuation split', actual == expected)
            partial += A * B**index * C**actual
        require(checker, 'one-zero tail starts beyond resonance', outer < 21)
        tail = A * C**outer * B**21 / (1 - B)
        closed = (
            A
            * C**outer
            * (
                (B**outer - C ** (-outer)) / (D - 1)
                + B**outer * C**inner
                + B ** (outer + 1) / (1 - B)
            )
        )
        require(
            checker, 'one-zero finite sum plus exact tail', partial + tail == closed
        )

    require(checker, '3x-1 control cycle product exceeds one', A * D**2 > 1)
    require(checker, 'actual 1,2 cycle product is below one', A * D < 1)
    require(
        checker, 'one-zero constant K', Q(182171, 63529) == 1 / (D - 1) + B / (1 - B)
    )
    return {
        'pole_words': 511,
        'positive_targets': 64,
        'one_zero_targets': 128,
        'one_zero_indices_per_target': 21,
    }


def check_strict_surplus(checker: Checker) -> dict:
    """Check exact surplus constants and every shortcut orbit below 100."""
    surplus = Q(201, 200)
    require(checker, 'actual cycle product exact value', A * D == Q(33453, 50000) < 1)
    require(checker, 'even surplus above 201/200', surplus**2 < 8 * A**2)
    require(
        checker,
        'odd surplus above 201/200 for x >= 100',
        surplus**2 * Q(301, 200) ** 3 < D**2,
    )
    maximum = (0, 0)
    for start in range(1, 100):
        value, count = start, 0
        while value != 1:
            value = step(value)
            count += 1
            require(checker, 'finite basin orbit step cap', count <= 10000)
        maximum = max(maximum, (count, start))
    require(checker, 'maximum below 100 is 75 steps at 97', maximum == (75, 97))
    return {'starts': 99, 'maximum_steps': maximum[0], 'maximizing_start': maximum[1]}


def resonance(checker: Checker, value: int) -> int:
    """Compute R and check its complete stated forward inverse branch."""
    outer = depth(checker, value)
    result = 2 ** (outer + 1) * ((value + 1) // 3**outer) - 2
    forward = result // 2
    for _ in range(outer):
        require(checker, 'resonance inverse branch has odd input', forward % 2 == 1)
        forward = (3 * forward + 1) // 2
    require(checker, 'resonance inverse branch returns to target', forward == value)
    return result


def check_resonance(checker: Checker) -> dict:
    """Run the declared finite R census and two-zero valuation tests."""
    outcomes = {'multiple_of_three': 0, 'cycle_two': 0}
    maximum = {'steps': 0}
    for start in range(1, 10001):
        value = start
        seen = set()
        path = []
        for _index in range(500):
            if value % 3 == 0:
                outcome = 'multiple_of_three'
                break
            if value == 2:
                outcome = 'cycle_two'
                break
            require(
                checker, 'no other R cycle in declared finite range', value not in seen
            )
            seen.add(value)
            path.append(value)
            value = resonance(checker, value)
            require(checker, 'R has positive even value', value > 0 and value % 2 == 0)
        else:
            require(checker, 'R census 500-step cap', False)
            raise CheckFailure('unreachable after failed R cap')
        outcomes[outcome] += 1
        if _index > maximum['steps']:
            maximum = {'start': start, 'steps': _index, 'terminal': value, 'path': path}
    require(
        checker,
        'finite R census outcomes',
        outcomes == {'multiple_of_three': 9998, 'cycle_two': 2},
    )
    require(
        checker,
        'finite R census maximum',
        (maximum.get('start'), maximum['steps'], maximum.get('terminal'))
        == (6922, 14, 51138),
    )

    checked = 0
    for target in range(1, 101):
        outer = depth(checker, target)
        unit = (target + 1) // 3**outer
        intermediate = 2 ** (outer + 1) * unit - 1
        inner = valuation(checker, intermediate)
        reduced = intermediate // 3**inner
        next_depth = valuation(checker, 2 ** (inner + 1) * reduced - 1)
        for index in range(outer):
            child = 2 ** (index + 1) * ((target + 1) // 3**index) - 2
            require(
                checker, 'nonexceptional last-zero target is 1 mod 3', child % 3 == 1
            )
            if index <= outer - 2:
                require(
                    checker,
                    'suppressed last-zero target has depth one',
                    valuation(checker, 2 * child + 1) == 1,
                )
            else:
                require(
                    checker,
                    'exceptional pair arguments agree',
                    2 * child == 3 * resonance(checker, target) + 2,
                )
                require(
                    checker,
                    'exceptional pair depths agree',
                    valuation(checker, 2 * child + 1) == inner + 1,
                )
        for index in range(1, 12):
            numerator = 2 ** (index + outer + 2) * unit - 2 ** (index + 1) - 3**index
            actual = valuation(checker, abs(numerator))
            expected = min(index, inner) if index != inner else inner + next_depth
            require(checker, 'two-zero nested valuation identity', actual == expected)
            checked += 1
    require(checker, 'all 1100 two-zero checks completed', checked == 1100)
    return {
        'starts': 10000,
        'step_cap': 500,
        'outcomes': outcomes,
        'maximum': maximum,
        'two_zero_checks': checked,
    }


def check_pair_and_affine(checker: Checker) -> dict:
    """Check pair reduction, counterfamilies, and affine-denominator identities."""

    def source(target: int) -> Q:
        return C ** depth(checker, target) + (63 if target % 3 != 2 else 0)

    @lru_cache(None)
    def green(target: int, length: int) -> Q:
        if length < 0:
            return Q(0)
        result = source(target)
        if length:
            result += A * green(2 * target, length - 1)
            if target % 3 == 2:
                result += D * green((2 * target - 1) // 3, length - 1)
        return result

    pair_checks = reduction_checks = 0
    for target in range(1, 201):
        outer = depth(checker, target)
        if outer == 1:
            child = (4 * target - 2) // 3
            for length in range(2, 8):
                expected = (
                    PAIR_SOURCE
                    + A * D * green(child, length - 2)
                    + A**2 * green(4 * target, length - 2)
                )
                require(
                    checker, 'finite pair identity', green(target, length) == expected
                )
                pair_checks += 1
        if outer:
            unit = (target + 1) // 3**outer
            terminal = 3 * 2 ** (outer - 1) * unit - 1
            require(
                checker, 'depth-one reduction terminal', depth(checker, terminal) == 1
            )
            for length in (outer + 1, outer + 2):
                value = D ** (outer - 1) * green(terminal, length - outer + 1)
                for index in range(outer - 1):
                    child = 2 ** (index + 2) * (target + 1) // 3**index - 4
                    require(
                        checker, 'depth-one reduction child', depth(checker, child) == 1
                    )
                    value += D**index * (
                        C ** (outer - index)
                        + 64 * A
                        + A**2 * green(child, length - index - 2)
                    )
                require(
                    checker,
                    'finite complete depth-one reduction',
                    value == green(target, length),
                )
                reduction_checks += 1
    require(checker, 'pair identity coverage is 270', pair_checks == 270)
    require(checker, 'depth-one reduction coverage is 134', reduction_checks == 134)

    for index in range(1, 41):
        target = (3 ** (2 * index) - 1) // 4
        require(
            checker, 'source counterfamily has depth one', depth(checker, target) == 1
        )
        child = (4 * target - 2) // 3
        require(
            checker,
            'source counterfamily exceptional child',
            child == 3 ** (2 * index - 1) - 1,
        )
        pair = A * D * source(child) + A**2 * source(4 * target)
        require(
            checker,
            'source counterfamily pair weight',
            pair == A * Q_TOTAL * C ** (2 * index),
        )
        require(
            checker,
            'source counterfamily two-step Green value',
            green(target, 2) == PAIR_SOURCE + pair,
        )

    long_checks = 0
    for length in range(1, 65):
        target = 2 + 4 * 3**length
        for index in range(length):
            require(
                checker,
                'long depth-one family value',
                target == 2 + 4 ** (index + 1) * 3 ** (length - index),
            )
            require(
                checker, 'long family stays at depth one', depth(checker, target) == 1
            )
            target = 4 * (target + 1) // 3 - 2
            long_checks += 1
        require(
            checker, 'long depth-one family endpoint', target == 2 + 4 ** (length + 1)
        )
        require(checker, 'long family endpoint is divisible by three', target % 3 == 0)
    factor_squared = (A * D) ** 2 * Q(64, 27)
    require(checker, 'strict normalized R factor exceeds one', factor_squared > 1)
    require(checker, 'long family edge coverage is 2080', long_checks == 2080)

    affine_checks = 0
    for start in range(1, 65):
        target = start
        path: list[int] = []
        for length in range(13):
            numerator, intercept = prefix_affine(checker, path)
            pole = Q(intercept - numerator, 2**length)
            slope = Q(numerator, 2**length)
            distance = Q(target) - pole
            odd_count = sum(path)
            val = rational_v3(checker, distance)
            weight_squared = slope**3 * C ** (-2 * odd_count)
            term_squared = weight_squared * C ** (2 * val) / distance**3
            expected_squared = C ** (2 * depth(checker, start)) / (start + 1) ** 3
            require(
                checker,
                'affine-kernel exact real distance',
                distance == slope * (start + 1),
            )
            require(
                checker,
                'affine-kernel squared identity',
                term_squared == expected_squared,
            )
            affine_checks += 1
            path.append(target % 2)
            target = step(target)
    require(checker, 'affine-kernel coverage is 832', affine_checks == 832)

    rational_checks = 0
    for exponent in range(2, 65):
        target, path = rational_entrance(checker, exponent)
        require(checker, 'affine entrance is positive', target > 0)
        length = len(path)
        numerator, intercept = prefix_affine(checker, path)
        pole = Q(intercept - numerator, 2**length)
        require(
            checker,
            'rational entrance exact pole distance',
            Q(target) - pole == Q(1, 2**length),
        )
        require(checker, 'rational entrance has nonempty path', bool(path))
        require(
            checker,
            'rational entrance last gate is invalid',
            path[-1] == 1 and target % 3 != 2,
        )
        term_squared = Q(3 ** (3 * exponent)) / C ** (2 * exponent)
        slope = Q(numerator, 2**length)
        direct_squared = slope**3 * C ** (-2 * exponent) * 2 ** (3 * length)
        require(
            checker,
            'rational entrance kernel squared identity',
            term_squared == direct_squared,
        )
        if exponent == 42:
            require(checker, 'exponent-42 first integer is 412', target == 412)
            require(
                checker,
                'exponent-42 term exceeds failed-gate constant',
                term_squared > 63**2,
            )
        rational_checks += 1
    require(checker, 'affine entrance coverage is 63', rational_checks == 63)
    return {
        'pair_identities': pair_checks,
        'depth_one_reductions': reduction_checks,
        'source_counterfamily': 40,
        'long_depth_one_edges': long_checks,
        'strict_factor_squared': str(factor_squared),
        'affine_kernel': affine_checks,
        'affine_entrances': rational_checks,
        'entrance_witness': {'exponent': 42, 'target': 412},
    }


def main() -> int:
    """Run the full finite evidence battery and propagate every failure."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    checks = (
        ('candidate_and_entrances', check_candidate_and_entrances),
        ('pole_identities', check_pole_identities),
        ('strict_surplus', check_strict_surplus),
        ('resonance', check_resonance),
        ('pair_and_affine', check_pair_and_affine),
    )
    results = {}
    try:
        for name, check in checks:
            results[name] = check(checker)
            print(f'Completed {name}.', flush=True)
    except CheckFailure as error:
        print(f'FAILED: {error}', file=sys.stderr)
        return checker.finish()
    print(
        json.dumps(
            {'scope': 'exact finite checks; no infinite supplier', **results}, indent=2
        )
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
