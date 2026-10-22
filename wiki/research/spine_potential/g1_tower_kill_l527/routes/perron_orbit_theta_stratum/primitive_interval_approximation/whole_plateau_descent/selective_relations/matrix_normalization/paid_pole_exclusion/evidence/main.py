"""Exact controls for the full-prefix pole and normalization-cost argument.

Run from the repository root with uv run --no-sync python <this path>.
Default and --quick have identical scope and take a few seconds. Arithmetic
is exact over rational polynomials, using one python-flint thread. Checks
cover the two full-prefix formulas, a long binary prefix failing the full
test, paid determinant-one integral-prefix controls, a polynomial-determinant
control that defeats an overextension, and the displayed parameter bounds.
The universal pole/valuation proof is on the owning page, not inferred from
these finite cases. No rational binary realizer or uniform supplier is found.
The driver reads no private files or other evidence implementation.
"""

from __future__ import annotations

from itertools import pairwise, product
from math import inf, lcm

from flint import ctx, fmpq, fmpq_poly

from tools import Checker, evidence_parser

ctx.threads = 1
Z = fmpq_poly([0, 1])
ONE = fmpq_poly([1])
ZERO = fmpq_poly([])
Matrix = tuple[fmpq_poly, fmpq_poly, fmpq_poly, fmpq_poly]


def valuation(value: fmpq) -> int | float:
    """Exact valuation for nonzero rational inputs; infinity for zero."""
    numerator, denominator = int(value.numerator), int(value.denominator)
    if numerator == 0:
        return inf
    numerator = abs(numerator)
    return (numerator & -numerator).bit_length() - (
        denominator & -denominator
    ).bit_length()


def series(num: fmpq_poly, den: fmpq_poly, length: int) -> list:
    """Expand at a constant-one denominator, with no convergence claim."""
    if den[0] != 1:
        raise ValueError('denominator constant must be one')
    result = []
    for j in range(length):
        result.append(
            num[j]
            - sum(den[i] * result[j - i] for i in range(1, min(j, den.degree()) + 1))
        )
    return result


def binary(values: list) -> bool:
    """Test actual binary-product coefficients."""
    return values[0] == 1 and all(
        right in (left, 2 * left) for left, right in pairwise(values)
    )


def corrected(
    num: fmpq_poly, den: fmpq_poly, p: int, d: int, x: int, power: int
) -> list:
    """Expand either the reciprocal-square or linear correction."""
    result = series(num, den, 2 * p)
    for i, value in enumerate(series(d * Z - x, den**power, p - 1)):
        result[p + 1 + i] += value
    return result


def transformed(matrix: Matrix, p: int, d: int, x: int) -> tuple:
    """Direct conductor multiplication, separate from corrected()."""
    first, second = 1 - Z**p + Z * (d * Z - x), 1 - Z**p
    a, b, c, e = matrix
    return a * first + b * second, c * first + e * second


def clearing(matrix: Matrix) -> tuple[int, int]:
    """Least clearing integer and actual integral coefficient one-norm."""
    common = lcm(
        *(int(coefficient.denominator) for poly in matrix for coefficient in poly)
    )
    norm = sum(abs(common * coefficient) for poly in matrix for coefficient in poly)
    if norm.denominator != 1:
        raise RuntimeError('clearing did not produce an integer norm')
    return common, int(norm)


def linear_bezout_matrix(
    alpha: fmpq, kappa: fmpq, d: int, x: int
) -> tuple[fmpq_poly, fmpq_poly, Matrix]:
    """Construct the normalized inverse for Q=1-z/alpha, P=Q+kappa*z."""
    reciprocal = 1 / alpha
    den = 1 - reciprocal * Z
    num = den + kappa * Z
    first = 1 + (reciprocal - reciprocal**2 / kappa) * Z
    lower = -(reciprocal**2 / kappa) * Z
    f = 1 + Z * (d * Z - x)
    return num, den, (first, num - first * f, lower, den - lower * f)


def paid_pole_controls(checks: Checker) -> None:
    """Complete integral prefixes with a genuine expensive inverse."""
    count = 0
    for p, a, d in product((5, 8, 12, 19), (1, 2, 5), (3, 9)):
        x = 1 << a
        alpha = fmpq(x + (1 << ((p + 1) * a)), d)
        kappa = x * alpha**p
        num, den, matrix = linear_bezout_matrix(alpha, kappa, d, x)
        full = corrected(num, den, p, d, x, 2)
        hpoly = fmpq_poly(full)
        direct_num, direct_den = transformed(matrix, p, d, x)
        common, norm = clearing(matrix)
        label = f'paid p={p},a={a},D={d}'
        checks.check(
            label + ' normalized coprime model and determinant one',
            num[0] == den[0] == 1
            and num.gcd(den) == 1
            and matrix[0] * den - matrix[2] * num == 1
            and matrix[0] * matrix[3] - matrix[1] * matrix[2] == 1
            and tuple(poly[0] for poly in matrix) == (1, 0, 0, 1),
        )
        checks.check(
            label + ' full contact is integral at two but not binary',
            series(direct_num, direct_den, 2 * p) == full
            and all(valuation(value) >= 0 for value in full)
            and not binary(full),
        )
        residual = den**2 * hpoly - num * den - Z ** (p + 1) * (d * Z - x)
        checks.check(
            label + ' full polynomial residual',
            all(residual[j] == 0 for j in range(2 * p)),
        )
        high = fmpq_poly(list(residual)[2 * p :])
        checks.check(
            label + ' root and exact high-tail identity',
            den(alpha) == 0
            and valuation(alpha) == a
            and valuation(d * alpha - x) == (p + 1) * a
            and d * alpha - x == -(alpha ** (p - 1)) * high(alpha)
            and all(valuation(value) >= -2 * a for value in high),
        )
        checks.check(
            label + ' every displayed price is paid',
            valuation(fmpq(common)) == (p + 3) * a
            and valuation(num(alpha)) == (p + 2) * a
            and -matrix[2](alpha) * num(alpha) == 1
            and valuation(fmpq(common)) >= p * a
            and norm >= 2 * common,
        )
        count += 1
    checks.check('complete paid pole family', count == 24)


def missing_second_half(checks: Checker) -> None:
    """A binary first half and first correction still fail the full identity."""
    num = fmpq_poly([1, fmpq(1, 2), fmpq(-1, 2), fmpq(-1, 2), 1, 0, 1, -2, 10])
    den = fmpq_poly([1, fmpq(-1, 2), -1, -1, 2, 0, 0, -8, 8])
    expected = [
        1,
        1,
        1,
        2,
        2,
        2,
        4,
        8,
        16,
        16,
        32,
        32,
        32,
        64,
        64,
        128,
        128,
        256,
        256,
        256,
        640,
    ]
    values = series(num, den, len(expected))
    checks.check(
        'retained degree-eight first-half control',
        num.gcd(den) == 1
        and values == expected
        and binary(values[:20])
        and not binary(values)
        and min(valuation(value) for value in den) == -1,
    )
    p, d, x = 19, 729, 128
    square = corrected(num, den, p, d, x, 2)
    checks.check(
        'square correction fails after a passed first correction',
        binary(square[:21])
        and square[20:24] == [512, 921, 1433, fmpq(9107, 4)]
        and valuation(square[23]) == -2,
    )
    triangular = (ONE, num - (1 + Z * (d * Z - x)), ZERO, den)
    first, second = transformed(triangular, p, d, x)
    linear = corrected(num, den, p, d, x, 1)
    common, norm = clearing(triangular)
    checks.check(
        'polynomial determinant changes the prefix formula',
        triangular[0] * triangular[3] - triangular[1] * triangular[2] == den
        and series(first, second, 2 * p) == linear
        and binary(linear[:21])
        and linear[20:22] == [512, 985]
        and common == 2
        and norm < 1 << (4 * p),
    )
    residual = den * fmpq_poly(linear) - num - Z ** (p + 1) * (d * Z - x)
    checks.check(
        'linear residual and evaluation use the same pair',
        all(residual[j] == 0 for j in range(2 * p))
        and den(fmpq(x, d)) != 0
        and first(fmpq(x, d)) * den(fmpq(x, d)) == num(fmpq(x, d)) * second(fmpq(x, d)),
    )


def determinant_scope_controls(checks: Checker) -> None:
    """A nonconstant determinant invalidates the inverse-cost inference."""
    count = 0
    for p, a, d in product((12, 19), (1, 3, 5), (3, 9)):
        x = 1 << a
        alpha = fmpq(x)
        delta = d * alpha - x
        den = 1 - Z / alpha
        num = den - delta * alpha**p * Z
        matrix = (ONE, num - (1 + Z * (d * Z - x)), ZERO, den)
        full = corrected(num, den, p, d, x, 1)
        expected = (
            [fmpq(1)]
            + [-delta * alpha ** (p + 1 - j) for j in range(1, p + 1)]
            + [-d * alpha]
            + [fmpq(0)] * (p - 2)
        )
        common, norm = clearing(matrix)
        direct_num, direct_den = transformed(matrix, p, d, x)
        label = f'polynomial determinant p={p},a={a},D={d}'
        checks.check(
            label + ' full integral prefix and coprimality',
            num.gcd(den) == 1
            and full == expected
            and series(direct_num, direct_den, 2 * p) == full
            and all(value.denominator == 1 for value in full)
            and not binary(full),
        )
        checks.check(
            label + ' low clearing and vanishing determinant at the pole',
            common == x
            and valuation(fmpq(common)) == a < p * a
            and matrix[0] * matrix[3] - matrix[1] * matrix[2] == den
            and den(alpha) == 0
            and num(alpha) != 0
            and den(fmpq(x, d)) != 0
            and norm >= x ** (p + 2),
        )
        # The untransformed companion has determinant z^(2p) R.
        base_den = 1 - Z**p
        quotient, remainder = divmod(Z ** (2 * p - 1), base_den)
        companion = (remainder - Z * (d * Z - x) * quotient, remainder)
        wn = matrix[0] * companion[0] + matrix[1] * companion[1]
        wd = matrix[2] * companion[0] + matrix[3] * companion[1]
        checks.check(
            label + ' exact conductor determinant',
            direct_num * wd - direct_den * wn == den * Z ** (2 * p) * (d * Z - x),
        )
        count += 1
    checks.check('complete polynomial-determinant scope family', count == 12)


def parameters(checks: Checker) -> None:
    """Finite exact arithmetic controls of the separate universal inequalities."""
    for n in range(6, 65):
        m, d = 1 << n, n + 6
        den = 3**d
        a = den.bit_length() - 3
        t = (4 * m + 3 * d - 1) // (3 * d)
        p, b = m // 2, t + 2
        checks.check(
            f'whole plateau n={n}',
            4 * (1 << a) < den < 8 * (1 << a)
            and p > 2 * b + 2
            and (p + 1 - b) * a + 1 > 2 * m,
        )


def main() -> int:
    """Run all controls with optimization-safe explicit checks."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    paid_pole_controls(checks)
    missing_second_half(checks)
    determinant_scope_controls(checks)
    parameters(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
