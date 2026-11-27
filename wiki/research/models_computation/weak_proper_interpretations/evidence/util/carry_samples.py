"""Exact ranks for a fixed set of positive three-dimensional digit pairs."""

import json
from collections import Counter
from pathlib import Path

import sympy as s


def rank_mod(matrix, prime):
    pivots = {}
    for row in matrix.tolist():
        row = [int(x) % prime for x in row]
        for col, pivot in sorted(pivots.items()):
            factor = row[col]
            row = [(x - factor * y) % prime for x, y in zip(row, pivot, strict=True)]
        col = next((j for j, value in enumerate(row) if value), None)
        if col is not None:
            inverse = pow(row[col], -1, prime)
            pivots[col] = [value * inverse % prime for value in row]
    return len(pivots)


def check_carry_samples(checker):
    prime = 1000003
    checker.check('carry rank modulus is prime', all(prime % d for d in range(2, 1001)))
    path = Path(__file__).resolve().parents[1] / 'assets/carry_pairs.json'
    records = json.loads(path.read_text())
    checker.check(
        'eight fixed pairs in each of four rank types',
        Counter(r['kind'] for r in records)
        == Counter({'2_2': 8, '2_3': 8, '3_2': 8, 'common_kernel': 8}),
    )
    for index, record in enumerate(records):
        f, t = s.Matrix(record['F']), s.Matrix(record['T'])
        if (
            f.shape != (3, 3)
            or t.shape != (3, 3)
            or any(x <= 0 for m in (f, t) for x in m)
        ):
            raise ValueError('not a positive three-dimensional integer pair')
        expected = (
            (2, 2)
            if record['kind'] == 'common_kernel'
            else tuple(map(int, record['kind'].split('_')))
        )
        checker.check(
            f'pair {index}: stated digit ranks', (f.rank(), t.rank()) == expected
        )
        if record['kind'] == 'common_kernel':
            checker.check(f'pair {index}: common kernel', f.col_join(t).rank() == 2)
        variables = s.symbols('b:27')
        b0, b1, b2 = [s.Matrix(3, 3, variables[9 * c : 9 * c + 9]) for c in range(3)]
        slacks = [
            f * b0 - b0 * f,
            f * b1 - b0 * t,
            f * b2 - b1 * f,
            t * b0 - b1 * t,
            t * b1 - b2 * f,
            t * b2 - b2 * t,
        ]
        coefficient, constant = s.linear_eq_to_matrix(
            [x for m in slacks for x in m], variables
        )
        checker.check(
            f'pair {index}: only zero carries solve the exact equations',
            coefficient.shape == (54, 27)
            and rank_mod(coefficient, prime) == 27
            and constant == s.zeros(54, 1),
        )
