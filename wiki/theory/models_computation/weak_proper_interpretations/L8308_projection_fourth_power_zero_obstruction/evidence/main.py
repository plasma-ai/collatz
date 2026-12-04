"""Replay exact fourth-power-zero projection covariances and scope controls."""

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
def formal_state(n):
    if n < 1:
        raise ValueError('a numeral must be positive')
    value = {('s', ''): 1}
    for bit in bin(n)[3:]:
        out = defaultdict(int, value if bit == '1' else {})
        for (generator, word), coefficient in value.items():
            if bit == '0':
                new_word = word if word.startswith('P') else 'P' + word
            elif word.startswith('NNN'):
                continue
            else:
                new_word = 'N' + word
            out[(generator, new_word)] += coefficient
        out[('c1' if bit == '1' else 'c0', '')] += 1
        value = {key: coefficient for key, coefficient in out.items() if coefficient}
    return value


def restrict_readout(value, order):
    relations = {}
    for j in range(order + 1, 5):
        relations[('c1', 'N' * (j - 1))] = {('s', 'N' * j): -1} if j < 4 else {}
    out = defaultdict(int)
    for key, coefficient in value.items():
        for replacement, factor in relations.get(key, {key: 1}).items():
            out[replacement] += coefficient * factor
    return {key: coefficient for key, coefficient in out.items() if coefficient}


def add_outer(accumulator, value, multiplier):
    items = sorted(value.items())
    for i, (left, a) in enumerate(items):
        for right, b in items[i:]:
            accumulator[(left, right)] += multiplier * a * b


def replay(checker, record, order, support, largest):
    rows = record['certificate']
    starts = [row['n'] for row in rows]
    weights = [Fraction(row['weight']) for row in rows]
    valid = (record['degree'] == 4 and record['order'] == order
             and len(rows) == support and len(set(starts)) == support
             and max(starts) == largest
             and all(type(n) is int and 3 <= n <= 2047 for n in starts)
             and all(weight > 0 for weight in weights))
    checker.check(f'order {order}: exact positive native support', valid)
    if not valid:
        raise ValueError('invalid covariance support')
    denominator = lcm(*(weight.denominator for weight in weights))
    accumulator = defaultdict(int)
    length = 0
    for n, weight in zip(starts, weights):
        target = shortcut(n)
        integer_weight = weight.numerator * (denominator // weight.denominator)
        length += integer_weight * (target.bit_length() - n.bit_length())
        add_outer(accumulator, restrict_readout(formal_state(n), order), integer_weight)
        add_outer(accumulator, restrict_readout(formal_state(target), order), -integer_weight)
    h = {('c1', 'N' * (order - 1)): 1}
    if order < 4:
        h[('s', 'N' * order)] = 1
    add_outer(accumulator, h, denominator)
    checker.check(f'order {order}: zero length balance', length == 0)
    checker.check(f'order {order}: every formal Gram entry',
                  all(value == 0 for value in accumulator.values()))


def interfaces(checker):
    segments = True
    for k in range(1, 33):
        n = (1 << (k + 1)) - 1
        for _ in range(k):
            segments = segments and n > 2 and n & 1 == 1
            n = shortcut(n)
        segments = segments and n == 2 * 3**k - 1
    checker.check('actual positive all-ones finite segments', segments)
    for k in range(0, 13):
        expected = {('s', 'N' * j): comb(k, j) for j in range(4)}
        expected.update({('c1', 'N' * j): comb(k, j + 1) for j in range(4)})
        expected = {key: value for key, value in expected.items() if value}
        actual = formal_state((1 << (k + 1)) - 1)
        checker.check(f'odd binomial expansion k={k}', actual == expected)
        checker.check(f'complete literal readout restriction k={k}',
                      restrict_readout(actual, 0) == {('s', ''): 1})
    descendants = {('c1', 'PNNN'): 2, ('c1', 'PNN'): 3,
                   ('c1', 'NPN'): 4, ('c1', 'NNN'): 5, ('c1', 'NN'): 6}
    checker.check('literal restrictions retain operator descendants',
                  restrict_readout(descendants, 1) == {
                      ('c1', 'PNNN'): 2, ('c1', 'PNN'): 3,
                      ('c1', 'NPN'): 4, ('s', 'NNN'): -6})


def fixed_faces(checker, data):
    model = data['model']
    P, seed, c0, c1 = (model[key] for key in ('P', 'seed', 'c0', 'c1'))
    identity = [[int(i == j) for j in range(5)] for i in range(5)]
    pp = [[sum(P[i][k] * P[k][j] for k in range(5)) for j in range(5)] for i in range(5)]
    checker.check('fixed zero matrix is idempotent', pp == P)
    checker.check('fixed fifth coordinate is invariant and zero update is translation there',
                  seed[4] == -1 and c0[4] == -1 and c1[4] == 0
                  and P[4] == [0] * 5
                  and all(P[i][:4] == identity[i][:4] for i in range(4))
                  and [c0[i] - P[i][4] for i in range(4)] == [0, 2, 0, 0])

    @lru_cache(None)
    def state(n):
        if n == 1:
            return tuple(seed)
        x = state(n // 2)
        if n & 1:
            return tuple(x[i] + (x[i+1] if i < 3 else 0) + c1[i] for i in range(5))
        return tuple(sum(a * b for a, b in zip(row, x)) + c for row, c in zip(P, c0))

    active = list(range(5))
    checker.check('four fixed faces and a final contradiction', len(data['records']) == 5)
    for index, record in enumerate(data['records']):
        checker.check(f'fixed face {index}: justified coordinates', record['active'] == active)
        rows = record.get('native_weights', record.get('contradiction', []))
        weights = [(row['n'], Fraction(row['weight'])) for row in rows]
        checker.check(f'fixed face {index}: positive actual native starts',
                      bool(weights) and all(3 <= n <= 255 and w > 0 for n, w in weights))
        acc = defaultdict(Fraction)
        length = Fraction(0)
        for n, weight in weights:
            target = shortcut(n)
            length += weight * (target.bit_length() - n.bit_length())
            a, b = state(n), state(target)
            for i in active:
                for j in active:
                    if i <= j:
                        acc[(i, j)] += weight * (a[i] * a[j] - b[i] * b[j])
        if 'negative_diagonal' in record:
            killed = []
            for row in record['negative_diagonal']:
                coordinate, weight = row['coordinate'], Fraction(row['weight'])
                checker.check(f'fixed face {index}: positive diagonal remainder',
                              coordinate in active and weight > 0)
                acc[(coordinate, coordinate)] += weight
                killed.append(coordinate)
            checker.check(f'fixed face {index}: exact zero-length PSD identity',
                          length == 0 and all(value == 0 for value in acc.values()))
            active = [i for i in active if i not in killed]
        else:
            checker.check('fixed final face has a strict finite contradiction',
                          length == 1 and all(value == 0 for value in acc.values()))


def controls(checker, first):
    weights = [(row['n'], Fraction(row['weight'])) for row in first['certificate']]
    balances = [sum(w * (shortcut(n, a, b).bit_length() - n.bit_length()) for n, w in weights)
                for a, b in ((3, 1), (3, -1), (5, 1))]
    checker.check('3x+1, 3x-1 and 5x+1 arithmetic balances', balances == [
        0, Fraction(-1, 70),
        Fraction(158099268447168284707444743760017, 15323716609294942233641097103280)])

    @lru_cache(None)
    def order_five(n):
        if n == 1:
            return (0, 0, 0, 0, 1)
        if not n & 1:
            return (0,) * 5
        x = order_five(n // 2)
        return tuple(x[i] + (x[i+1] if i < 4 else 0) for i in range(5))

    covariance = sum(w * (order_five(n)[0]**2 - order_five(shortcut(n))[0]**2)
                     for n, w in weights)
    checker.check('same first-list PSD conclusion fails at order five', covariance == Fraction(
        4153048176070803889851910817449, 50478125301206868534347143399040) and covariance > 0)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--assets', type=Path, default=HERE / 'assets')
    args = parser.parse_args()
    checker = Checker(quiet=True)
    try:
        records = json.loads((args.assets / 'covariance_weights.json').read_text())
        checker.check('four ordered covariance records', len(records) == 4)
        if len(records) != 4:
            raise ValueError('expected four records')
        for record, order, support, largest in zip(records, (4, 3, 2, 1),
                                                   (335, 324, 293, 282), (2047, 2046, 2021, 1985)):
            replay(checker, record, order, support, largest)
        interfaces(checker)
        fixed_faces(checker, json.loads((args.assets / 'fixed_projection_faces.json').read_text()))
        controls(checker, records[0])
    except (OSError, ValueError, KeyError, TypeError, IndexError, ArithmeticError) as error:
        checker.check('execution', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
