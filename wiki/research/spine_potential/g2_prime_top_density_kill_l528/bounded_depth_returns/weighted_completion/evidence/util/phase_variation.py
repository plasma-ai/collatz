"""Exact first test of phase-ordered ideal-window matrices.

These are ideal rows, not realizers. The test only certifies the row variation
bound and unimodular change of coordinates, not a fixed-seed certificate.
"""

from .common import need
import math
from fractions import Fraction
from flint import fmpz_mat


def phase(t):
    p = 1
    while p < 2**t:
        p *= 3
    return Fraction(p, 2**t)


def rows_for(R, m, n):
    points = sorted(((phase(t), t) for t in range(100, 100 + n)))
    rows = []
    for s in range(m + 1):
        power = 1
        K = 0
        while power < 2**s:
            power *= 3
            K += 1
        H = Fraction(power, 2**s)
        row = []
        for x, _ in points:
            C = K if H * x < 3 else K - 1
            need(C >= 0, 'C >= 0')
            y = R * x * Fraction(3) ** C / 2**s
            val = 3 ** (K - C) * math.floor(y)
            direct = (
                math.floor(R * H * x) if H * x < 3 else 3 * math.floor(R * H * x / 3)
            )
            need(val == direct, 'val == direct')
            row.append(val)
        rows.append(row)
    return (points, rows)


def run():
    results = []
    for R in map(Fraction, [1, '3/2', '7/3', '17/5', 29]):
        for m in [4, 8, 16, 32]:
            n = 4 * m + 4
            points, rows = rows_for(R, m, n)
            differences = [
                [row[0]] + [row[j] - row[j - 1] for j in range(1, n)] for row in rows
            ]
            C = math.ceil(9 * R + 4)
            largest = max((sum((abs(x) for x in row)) for row in differences))
            need(largest <= C, 'largest <= C')
            need(
                fmpz_mat(rows).rank() == fmpz_mat(differences).rank(),
                'fmpz_mat(rows).rank() == fmpz_mat(differences).rank()',
            )
            minor_count = 0
            r = min(m + 1, 8)
            for shift in [0, n // 3, n - r]:
                selected = [row[shift : shift + r] for row in rows[:r]]
                dd = [
                    [row[0]] + [row[j] - row[j - 1] for j in range(1, r)]
                    for row in selected
                ]
                a, b = (fmpz_mat(selected).det(), fmpz_mat(dd).det())
                need(a == b and abs(int(a)) <= C**r, 'a == b and abs(int(a)) <= C ** r')
                need(
                    all((sum((abs(x) for x in row)) <= C for row in dd)),
                    'all((sum((abs(x) for x in row)) <= C for row in dd))',
                )
                minor_count += 1
            results.append(
                dict(
                    R=str(R),
                    m=m,
                    n=n,
                    rank=fmpz_mat(rows).rank(),
                    row_variation_bound=C,
                    largest_difference_l1=largest,
                    minor_checks=minor_count,
                    status='ideal matrix only; no integer admissibility',
                )
            )
    return results
