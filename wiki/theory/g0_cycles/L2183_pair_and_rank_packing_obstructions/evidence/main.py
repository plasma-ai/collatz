"""Exact finite evidence for L2183.

Run from the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/evidence/main.py

Checks both claim fixtures, all twelve-rank four-value comparisons, the
explicit twenty-four-rank repair, 65 retained pairwise ghosts and their
four-value certificates, and six literal integer controls. Arithmetic is
integer/Fraction only. Runtime is a few seconds, memory below 256 MiB.
No global four-value selection theorem or exhaustive word census is checked.
"""

import json
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser


def core(value):
    value = abs(value)
    if not value:
        raise ValueError('zero has no two-prime core')
    value >>= (value & -value).bit_length() - 1
    while value % 3 == 0:
        value //= 3
    return value


def cycle(word):
    if not word or any(type(e) is not int or e <= 0 for e in word):
        raise ValueError('invalid exponent word')
    value, total = 0, 0
    for exponent in word:
        value = 3 * value + (1 << total)
        total += exponent
    denominator = (1 << total) - 3 ** len(word)
    if denominator <= 0:
        raise ValueError('nonpositive conductor')
    values = []
    for exponent in word:
        values.append(value)
        value, remainder = divmod(3 * value + denominator, 1 << exponent)
        if remainder:
            raise ValueError('row division is not exact')
    if value != values[0]:
        raise ValueError('cycle does not close')
    if len(set(values)) != len(values) or min(values) <= denominator:
        raise ValueError('values are repeated or not above one')
    if any(value % 2 == 0 for value in values) or values[0] % denominator == 0:
        raise ValueError('values are not odd rational nonintegers')
    return values, denominator


def pair_minimum(values):
    return min(core(a - b) for i, a in enumerate(values) for b in values[i + 1 :])


def prefix_passes(values, denominator, size):
    ranks = sorted(range(len(values)), key=lambda i: values[i])[:size]
    sums = sorted(
        values[i] + values[j] for i, j in combinations_with_replacement(ranks, 2)
    )
    comparisons, zeros = 0, 0
    for i, a in enumerate(sums):
        for b in sums[i + 1 :]:
            if a == b:
                zeros += 1
            else:
                comparisons += 1
                if core(b - a) < denominator:
                    return False, comparisons, zeros
    return True, comparisons, zeros


def tuple_value(row, values):
    positive, negative = row['plus'], row['minus']
    if len(positive) != 2 or len(negative) != 2:
        raise ValueError('not a balanced four-value expression')
    if any(type(i) is not int or not 0 <= i < len(values) for i in positive + negative):
        raise ValueError('invalid tuple positions')
    return sum(values[i] for i in positive) - sum(values[i] for i in negative)


def is_prefix_tuple(row, values, size):
    ranks = set(sorted(range(len(values)), key=lambda i: values[i])[:size])
    return set(row['plus'] + row['minus']) <= ranks


def step(value, multiplier, offset):
    successor = multiplier * value + offset
    if successor <= 0:
        raise ValueError('control step is nonpositive')
    return successor >> ((successor & -successor).bit_length() - 1)


def verify(data, check):
    row = data['pair_fixture']
    expected_word = [1, 1, 1, 1, 1, 1, 2, 1, 2, 2, 6, 2, 1, 1, 1, 1, 2]
    values, denominator = cycle(row['word'])
    check.check(
        'pair fixture word, reduced denominator, and every pair',
        row['word'] == expected_word
        and denominator == 5077565
        and gcd(values[0], denominator) == 1
        and pair_minimum(values) == 5496433,
    )
    difference = tuple_value(row, values)
    check.check(
        'specified four-value repair of pair fixture',
        row['plus'] == [13, 15]
        and row['minus'] == [12, 0]
        and difference == 12129340
        and Fraction(core(difference), denominator) == Fraction(606467, 1015513),
    )

    row = data['prefix_fixture']
    values, denominator = cycle(row['word'])
    holds, comparisons, zeros = prefix_passes(values, denominator, 12)
    check.check(
        'complete twelve-rank four-value obstruction',
        len(row['word']) == 15601
        and sum(row['word']) == 24727
        and holds
        and comparisons + zeros == 3003,
        f'{comparisons} nonzero comparisons; {zeros} exact zeros',
    )
    difference = tuple_value(row, values)
    check.check(
        'specified twenty-four-rank repair',
        row['plus'] == [14619, 14610]
        and row['minus'] == [14556, 14550]
        and is_prefix_tuple(row, values, 24)
        and difference != 0
        and core(difference) < denominator,
    )

    calibration = data['calibration']
    check.check('65 retained calibration rows', len(calibration) == 65)
    cells = {}
    for i, row in enumerate(calibration):
        values, denominator = cycle(row['word'])
        key = (len(values), sum(row['word']))
        cells[key] = cells.get(key, 0) + 1
        difference = tuple_value(row, values)
        check.check(
            f'calibration {i}: all pairs survive and a twelve-rank tuple fails',
            pair_minimum(values) >= denominator
            and is_prefix_tuple(row, values, 12)
            and difference != 0
            and core(difference) < denominator,
        )
    check.check(
        'calibration cells',
        cells == {(17, 27): 20, (29, 46): 5, (41, 65): 20, (306, 485): 20},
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
        check.check(
            f'literal control ({multiplier}, {offset}, {values[0]})',
            all(
                step(y, multiplier, offset) == values[(i + 1) % len(values)]
                for i, y in enumerate(values)
            )
            and prefix_passes(values, 1, len(values))[0],
        )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    try:
        data = json.loads((Path(__file__).parent / 'assets/packing.json').read_text())
        verify(data, check)
    except (ValueError, KeyError, IndexError, TypeError, ZeroDivisionError) as exc:
        check.check('exact evidence obligation', False, str(exc))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
