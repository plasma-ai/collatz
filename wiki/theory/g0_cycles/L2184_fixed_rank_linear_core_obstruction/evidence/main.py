"""Exact finite evidence for L2184.

Run from the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/evidence/main.py

Reconstructs three six-run words, checks every shared row and actual rank,
all indicated linear forms, the outside-prefix pair repair, exact zero
and constant forms, and six literal integer controls. All inputs are
the literal parameters below. Runtime is a few seconds; memory <256 MiB.
The uniform theorem is noncomputational and is not inferred from these cases.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations_with_replacement, product
from pathlib import Path

from tools import Checker, evidence_parser


def valuation(value: int, prime: int) -> int:
    """Return the prime valuation of a nonzero integer."""
    if not value:
        raise ValueError('zero has no valuation')
    value = abs(value)
    if prime == 2:
        return (value & -value).bit_length() - 1
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def core(value: int) -> int:
    """Remove all factors two and three from a nonzero integer."""
    value = abs(value)
    value >>= valuation(value, 2)
    while value % 3 == 0:
        value //= 3
    return value


def cycle(F: int, H: int, K: int, E: int) -> tuple[list[int], int, int]:
    """Construct and check the literal six-run center."""
    n, m = 2 * K - E - F - 1, E - K - H - 1
    if min(F, H) < 2 or n <= F or m < 1:
        raise ValueError('invalid six-run parameters')
    word = [1] * F + [2] + [1] * n + [2] * m + [1] + [2] * H
    if len(word) != K or sum(word) != E:
        raise ValueError('length or total mismatch')
    values, denominator = word_cycle(word)
    return values, denominator, n


def word_cycle(word: list[int]) -> tuple[list[int], int]:
    """Check every cyclic row, valuation, distinct state and minimum."""
    K, E = len(word), sum(word)
    if not word or any(type(e) is not int or e not in (1, 2) for e in word):
        raise ValueError('word is not over exponents one and two')
    first, total = 0, 0
    for exponent in word:
        first = 3 * first + (1 << total)
        total += exponent
    denominator = (1 << E) - 3**K
    values, value = [], first
    for exponent in word:
        values.append(value)
        value, remainder = divmod(3 * value + denominator, 1 << exponent)
        if remainder:
            raise ValueError('row division failed')
    if value != first or denominator <= 0 or denominator % 2 == 0:
        raise ValueError('closure or denominator failed')
    if denominator % 3 == 0 or min(values) != first or first <= denominator:
        raise ValueError('minimum or denominator failed')
    if any(v % 2 == 0 for v in values) or len(set(values)) != K:
        raise ValueError('oddness or distinctness failed')
    if any(valuation(3 * y + denominator, 2) != e for y, e in zip(values, word)):
        raise ValueError('assigned exponent not exact')
    return values, denominator


def prefix_minimum(values: list[int]) -> tuple[int | None, int, int]:
    """Exhaust all pair-sum comparisons, retaining the exact zero count."""
    sums = [
        values[i] + values[j]
        for i, j in combinations_with_replacement(range(len(values)), 2)
    ]
    result, zeros, comparisons = None, 0, 0
    for i, first in enumerate(sums):
        for second in sums[i + 1 :]:
            comparisons += 1
            if first == second:
                zeros += 1
            else:
                current = core(first - second)
                result = current if result is None else min(result, current)
    return result, comparisons, zeros


def check_family(
    check: Checker, R: int, F: int, H: int, K: int, E: int, phases: list[int]
) -> tuple[list[int], int]:
    """Verify the prescribed ranks, boundary valuations and pair repair."""
    values, denominator, n = cycle(F, H, K, E)
    ranks = sorted(range(K), key=values.__getitem__)[:R]
    check.check(f'actual {R}-rank prefix, K={K}', ranks == [i % K for i in phases])
    check.check(
        f'independent endpoint valuations, K={K}, F={F}',
        valuation(values[0] + denominator, 2) == F + 1
        and valuation(values[0] - denominator, 3) == H,
    )
    p = F + 1
    difference = values[p + 1] - values[p]
    check.check(
        f'outside-prefix pair repair, K={K}, F={F}',
        p not in ranks
        and p + 1 not in ranks
        and difference > 0
        and valuation(difference, 2) == n
        and core(difference) < denominator,
    )
    return [values[i] for i in ranks], denominator


def verify(check: Checker) -> None:
    """Discharge all finite comparison and control obligations."""
    for R, F, H, K, E, phases, lower, upper, count in [
        (6, 7, 5, 306, 485, [0, -1, 1, -2, 2, -3], 3, 4, 210),
        (8, 10, 7, 15601, 24727, [0, -1, 1, -2, 2, -3, -4, 3], 12, 13, 630),
    ]:
        values, denominator = check_family(check, R, F, H, K, E, phases)
        minimum, comparisons, zeros = prefix_minimum(values)
        check.check(
            f'all four-value forms on {R} ranks',
            minimum is not None
            and lower * denominator < minimum < upper * denominator
            and comparisons == count
            and zeros == 0,
        )

    values, denominator = check_family(check, 3, 6, 4, 306, 485, [0, -1, 1])
    count, zeros, constants, nonconstant = 0, [], [], []
    slopes = [Fraction(1), Fraction(4, 3), Fraction(3, 2)]
    intercepts = [Fraction(0), Fraction(-1, 3), Fraction(1, 2)]
    all_pass = True
    constant_integrality = True
    for coefficients in product(range(-12, 13), repeat=3):
        if not 0 < sum(abs(c) for c in coefficients) <= 12:
            continue
        count += 1
        value = sum(c * y for c, y in zip(coefficients, values))
        slope = sum(c * a for c, a in zip(coefficients, slopes))
        intercept = sum(c * b for c, b in zip(coefficients, intercepts))
        if not slope:
            constant_integrality &= (
                intercept.denominator == 1 and value == intercept * denominator
            )
            constants.append(intercept)
        else:
            nonconstant.append(core(value) if value else 0)
        if not value:
            zeros.append(coefficients)
        else:
            all_pass &= core(value) >= denominator
    check.check(
        '2624 bounded coefficient vectors all survive', count == 2624 and all_pass
    )
    check.check(
        'constant and zero alternatives are retained',
        constant_integrality
        and set(zeros) == {(-7, 3, 2), (7, -3, -2)}
        and 1 in constants
        and -3 * values[0] + 2 * values[2] == denominator,
    )
    check.check(
        'varying forms already have large core', min(nonconstant) > 14 * denominator
    )

    irregular = json.loads(
        (Path(__file__).parent / 'assets/irregular.json').read_text()
    )
    word = irregular['word']
    values, denominator = word_cycle(word)
    K = len(word)
    pair_min, context_matches, pairs = None, True, 0
    for i, first in enumerate(values):
        for j in range(i + 1, K):
            difference = first - values[j]
            forward, total, backward = 0, 0, 0
            while forward < K and word[(i + forward) % K] == word[(j + forward) % K]:
                total += word[(i + forward) % K]
                forward += 1
            while (
                backward < K
                and word[(i - backward - 1) % K] == word[(j - backward - 1) % K]
            ):
                backward += 1
            context_matches &= (
                forward < K
                and backward < K
                and valuation(difference, 2) == total + 1
                and valuation(difference, 3) == backward
            )
            current = core(difference)
            pair_min = current if pair_min is None else min(pair_min, current)
            pairs += 1
    check.check(
        'irregular comparison passes every pair and exact two-sided contexts',
        K == 306
        and sum(word) == 485
        and pairs == 46665
        and context_matches
        and 100 * pair_min > 109 * denominator
        and 10 * pair_min < 11 * denominator,
    )
    ranks = sorted(range(K), key=values.__getitem__)
    minimum, comparisons, zeros = prefix_minimum([values[i] for i in ranks[:6]])
    check.check(
        'irregular comparison also passes its six-rank four-value tests',
        minimum >= denominator and comparisons == 210 and zeros == 0,
    )
    plus, minus = irregular['plus'], irregular['minus']
    difference = sum(values[i] for i in plus) - sum(values[i] for i in minus)
    check.check(
        'irregular comparison fails the specified twelve-rank tuple',
        plus == [0, 300]
        and minus == [305, 303]
        and set(plus + minus) <= set(ranks[:12])
        and difference != 0
        and 3 * denominator < 100 * core(difference) < 4 * denominator,
    )

    controls = [
        (3, 1, [1]),
        (3, -1, [5, 7]),
        (3, -1, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, [13, 33, 83]),
        (5, 1, [17, 43, 27]),
        (3, 59, [217, 355, 281, 451, 353, 559]),
    ]
    for multiplier, offset, values in controls:
        actual_rows = all(
            (multiplier * y + offset) >> valuation(multiplier * y + offset, 2)
            == values[(i + 1) % len(values)]
            for i, y in enumerate(values)
        )
        minimum, _, _ = prefix_minimum(values)
        check.check(
            f'literal integer control ({multiplier}, {offset}, {values[0]})',
            actual_rows and (minimum is None or minimum >= 1),
        )


def main() -> int:
    """Run the retained checks and return their aggregate status."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    try:
        verify(check)
    except (ValueError, TypeError, IndexError, ZeroDivisionError) as exc:
        check.check('exact evidence obligation', False, str(exc))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
