"""Exact finite evidence for L2171's bounded-combination hybrid obstruction.

Run from the repository root with uv run --no-sync python <this path>.
The retained 306-exponent word determines a positive rational cycle. Check
all nonzero differences of pair sums within every common exponent context,
every pair after removing powers of 2 and 3, all separation-length strips,
two stronger certificates, an exact-zero control, and six integer controls.
All arithmetic is integer or Fraction. The full check takes seconds and
less than 256 MiB. It does not prove any uniform integer-cycle exclusion.
"""

from __future__ import annotations

import json
from collections import defaultdict
from fractions import Fraction
from itertools import pairwise, product
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser


def states(word: list[int]) -> tuple[list[int], int]:
    """Construct common numerators and check exact division at every row."""
    numerator, power = 0, 1
    for exponent in word:
        numerator = 3 * numerator + power
        power <<= exponent
    denominator = power - 3 ** len(word)
    if denominator <= 0:
        raise ValueError('the supplied word has no positive unit-offset center')
    values = []
    value = numerator
    for exponent in word:
        values.append(value)
        value, remainder = divmod(3 * value + denominator, 1 << exponent)
        if remainder:
            raise ValueError('nonexact common-numerator division')
    if value != numerator:
        raise ValueError('the reconstructed cycle does not close')
    return values, denominator


def core(value: int, prime: int = 3) -> int:
    """Remove all powers of 2 and the specified odd prime from a nonzero value."""
    value = abs(value)
    if not value:
        raise ValueError('zero has no nonzero normalized separation')
    value >>= (value & -value).bit_length() - 1
    while value % prime == 0:
        value //= prime
    return value


def four_minimum(
    word: list[int], values: list[int], denominator: int
) -> Fraction | None:
    """Enumerate contexts; adjacent distinct sorted pair sums attain each minimum."""
    size = len(word)
    best = None
    for length in range(size):
        groups: dict[tuple[int, ...], list[int]] = defaultdict(list)
        for start in range(size):
            context = tuple(word[(start + j) % size] for j in range(length))
            groups[context].append(start)
        repeated = False
        for context, positions in groups.items():
            if len(positions) < 2:
                continue
            repeated = True
            sums = sorted(
                {
                    values[a] + values[b]
                    for index, a in enumerate(positions)
                    for b in positions[index:]
                }
            )
            difference = min(b - a for a, b in pairwise(sums))
            ratio = Fraction(difference, denominator * (1 << (1 + sum(context))))
            best = ratio if best is None else min(best, ratio)
        if not repeated:
            break
    return best


def pair_minimum(
    values: list[int], denominator: int, prime: int = 3
) -> Fraction | None:
    """All distinct ordinary-value pairs, with their full two-prime divisor."""
    differences = (
        core(a - b, prime)
        for i, a in enumerate(values)
        for b in values[i + 1 :]
        if a != b
    )
    result = min(differences, default=None)
    return None if result is None else Fraction(result, denominator)


def brute_four(word: list[int], values: list[int]) -> Fraction | None:
    """Independent direct four-position check for the small integer controls."""
    best = None
    size = len(word)
    for positions in product(range(size), repeat=4):
        a, b, c, d = positions
        difference = abs(values[a] + values[b] - values[c] - values[d])
        if not difference:
            continue
        exponent_sum = 0
        for length in range(size):
            ratio = Fraction(difference, 1 << (1 + exponent_sum))
            best = ratio if best is None else min(best, ratio)
            exponents = {word[(i + length) % size] for i in positions}
            if len(exponents) != 1:
                break
            exponent_sum += exponents.pop()
    return best


def strip_range(word: list[int], start: int, length: int) -> Fraction:
    """Multiplicative range of all length+1 vertices of a cyclic context."""
    height = Fraction(1)
    low = high = height
    for j in range(length):
        height *= Fraction(3, 1 << word[(start + j) % len(word)])
        low, high = min(low, height), max(high, height)
    return high / low


def controls(checker: Checker) -> None:
    """Both certificate families must preserve actual integer affine cycles."""
    cases = (
        ('trivial', 3, 1, [1], [2]),
        ('minus_five', 3, -1, [5, 7], [1, 2]),
        ('minus_seventeen', 3, -1, [17, 25, 37, 55, 41, 61, 91], [1, 1, 1, 2, 1, 1, 4]),
        ('five_thirteen', 5, 1, [13, 33, 83], [1, 1, 5]),
        ('five_seventeen', 5, 1, [17, 43, 27], [1, 3, 3]),
        ('offset_59', 3, 59, [217, 355, 281, 451, 353, 559], [1, 2, 1, 2, 1, 3]),
    )
    for name, multiplier, offset, values, word in cases:
        size = len(values)
        checker.check(
            f'{name}: exact positive odd integer cycle',
            len(set(values)) == size
            and all(value > 0 and value % 2 for value in values)
            and all(
                multiplier * values[i] + offset
                == (1 << word[i]) * values[(i + 1) % size]
                for i in range(size)
            ),
        )
        four = four_minimum(word, values, 1)
        pair = pair_minimum(values, 1, multiplier)
        checker.check(
            f'{name}: four-value test agrees with direct enumeration',
            four == brute_four(word, values),
        )
        checker.check(
            f'{name}: integer controls survive',
            (four is None or four >= 1) and (pair is None or pair >= 1),
        )
    rational_four = four_minimum([1, 2, 1, 2, 1, 3], [217, 355, 281, 451, 353, 559], 59)
    checker.check(
        'offset-59 normalization is rejected as rational',
        rational_four is not None and rational_four < 1,
    )


def main() -> int:
    """Reconstruct the literal witness and check every finite claimed clause."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    data = json.loads((Path(__file__).parent / 'assets' / 'fixture.json').read_text())
    word = data['word']
    checker.check(
        '306 positive exponents with total 485',
        len(word) == 306
        and sum(word) == 485
        and all(isinstance(e, int) and e > 0 for e in word),
    )
    values, denominator = states(word)
    checker.check(
        'the common denominator is reduced and coprime to six',
        gcd(values[0], denominator) == 1 and gcd(denominator, 6) == 1,
    )
    checker.check(
        'distinct odd numerators greater than the denominator',
        len(set(values)) == 306
        and all(value > denominator and value % 2 for value in values),
    )
    checker.check(
        'all exact unit-offset rows close',
        all(
            3 * values[i] + denominator == (1 << word[i]) * values[(i + 1) % 306]
            for i in range(306)
        ),
    )
    checker.check('the center is not integral', denominator > 1)

    four = four_minimum(word, values, denominator)
    pair = pair_minimum(values, denominator)
    checker.check(
        'every shared-context four-value ratio exceeds 13/10',
        four is not None and Fraction(13, 10) < four < Fraction(4, 3),
    )
    checker.check(
        'every full two-prime pair ratio exceeds 7/5',
        pair is not None and Fraction(7, 5) < pair < Fraction(3, 2),
    )
    span = max(values) - min(values)
    checker.check(
        'the separation length is exactly 26',
        2 * 3**25 * denominator <= span < 2 * 3**26 * denominator,
    )
    ranges = [strip_range(word, start, 26) for start in range(306)]
    checker.check(
        'the smallest context range is 81/16', min(ranges) == Fraction(81, 16)
    )
    checker.check(
        'no context is confined to ratio 21/10',
        all(value > Fraction(21, 10) for value in ranges),
    )

    six = sum(values[i] for i in (256, 259, 250)) - sum(
        values[i] for i in (252, 257, 261)
    )
    checker.check(
        'the six-value repair is nonzero and smaller than two',
        Fraction(19, 100) < Fraction(abs(six), 2 * denominator) < Fraction(1, 5),
    )
    four_repair = values[258] + values[261] - values[255] - values[263]
    checker.check(
        'the four-value repair has exactly the stated valuations',
        four_repair % (4 * 3**8) == 0 and (four_repair // (4 * 3**8)) % 6 in (1, 5),
    )
    checker.check(
        'extra divisibility repairs the four-value failure',
        0 < Fraction(core(four_repair), denominator) < Fraction(1, 200),
    )
    checker.check(
        'the homogeneous numerator module has content two',
        gcd(*(value - values[0] for value in values[1:])) == 2,
    )

    zero = data['zero_sum_control']
    offset, integers, exponents = zero['c'], zero['values'], zero['word']
    checker.check(
        'the zero-sum fixture is a primitive offset-five cycle',
        offset == 5
        and len(integers) == len(exponents) == 17
        and len(set(integers)) == 17
        and gcd(*integers) == 1
        and all(value > offset and value % 2 for value in integers)
        and all(
            3 * integers[i] + offset == (1 << exponents[i]) * integers[(i + 1) % 17]
            for i in range(17)
        ),
    )
    a, b, c, d = zero['collision']
    checker.check(
        'distinct pairs give an exact zero, not a certificate',
        len({a, b, c, d}) == 4
        and integers[a] + integers[b] == integers[c] + integers[d] == 1070,
    )
    controls(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
