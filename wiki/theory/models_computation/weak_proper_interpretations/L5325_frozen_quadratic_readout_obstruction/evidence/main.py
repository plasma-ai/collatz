"""Recompute four rational quadratic-readout separation identities.

The matrices and nonnegative weights are exact inputs. No SDP solver is used.
"""

import json
from fractions import Fraction as Q
from functools import cache
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def symmetric_coefficients(v):
    return [
        v[i] * v[j] * (1 if i == j else 2)
        for i in range(len(v))
        for j in range(i, len(v))
    ]


def verify(record):
    d = record['d']
    matrices = [[[Q(x) for x in row] for row in matrix] for matrix in record['A']]
    if d != 4 or len(matrices) != 2:
        raise ValueError('expected two four-dimensional digit matrices')
    if any(len(m) != d or any(len(row) != d for row in m) for m in matrices):
        raise ValueError('wrong matrix shape')

    @cache
    def state(n):
        if n == 1:
            return (Q(1), Q(0), Q(0), Q(0))
        u, matrix = state(n // 2), matrices[n % 2]
        return tuple(sum(u[i] * matrix[i][j] for i in range(d)) for j in range(d))

    total, mass = [Q(0)] * (d * (d + 1) // 2), Q(0)
    for term in record['terms']:
        weight = Q(term['weight'])
        if weight < 0:
            raise ValueError('negative separation weight')
        if 'direction' in term:
            v = list(map(Q, term['direction']))
            if len(v) != d:
                raise ValueError('wrong direction length')
            coefficients = symmetric_coefficients(v)
            mass += weight * sum(x * x for x in v)
        else:
            m = term['m']
            if not isinstance(m, int) or not 1 <= m <= record['X']:
                raise ValueError('source outside the stated window')
            if term['kind'] == 'E':
                source, target = 2 * m, m
            elif term['kind'] == 'O':
                source, target = 2 * m + 1, 3 * m + 2
            else:
                raise ValueError('unknown comparison kind')
            coefficients = [
                x - y
                for x, y in zip(
                    symmetric_coefficients(state(source)),
                    symmetric_coefficients(state(target)),
                    strict=True,
                )
            ]
        total = [x + weight * y for x, y in zip(total, coefficients, strict=True)]
    return all(x == 0 for x in total) and mass == 1


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        records = json.loads((HERE / 'assets/models.json').read_text())
        keys = [(r['denominator'], r['X']) for r in records]
        checker.check(
            'all four witnesses present',
            len(keys) == 4
            and set(keys)
            == {(10000, 128), (10000, 256), (1000000, 128), (1000000, 256)},
        )
        for denominator in (10000, 1000000):
            pairs = [r['A'] for r in records if r['denominator'] == denominator]
            checker.check(
                f'fixed matrix pair denominator {denominator}',
                len(pairs) == 2 and pairs[0] == pairs[1],
            )
        for record in records:
            checker.check(
                f'exact separation denominator={record["denominator"]}, window={record["X"]}',
                verify(record),
            )
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError) as error:
        checker.check('well-formed exact matrix witness', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
