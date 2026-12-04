"""Exact rational periods and positive orthogonal fixed-axis drifts."""

from fractions import Fraction as F
import json
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def eye(d):
    return [[F(int(i == j)) for j in range(d)] for i in range(d)]


def transpose(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, column)) for column in zip(*b)] for row in a]


def cross(x, y):
    return [x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0]]


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--assets', type=Path, default=HERE / 'assets')
    args = parser.parse_args()
    checker = Checker(quiet=True)
    try:
        records = json.loads((args.assets / 'period_drifts.json').read_text())
        checker.check('four specified rational cycle points',
                      [(row['num'], row['den']) for row in records] == [(-19, 11), (-23, 11), (-29, 11), (-38, 11)])
        r0 = [[1, 0, 0], [0, F(3, 5), F(-4, 5)], [0, F(4, 5), F(3, 5)]]
        r1 = [[F(5, 13), 0, F(12, 13)], [0, 1, 0], [F(-12, 13), 0, F(5, 13)]]
        checker.check('orthogonal maps', all(mm(transpose(r), r) == eye(3) for r in (r0, r1)))
        v = [1, 2, -1]
        affine = [[row+[sign*v[i]] for i, row in enumerate(r)]+[[0, 0, 0, 1]] for r, sign in ((r0, -1), (r1, 1))]
        drifts = []
        for record in records:
            numerator = record['num']
            bits, states = [], []
            for _ in range(39):
                states.append(numerator)
                bit = numerator & 1
                bits.append(bit)
                numerator = (numerator-11*bit)//2
            period = bits[8:18]
            checker.check(f"{record['num']}/11: exact balanced period",
                          period == record['word'] and sum(period) == 5 and states[8] == states[18])
            product = eye(4)
            for bit in period:
                product = mm(product, affine[bit])
            rotation = [row[:3] for row in product[:3]]
            translation = [row[3] for row in product[:3]]
            equations = [[rotation[i][j]-int(i == j) for j in range(3)] for i in range(3)]
            axis = next((a for i in range(3) for j in range(i+1, 3)
                         if any(a := cross(equations[i], equations[j]))), None)
            if axis is None:
                raise ValueError('expected one-dimensional fixed axis')
            checker.check(f"{record['num']}/11: exact fixed axis",
                          all(sum(x*y for x, y in zip(row, axis)) == 0 for row in equations))
            drift = sum(x*y for x, y in zip(axis, translation))**2/sum(x*x for x in axis)
            checker.check(f"{record['num']}/11: retained positive rational drift",
                          drift == F(record['squared_drift_per_period']) and drift > 0)
            drifts.append(drift)
        checker.check('averaging retains the positive quadratic coefficient', len(drifts) == 4 and len(set(drifts)) == 1)
    except (OSError, ValueError, KeyError, TypeError, IndexError, ArithmeticError) as error:
        checker.check('execution', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
