# evidence: entry
"""Exact original-bank projection test after automatic leading-tail elimination.

Run from the repository root. Uses sympy and python-flint, no assets, a few
seconds. It tests finite primitive margins; it supplies no infinite rate.
"""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm

import sympy
from flint import fmpq, fmpq_mat, fmpq_poly

from tools import Checker, evidence_parser


def affine_matrices(
    n: int, a: int, eta: int, noise: Callable[[int], int] | None = None
) -> tuple[list[list[Fraction]], list[list[Fraction]], list[list[Fraction]]]:
    """Return slope, constant and leading matrices in the ORIGINAL bank M."""
    if noise is None:
        noise = lambda m: m.bit_count() % 2
    q = Fraction(a, 2)
    h_values = [(Fraction(-a), Fraction(0))]
    b_values = [(Fraction(-2), Fraction(0))]
    leading = [Fraction(0)]
    for m in range(1, 4 * (n - 1) + 1):
        bit, beta = noise(m), 1 + (m + 2) // 3
        factor = q**bit / 2
        b_values.append((factor * h_values[-1][0], factor * (h_values[-1][1] - eta)))
        h_values.append(tuple(q**beta * value for value in b_values[-1]))
        leading.append(-eta * q**bit / 2)
    rows = [1 + (i + 2) // 3 for i in range(n)]
    maximum, last = max(rows), n - 1
    slopes = [
        [b_values[i + 3 * j][0] for j in range(n)] + [Fraction(0)] for i in range(n)
    ] + [[Fraction(0)] * (n + 1)]
    constants = [
        [b_values[i + 3 * j][1] for j in range(n)] + [eta * q ** (maximum - rows[i])]
        for i in range(n)
    ]
    constants.append([q ** (last - j) for j in range(n)] + [q ** (maximum + last)])
    leading_matrix = [
        [leading[i + 3 * j] for j in range(n)] + [eta * q ** (maximum - rows[i])]
        for i in range(n)
    ]
    leading_matrix.append(constants[-1][:])
    return slopes, constants, leading_matrix


def polynomial(values: list[fmpq]) -> tuple[list[int], fmpq_poly]:
    """Interpolate and remove the complete integer coefficient gcd."""
    result = fmpq_poly([])
    for i, value in enumerate(values):
        basis, denominator = fmpq_poly([1]), 1
        for j in range(len(values)):
            if i != j:
                basis *= fmpq_poly([-j, 1])
                denominator *= i - j
        result += basis * (value / denominator)
    if not result:
        return [], result
    rational = [Fraction(int(c.p), int(c.q)) for c in result.coeffs()]
    denominator = lcm(*(c.denominator for c in rational))
    integer = [int(c * denominator) for c in rational]
    content = gcd(*integer) * (1 if integer[-1] > 0 else -1)
    return [c // content for c in integer], result


def compatible_bank(
    a: int, eta: int, precision: int, noise: Callable[[int], int] | None = None
) -> int:
    """Sum the exact prefix with one denominator and one modular inverse."""
    if noise is None:
        noise = lambda m: m.bit_count() % 2
    modulus = 1 << precision
    numerator, exponent, j = 1, 0, 0
    while True:
        j += 1
        depth = 1 + (j + 2) // 3 + noise(j)
        if j + exponent + depth >= precision:
            break
        exponent += depth
        numerator = numerator * a**depth + (1 << (j + exponent))
    return -eta * numerator * pow(a ** (1 + exponent), -1, modulus) % modulus


def determinant(
    slopes: list[list[Fraction]],
    constants: list[list[Fraction]],
    columns: tuple[int, ...],
    value: int,
) -> fmpq:
    """Evaluate one affine projected minor exactly."""
    matrix = [
        [slopes[i][j] * value + constants[i][j] for j in columns]
        for i in range(len(slopes))
    ]
    return fmpq_mat(
        [[fmpq(v.numerator, v.denominator) for v in row] for row in matrix]
    ).det()


def run(
    checker: Checker, n: int, a: int = 3, eta: int = 1
) -> list[tuple[Fraction, tuple[int, ...], int, int, list[int]]]:
    """Check every h-column projected minor in the retained leading-tail range."""
    cutoff = (n + 2) // 3
    slopes, constants, leading = affine_matrices(n, a, eta)
    tail = sympy.Matrix(
        [
            [sympy.Rational(v.numerator, v.denominator) for v in row[cutoff:]]
            for row in leading
        ]
    )
    kernel = tail.T.nullspace()
    prefix = f'a={a},eta={eta},n={n}'
    if not checker.check(f'{prefix}: annihilator dimension', len(kernel) == cutoff):
        return []
    annihilator = [[Fraction(v[i]) for i in range(n + 1)] for v in kernel]
    checker.check(
        f'{prefix}: exact tail annihilation',
        all(
            sum(annihilator[i][k] * leading[k][j] for k in range(n + 1)) == 0
            for i in range(cutoff)
            for j in range(cutoff, n + 1)
        ),
    )
    projected = [
        [
            [
                sum(annihilator[i][k] * matrix[k][j] for k in range(n + 1))
                for j in range(n)
            ]
            for i in range(cutoff)
        ]
        for matrix in (slopes, constants)
    ]
    precision = 4 * n**3 + 500
    bank, modulus = compatible_bank(a, eta, precision), 1 << precision
    reports = []
    for columns in combinations(range(cutoff, n), cutoff):
        values = [
            determinant(*projected, columns, value) for value in range(cutoff + 1)
        ]
        coefficients, interpolated = polynomial(values)
        label = f'{prefix},J={columns}'
        checker.check(
            f'{label}: extra interpolation value',
            interpolated(cutoff + 1) == determinant(*projected, columns, cutoff + 1),
        )
        if not checker.check(f'{label}: nonzero polynomial', bool(coefficients)):
            continue
        checker.check(f'{label}: complete primitive gcd', gcd(*coefficients) == 1)
        value = 0
        for coefficient in reversed(coefficients):
            value = (value * bank + coefficient) % modulus
        if not checker.check(f'{label}: uncapped bank value', value != 0):
            continue
        exponent = (value & -value).bit_length() - 1
        norm = sum(abs(c) for c in coefficients)
        reports.append(
            (Fraction(1 << exponent, norm), columns, exponent, norm, coefficients)
        )
    reports.sort(reverse=True)
    return reports


def main() -> int:
    """Run the finite original-bank selection and sign/multiplier controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    expected = {
        3: ((1,), 20, 17),
        6: ((2, 3), 126, 138),
        9: ((3, 4, 5), 369, 429),
        12: ((4, 5, 6, 7), 805, 985),
    }
    for n, (columns, exponent, bits) in expected.items():
        reports = run(checker, n)
        if not reports:
            continue
        _, selected, value, norm, _ = reports[0]
        checker.check(
            f'n={n}: best exact selection',
            (selected, value, norm.bit_length()) == (columns, exponent, bits),
        )
        if n >= 6:
            checker.check(f'n={n}: every tested margin negative', reports[0][0] < 1)
        if n <= 6:
            negative = run(checker, n, eta=-1)
            checker.check(
                f'n={n}: sign control preserves norm and value',
                [(row[1], row[2], row[3]) for row in reports]
                == [(row[1], row[2], row[3]) for row in negative],
            )
            run(checker, n, a=5)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
