"""Check joint carry recursion and exact full-rank rational examples.

Ranks are computed modulo a checked prime with invertible denominators.
"""

import json
from functools import cache
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def multiply(row, matrix, prime=None):
    values = tuple(
        sum(row[i] * matrix[i][j] for i in range(len(row))) for j in range(len(row))
    )
    return values if prime is None else tuple(x % prime for x in values)


def states(matrices, prime=None):
    d = len(matrices[0])

    @cache
    def state(n):
        if n == 1:
            return (1,) + (0,) * (d - 1)
        return multiply(state(n // 2), matrices[n % 2], prime)

    return state


def rank_mod(rows, prime):
    pivots = {}
    for row in rows:
        row = list(row)
        for col, pivot in sorted(pivots.items()):
            factor = row[col]
            row = [(x - factor * y) % prime for x, y in zip(row, pivot, strict=True)]
        col = next((i for i, value in enumerate(row) if value), None)
        if col is not None:
            inverse = pow(row[col], -1, prime)
            pivots[col] = [x * inverse % prime for x in row]
    return len(pivots)


def rank_example(record):
    d, prime, denominator = record['dimension'], record['prime'], record['denominator']
    if d not in (2, 3, 4) or prime != 1000003 or denominator != 1000000:
        raise ValueError('unexpected rank parameters')
    inverse = pow(denominator, -1, prime)
    matrices = [
        [[x * inverse % prime for x in row] for row in matrix] for matrix in record['A']
    ]
    if len(matrices) != 2 or any(
        len(m) != d or any(len(r) != d for r in m) for m in matrices
    ):
        raise ValueError('wrong matrix shape')
    state = states(matrices, prime)

    def symmetric(n):
        v = state(n)
        return [v[i] * v[j] % prime for i in range(d) for j in range(i, d)]

    dimension = 2 * d * (d + 1)
    rows = [
        symmetric(m) + symmetric(3 * m) + symmetric(3 * m + 1) + symmetric(3 * m + 2)
        for m in range(1, dimension + 1)
    ]
    return rank_mod(rows, prime) == dimension


def recursion_example(d, offset):
    f = [[(i + 2 * j + offset) % 5 - 2 for j in range(d)] for i in range(d)]
    t = [[(2 * i - j + offset) % 7 - 3 for j in range(d)] for i in range(d)]
    state = states((f, t))
    for m in range(1, 2048):
        z, a, b, c = [state(n) for n in (m, 3 * m, 3 * m + 1, 3 * m + 2)]
        even = (multiply(z, f), multiply(a, f), multiply(a, t), multiply(b, f))
        odd = (multiply(z, t), multiply(b, t), multiply(c, f), multiply(c, t))
        if even != tuple(state(n) for n in (2 * m, 6 * m, 6 * m + 1, 6 * m + 2)):
            return False
        if odd != tuple(state(n) for n in (2 * m + 1, 6 * m + 3, 6 * m + 4, 6 * m + 5)):
            return False
    return True


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        prime = 1000003
        checker.check(
            'modulus is prime', all(prime % divisor for divisor in range(2, 1001))
        )
        records = json.loads((HERE / 'assets/rank_models.json').read_text())
        checker.check(
            'exactly dimensions two, three and four',
            len(records) == 3 and {r['dimension'] for r in records} == {2, 3, 4},
        )
        for record in records:
            checker.check(
                f'full joint quadratic rank d={record["dimension"]}',
                rank_example(record),
            )
        for d in (2, 3, 4):
            for offset in (1, 2):
                checker.check(
                    f'exact carry recursion d={d}, offset={offset}',
                    recursion_example(d, offset),
                )
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError) as error:
        checker.check('well-formed exact inputs', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
