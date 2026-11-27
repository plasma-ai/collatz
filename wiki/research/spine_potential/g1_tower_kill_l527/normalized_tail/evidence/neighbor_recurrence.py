# evidence: entry
"""Check the exact affine moment recurrence and an off-support neighbor defect.

Run from the repository root. No assets; python-flint; a few seconds.
This does not bound the selected reduced-neighbor gcd at q=3/2.
"""

from __future__ import annotations

from math import gcd

from flint import fmpz_poly

from tools import Checker, evidence_parser


def monomial(exponent: int) -> fmpz_poly:
    """Return the indicated monomial in t."""
    return fmpz_poly([0] * exponent + [1])


def exact_division(numerator: fmpz_poly, denominator: fmpz_poly) -> fmpz_poly:
    """Divide and fail if polynomial integrality does not hold."""
    quotient, remainder = divmod(numerator, denominator)
    if remainder:
        raise ArithmeticError('non-exact polynomial division')
    return quotient


def determinant(matrix: list[list[fmpz_poly]]) -> fmpz_poly:
    """Compute an integer polynomial determinant by fraction-free elimination."""
    matrix = [row[:] for row in matrix]
    previous, sign = fmpz_poly([1]), 1
    for k in range(len(matrix) - 1):
        if not matrix[k][k]:
            row = next(i for i in range(k + 1, len(matrix)) if matrix[i][k])
            matrix[k], matrix[row] = matrix[row], matrix[k]
            sign = -sign
        for i in range(k + 1, len(matrix)):
            for j in range(k + 1, len(matrix)):
                numerator = matrix[k][k] * matrix[i][j] - matrix[i][k] * matrix[k][j]
                matrix[i][j] = exact_division(numerator, previous)
        previous = matrix[k][k]
    return sign * matrix[-1][-1]


def reduced(order: int) -> fmpz_poly:
    """Remove the Vandermonde and the maximal monomial from the core determinant."""
    matrix = [
        [
            monomial(3 * i * j)
            * (1 + 2 * monomial(i + j + 2) + 4 * monomial(2 * i + 2 * j + 4))
            for j in range(order)
        ]
        for i in range(order)
    ]
    vandermonde = fmpz_poly([1])
    for i in range(order):
        for j in range(i + 1, order):
            vandermonde *= monomial(j) - monomial(i)
    quotient = exact_division(determinant(matrix), vandermonde)
    coefficients = quotient.coeffs()
    valuation = next(i for i, value in enumerate(coefficients) if value)
    return fmpz_poly(coefficients[valuation:])


def away_value(poly: fmpz_poly, multiplier: int) -> int:
    """Evaluate at 2/a, clear the denominator, and remove primes 2 and a."""
    degree = poly.degree()
    value = abs(
        sum(int(poly[k]) * 2**k * multiplier ** (degree - k) for k in range(degree + 1))
    )
    if not value:
        raise ArithmeticError('zero rational specialization')
    for prime in (2, multiplier):
        while value % prime == 0:
            value //= prime
    return value


def main() -> int:
    """Check the recurrence, the off-support witness, and actual-root controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    t = monomial(1)
    coefficients = [-(t**3), t + t**2 + t**3, -(1 + t + t**2), fmpz_poly([1])]
    moments = [
        monomial(3 * ell * (ell - 1) // 2)
        * (1 + 2 * monomial(ell + 2) + 4 * monomial(2 * ell + 4))
        for ell in range(16)
    ]
    for ell in range(13):
        value = sum(
            (
                coefficients[r]
                * monomial(9 * ell + 9 - 3 * r * ell - 3 * r * (r - 1) // 2)
                * moments[ell + r]
                for r in range(4)
            ),
            fmpz_poly([]),
        )
        checker.check(f'ell={ell}: exact moment recurrence', not value)
    polynomials = [reduced(order) for order in range(1, 6)]
    checker.check(
        'off-support finite minors',
        [int(poly(172)) % 191 for poly in polynomials] == [4, 0, 0, 163, 189],
    )
    checker.check(
        'exact order 95',
        next(k for k in range(1, 191) if pow(172, k, 191) == 1) == 95,
    )
    checker.check('selected by 211/2', 2 * pow(211, -1, 191) % 191 == 172)
    checker.check('not selected by 3/2', 2 * pow(3, -1, 191) % 191 != 172)
    for multiplier, expected in ((3, 1), (5, 9)):
        common = gcd(
            away_value(polynomials[1], multiplier),
            away_value(polynomials[2], multiplier),
        )
        checker.check(f'a={multiplier}: initial actual C_2', common == expected)
    common = gcd(away_value(polynomials[1], 211), away_value(polynomials[2], 211))
    checker.check('a=211: actual neighbor divisor', common % 191 == 0)
    checker.check(
        'a=211: no short-period divisor',
        all((pow(211, k, 191) - pow(2, k, 191)) % 191 != 0 for k in range(1, 95)),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
