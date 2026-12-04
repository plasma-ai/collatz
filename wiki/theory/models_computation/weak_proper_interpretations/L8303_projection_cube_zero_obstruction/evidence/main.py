"""Replay three universal native covariance identities and their scope controls.

All arithmetic is exact. Formal operator words use only PP=P and NNN=0.
Literal readout relations never remove their P or N descendants.
"""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
import json
from math import comb, lcm
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def shortcut(n, multiplier=3, constant=1):
    return (multiplier * n + constant) // 2 if n & 1 else n // 2


@lru_cache(None)
def state(n, degree=3):
    if n == 1:
        return {('s', ''): 1}
    old = state(n // 2, degree)
    bit = n & 1
    out = defaultdict(int, old if bit else {})
    for (generator, word), value in old.items():
        word = ('N' if bit else 'P') + word
        while 'PP' in word:
            word = word.replace('PP', 'P')
        if 'N' * degree not in word:
            out[(generator, word)] += value
    out[('c1' if bit else 'c0', '')] += 1
    return {key: value for key, value in out.items() if value}


def readout(value, order, degree=3):
    out = defaultdict(int)
    for (generator, word), coefficient in value.items():
        if generator == 'c1' and word == 'N' * (degree-1) and order < degree:
            continue
        if degree == 3 and generator == 'c1' and word == 'N' and order == 1:
            out[('s', 'NN')] -= coefficient
        else:
            out[(generator, word)] += coefficient
    return {key: value for key, value in out.items() if value}


def replay(checker, record, order, support, degree=3):
    rows = record['certificate']
    starts = [row['n'] for row in rows]
    weights = [Fraction(row['weight']) for row in rows]
    valid = (record['degree'] == degree and record['order'] == order
             and len(rows) == support and len(set(starts)) == support
             and all(type(n) is int and 3 <= n <= (512 if degree == 3 else 1024) for n in starts)
             and all(weight > 0 for weight in weights))
    checker.check(f'degree {degree}, order {order}: exact native positive support', valid)
    if not valid:
        raise ValueError('invalid covariance input')
    denominator = lcm(*(weight.denominator for weight in weights))
    accumulator = defaultdict(int)
    length = 0
    for n, weight in zip(starts, weights):
        target = shortcut(n)
        integer_weight = weight.numerator * (denominator // weight.denominator)
        length += integer_weight * (target.bit_length() - n.bit_length())
        for sign, value in ((1, readout(state(n, degree), order, degree)),
                            (-1, readout(state(target, degree), order, degree))):
            items = sorted(value.items())
            for i, (left, left_value) in enumerate(items):
                for right, right_value in items[i:]:
                    accumulator[(left, right)] += sign * integer_weight * left_value * right_value
    h = {('c1', 'N' * (order - 1)): 1}
    if order < degree:
        h[('s', 'N' * order)] = 1
    items = sorted(h.items())
    for i, (left, left_value) in enumerate(items):
        for right, right_value in items[i:]:
            accumulator[(left, right)] += denominator * left_value * right_value
    checker.check(f'degree {degree}, order {order}: zero length balance', length == 0)
    checker.check(f'degree {degree}, order {order}: every formal Gram entry', all(value == 0 for value in accumulator.values()))


def interfaces(checker):
    valid = True
    for k in range(1, 33):
        n = (1 << (k + 1)) - 1
        for _ in range(k):
            valid = valid and n > 2 and n & 1 == 1
            n = shortcut(n)
        valid = valid and n == 2 * 3**k - 1
    checker.check('actual positive all-ones orbit segments', valid)
    valid = True
    for k in range(1, 13):
        expected = {
            ('s', ''): 1, ('s', 'N'): k, ('s', 'NN'): comb(k, 2),
            ('c1', ''): k, ('c1', 'N'): comb(k, 2), ('c1', 'NN'): comb(k, 3),
        }
        expected = {key: value for key, value in expected.items() if value}
        valid = valid and state((1 << (k + 1)) - 1) == expected
    checker.check('odd binomial identity on actual initial words', valid)
    descendants = {('c1', 'PNN'): 2, ('c1', 'NP'): 3, ('c1', 'NN'): 1, ('c1', 'N'): 4}
    checker.check('readout restriction retains nonliteral descendants',
                  readout(descendants, 1) == {('c1', 'PNN'): 2, ('c1', 'NP'): 3, ('s', 'NN'): -4})


def scope_controls(checker, first):
    weights = [(row['n'], Fraction(row['weight'])) for row in first['certificate']]
    balances = [sum(weight * (shortcut(n, a, b).bit_length() - n.bit_length())
                    for n, weight in weights) for a, b in ((3, 1), (3, -1), (5, 1))]
    checker.check('arithmetic rule controls have different length balance',
                  balances == [0, Fraction(-1, 20), Fraction(18665467, 2493170)])

    @lru_cache(None)
    def order_four(n):
        if n == 1:
            return (1, 0, 0, 0)
        x = order_four(n // 2)
        if n & 1:
            return (x[0] + x[1], x[1] + x[2], x[2] + x[3], x[3] + 1)
        return (x[0], x[1] + 1, x[2], x[3])

    residual = 1 + sum(weight * (sum(x*x for x in order_four(n))
                                 - sum(x*x for x in order_four(shortcut(n)))) for n, weight in weights)
    checker.check('same covariance weights fail beyond N cubed zero', residual == Fraction(-9, 2))

    @lru_cache(None)
    def order_four_reset(n):
        if n == 1:
            return (0, 0, 0, 1)
        if not n & 1:
            return (0, 0, 0, 0)
        x = order_four_reset(n // 2)
        return (x[0] + x[1], x[1] + x[2], x[2] + x[3], x[3])

    signed_sum = sum(weight * (order_four_reset(n)[0]**2
                              - order_four_reset(shortcut(n))[0]**2) for n, weight in weights)
    checker.check('negative-semidefinite reuse also fails at order four', signed_sum == Fraction(79023, 498634))


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--assets', type=Path, default=HERE / 'assets')
    args = parser.parse_args()
    checker = Checker(quiet=True)
    try:
        records = json.loads((args.assets / 'covariance_weights.json').read_text())
        checker.check('three ordered covariance records', len(records) == 3)
        if len(records) != 3:
            raise ValueError('expected three records')
        for record, order, support in zip(records, (3, 2, 1), (81, 114, 107)):
            replay(checker, record, order, support)
        square_zero = json.loads((args.assets / 'square_zero_weights.json').read_text())
        checker.check('two ordered square-zero records', len(square_zero) == 2)
        if len(square_zero) != 2:
            raise ValueError('expected two square-zero records')
        for record, order, support in zip(square_zero, (2, 1), (173, 151)):
            replay(checker, record, order, support, degree=2)
        interfaces(checker)
        scope_controls(checker, records[0])
    except (OSError, ValueError, KeyError, TypeError, IndexError, ArithmeticError) as error:
        checker.check('execution', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
