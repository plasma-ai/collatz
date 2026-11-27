"""Rebuild every contextual row and check all four exact quartic identities.

The written degree lemma justifies the necessary leading rows. Counts here
enumerate index subsets, independently of the discovery streaming recurrence.
"""

import itertools
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
DEGREE = 4
ALLOWED = {
    ('A', 'f0', '0f'),
    ('A', 'f1', '0t'),
    ('A', 'f2', '1f'),
    ('A', 't0', '1t'),
    ('A', 't1', '2f'),
    ('A', 't2', '2t'),
    ('B', '0', 't'),
    ('B', '1', 'ff'),
    ('B', '2', 'ft'),
    ('D', 'f', ''),
    ('D', 't', '2'),
}
EXPECTED_ROWS = {4: (0, 70), 3: (247, 529), 2: (267, 511), 1: (253, 520)}


def require(condition, message):
    if not condition:
        raise ValueError(message)


@lru_cache(maxsize=2000)
def count(word):
    return Counter(
        ''.join(word[i] for i in positions)
        for length in range(1, DEGREE + 1)
        for positions in itertools.combinations(range(len(word)), length)
    )


def rebuild(context):
    kind, lhs, rhs = (context[key] for key in ('kind', 'lhs', 'rhs'))
    prefix, suffix = context['pre'], context['post']
    require((kind, lhs, rhs) in ALLOWED, 'unknown rewrite rule')
    require(kind != 'B' or prefix == '', 'leading rule has a prefix')
    require(kind != 'D' or suffix == '', 'ending rule has a suffix')
    require(all(x in 'ft012' for x in prefix + suffix), 'invalid context letter')
    row_type = context['type']
    if row_type == 'finite':
        samples = [(1, 1)]
    else:
        require(row_type == 'leading', 'unknown row type')
        order = DEGREE - (2 if Counter(lhs) == Counter(rhs) else 1)
        require(context['order'] == order, 'incorrect leading difference order')
        samples = [
            (k, (-1) ** (order - k) * math.comb(order, k)) for k in range(order + 1)
        ]
    actual = defaultdict(int)
    for k, multiplier in samples:
        left = count(prefix * k + lhs + suffix * k)
        right = count(prefix * k + rhs + suffix * k)
        for pattern in left.keys() | right.keys():
            actual[pattern] += multiplier * (left[pattern] - right[pattern])
    actual = {p: v for p, v in actual.items() if v}
    divisor = context['divisor']
    require(
        type(divisor) is int and divisor > 0, 'row divisor must be a positive integer'
    )
    require(all(v % divisor == 0 for v in actual.values()), 'inexact row division')
    actual = {p: v // divisor for p, v in actual.items()}
    if row_type == 'leading':
        require(
            all(len(p) == DEGREE for p in actual), 'lower-degree term in leading row'
        )
    return actual


def verify_record(record):
    target_degree = record['leading_t_degree']
    total = defaultdict(Fraction)
    kinds = Counter()
    for item in record['inequalities']:
        weight = Fraction(item['weight'])
        require(weight >= 0, 'negative inequality multiplier')
        row = rebuild(item['context'])
        if 'delta' in item:
            require(row == item['delta'], 'stored row differs from reconstructed row')
        for pattern, value in row.items():
            total[pattern] += weight * value
        kinds[item['context']['type']] += 1
    for pattern, value in record['higher_zero_multipliers'].items():
        require(
            set(pattern) == {'t'} and target_degree < len(pattern) <= DEGREE,
            'multiplier uses an unassumed zero coefficient',
        )
        total[pattern] += Fraction(value)
    actual = {p: v for p, v in total.items() if v}
    require(actual == {'t' * target_degree: Fraction(-1)}, 'exact dual identity fails')
    require(
        (kinds['finite'], kinds['leading']) == EXPECTED_ROWS[target_degree],
        'certificate support differs from its documented coverage',
    )
    return dict(kinds)


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--certificate', type=Path, default=HERE / 'assets/quartic_certificate.json'
    )
    args = parser.parse_args()
    checker = Checker()
    try:
        data = json.loads(args.certificate.read_text())
        require(data['degree'] == DEGREE, 'the consumer requires degree four')
        require(
            sorted(row['leading_t_degree'] for row in data['dual_tests'])
            == [1, 2, 3, 4],
            'all four distinct highest pure-t cases are mandatory',
        )
        for record in data['dual_tests']:
            kinds = verify_record(record)
            checker.check(
                f'exact identity for pure-t degree {record["leading_t_degree"]}', True
            )
            print(
                json.dumps({'degree': record['leading_t_degree'], 'row_types': kinds})
            )
    except (ValueError, ArithmeticError, KeyError, TypeError, OSError) as error:
        checker.check('complete exact quartic certificate', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
