"""Exact affine-saturation and complete-carrier interpolation controls.

The two owner pages prove the universal statements. These checks retain every
balanced basis coordinate, use literal small matrices and exact rational
arithmetic, and test the new four-term relations on both large rational words.
No floating embeddings, large lattice reduction, or source theorem is used.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Sequence
from fractions import Fraction
from itertools import combinations_with_replacement, permutations
from math import comb, factorial, gcd, lcm, prod

from sympy import ZZ, Matrix
from sympy.matrices.normalforms import smith_normal_form

from tools import Checker

from .cofactor import decorated_word
from .integral_cancellation import CONTROLS

Element = tuple[Fraction, ...]


def balanced_point(
    word: tuple[int, ...],
) -> tuple[int, int, int, int, list[int], Element]:
    """Literal prefixes, original gcd, and the complete rational marked point."""
    period, total = len(word), sum(word)
    prefixes = []
    exponent = rho = 0
    for letter in word:
        prefixes.append(exponent)
        rho = 3 * rho + 2**exponent
        exponent += letter
    delta = 2**total - 3**period
    g = gcd(delta, rho)
    raw = [prefixes[period - 1 - i] + total * i // period for i in range(period)]
    minimum = min(raw)
    c = [entry - minimum for entry in raw]
    orbit = []
    value = Fraction(rho, delta)
    for letter in word:
        orbit.append(value)
        value = (3 * value + 1) / 2**letter
    if value != orbit[0]:
        raise ValueError('The literal rational candidate did not close.')
    gamma = tuple(-(2 ** c[i]) * orbit[period - 1 - i] for i in range(period))
    return delta, rho, g, abs(delta) // g, c, gamma


class BalancedAlgebra:
    """The full integral basis eta^i/2^floor(Ai/K), without component projection."""

    def __init__(self, period: int, total: int) -> None:
        """Set the complete basis and its marked element h=3-eta."""
        self.period, self.total = period, total
        self.floors = [total * i // period for i in range(period)]
        self.one = tuple(Fraction(i == 0) for i in range(period))
        self.zero = (Fraction(0),) * period
        eta = [Fraction(0)] * period
        eta[1 % period] = Fraction(2 ** (self.floors[1] if period > 1 else total))
        self.h = self.subtract(self.scale(self.one, 3), tuple(eta))

    @staticmethod
    def add(left: Element, right: Element) -> Element:
        """Add coefficient vectors in the same full basis."""
        return tuple(a + b for a, b in zip(left, right, strict=True))

    @staticmethod
    def subtract(left: Element, right: Element) -> Element:
        """Subtract coefficient vectors in the same full basis."""
        return tuple(a - b for a, b in zip(left, right, strict=True))

    @staticmethod
    def scale(value: Element, scalar: int | Fraction) -> Element:
        """Multiply every coefficient by an exact rational scalar."""
        return tuple(entry * scalar for entry in value)

    def multiply(self, left: Element, right: Element) -> Element:
        """Multiply with eta^K=2^A and the exact balanced-basis weights."""
        result = [Fraction(0)] * self.period
        for i, a in enumerate(left):
            for j, b in enumerate(right):
                wrap, target = divmod(i + j, self.period)
                exponent = (
                    wrap * self.total
                    + self.floors[target]
                    - self.floors[i]
                    - self.floors[j]
                )
                if exponent < 0:
                    raise ValueError('A balanced-basis product was not integral.')
                result[target] += a * b * 2**exponent
        return tuple(result)

    def power(self, value: Element, exponent: int) -> Element:
        """Take a nonnegative power by exact binary multiplication."""
        result = self.one
        while exponent:
            if exponent % 2:
                result = self.multiply(result, value)
            value = self.multiply(value, value)
            exponent //= 2
        return result

    def determinant(self, matrix: Sequence[Sequence[Element]]) -> Element:
        """Independent small determinant over the commutative algebra."""
        size = len(matrix)
        result = self.zero
        for order in permutations(range(size)):
            term = self.one
            for i in range(size):
                term = self.multiply(term, matrix[i][order[i]])
            inversions = sum(
                order[i] > order[j] for i in range(size) for j in range(i + 1, size)
            )
            result = self.add(result, self.scale(term, (-1) ** inversions))
        return result

    def matrix(self, value: Element) -> Matrix:
        """Return multiplication by the element on every basis vector."""
        columns = [
            self.multiply(value, tuple(Fraction(i == j) for i in range(self.period)))
            for j in range(self.period)
        ]
        return Matrix(columns).T

    def quotient(self, value: Element, modulus: int) -> int:
        """Original quotient eta=3; rational denominators must be units."""
        if modulus == 1:
            return 0
        result = 0
        for i, entry in enumerate(value):
            if gcd(entry.denominator, modulus) != 1:
                raise ValueError('The rational lift has no image in this quotient.')
            result += (
                entry.numerator
                * pow(entry.denominator, -1, modulus)
                * pow(3, i, modulus)
                * pow(pow(2, self.floors[i], modulus), -1, modulus)
            )
        return result % modulus


def homogeneous_relations(matrix: Matrix, degree: int, ideal_power: bool) -> Matrix:
    """Degree part of (linear rows), or of their degree-th ideal power."""
    period = matrix.rows
    monomials = list(combinations_with_replacement(range(period), degree))
    positions = {monomial: i for i, monomial in enumerate(monomials)}
    rows = []
    if ideal_power:
        for factors in monomials:
            polynomial = {(): 1}
            for factor in factors:
                expanded: dict[tuple[int, ...], int] = defaultdict(int)
                for monomial, value in polynomial.items():
                    for j in range(period):
                        expanded[tuple(sorted((*monomial, j)))] += value * int(
                            matrix[factor, j]
                        )
                polynomial = expanded
            rows.append([polynomial.get(monomial, 0) for monomial in monomials])
    else:
        for tail in combinations_with_replacement(range(period), degree - 1):
            for i in range(period):
                row = [0] * len(monomials)
                for j in range(period):
                    row[positions[tuple(sorted((*tail, j)))]] += int(matrix[i, j])
                rows.append(row)
    return Matrix(rows)


def elementary_divisors(matrix: Matrix) -> list[int]:
    """Return all invariant factors, retaining multiplicities and zeros."""
    diagonal = smith_normal_form(matrix, domain=ZZ)
    return sorted(abs(int(diagonal[i, i])) for i in range(min(diagonal.shape)))


def check_saturation(checker: Checker) -> None:
    """Check original-g clearing and the ordinary and thickened ideal costs."""
    data_ok = adjugate_ok = primitive_ok = True
    for _, word, _, expected in CONTROLS:
        delta, rho, g, q, c, gamma = balanced_point(word)
        data_ok &= (delta, rho, g, q) == expected
        algebra = BalancedAlgebra(len(word), sum(word))
        matrix = algebra.matrix(algebra.h)
        beta = Matrix([2**exponent for exponent in c])
        a = Matrix([int(q * value) for value in gamma])
        primitive_ok &= gcd(q, *(int(value) for value in a)) == 1
        adjugate = matrix.adjugate()
        sign = -1 if delta > 0 else 1
        adjugate_ok &= sign * adjugate * matrix == abs(delta) * Matrix.eye(len(word))
        adjugate_ok &= sign * adjugate * beta == g * a
        adjugate_ok &= matrix * Matrix(gamma) == beta
    checker.check(
        'auxiliary points retain all five original gcds and denominators', data_ok
    )
    checker.check(
        'primitive point generators retain their exact common denominator', primitive_ok
    )
    checker.check(
        'original-g clearing agrees with the complete adjugate identities', adjugate_ok
    )

    ordinary_ok = powers_ok = True
    cases = [((2,) * 2, degree) for degree in range(1, 5)]
    cases += [((2,) * 3, degree) for degree in range(1, 4)]
    cases += [((1, 1, 1, 2, 1, 1, 4), 2)]
    for word, degree in cases:
        _, _, g, q, _, _ = balanced_point(word)
        if q != 1:
            raise ValueError('The centered ideal control was not integral.')
        period = len(word)
        algebra = BalancedAlgebra(period, sum(word))
        matrix = algebra.matrix(algebra.h)
        size = comb(period + degree - 1, degree)
        ordinary = elementary_divisors(homogeneous_relations(matrix, degree, False))
        ordinary_ok &= ordinary == [1] * (size - 1) + [g]
        actual = elementary_divisors(homogeneous_relations(matrix, degree, True))
        expected = sorted(
            g**j
            for j in range(degree + 1)
            for _ in range(comb(period + degree - j - 2, degree - j))
        )
        powers_ok &= actual == expected
    checker.check(
        'ordinary affine-ideal degrees retain a single original-g torsion factor',
        ordinary_ok,
    )
    checker.check(
        'thickened affine ideals retain the complete moment elementary divisors',
        powers_ok,
    )


def check_coordinate_zeros(checker: Checker) -> None:
    """Replay every coordinate of the rational family and integral boundary."""
    zeros_ok = denominators_ok = identities_ok = margins_ok = True
    for n in (1, 2):
        r, s = 8**n, 9**n
        word = decorated_word(r, s)
        delta, _, g, q, c, gamma = balanced_point(word)
        period, total = len(word), sum(word)
        shifts = (0, 6 * r, 6 * s, 6 * (r + s))
        zeros_ok &= len({shift % period for shift in shifts}) == 4
        zeros_ok &= all(
            gamma[i]
            - gamma[(i + shifts[1]) % period]
            - gamma[(i + shifts[2]) % period]
            + gamma[(i + shifts[3]) % period]
            == 0
            for i in range(period)
        )
        denominators_ok &= q > 1 and gcd(g, q) == 1
        denominators_ok &= lcm(*(value.denominator for value in gamma)) == q
        identities_ok &= delta == 2**total - 3**period
        for i in range(period):
            previous = (i - 1) % period
            weight = 2 ** (
                total * (previous + 1) // period - total * previous // period
            )
            identities_ok &= 3 * gamma[i] - weight * gamma[previous] == 2 ** c[i]
        if n == 2:
            margins_ok &= g**8 > 2 ** (7 * total + 8)
    delta, _, g, q, _, gamma = balanced_point((2,) * 9)
    repeated_ok = q == 1 and gamma == (-1,) * 9 and g == delta
    repeated_ok &= gamma[0] - gamma[1] == 0 and g**8 > 2 ** (7 * 18 + 8)
    checker.check(
        'both literal rational words have every stated four-term coordinate zero',
        zeros_ok,
    )
    checker.check(
        'four-term zeros retain the full rational denominators and original gcds',
        denominators_ok,
    )
    checker.check(
        'every large-word coordinate still satisfies its marked carrier equation',
        identities_ok,
    )
    checker.check(
        'the primitive rational zero control forbids the required relation margin',
        margins_ok,
    )
    checker.check(
        'the repeated-trivial zero control is integral and retains its exception',
        repeated_ok,
    )


def check_interpolation_grids(checker: Checker) -> None:
    """Check complete norms, failed nonlinear division, and its scalar repair."""
    complete_ok = same_class_ok = vandermonde_ok = norm_ok = newton_ok = True
    nonlinear_ok = cubic_failure_ok = norm_denominator_ok = residual_norm_ok = True
    zero_component_ok = trace_failure_ok = True
    seen_controls: set[str] = set()
    for label, word, _, expected in CONTROLS:
        seen_controls.add(label)
        delta, rho, g, q, c, gamma = balanced_point(word)
        period, total = len(word), sum(word)
        algebra = BalancedAlgebra(period, total)
        complete_ok &= (delta, rho, g, q) == expected
        complete_ok &= algebra.matrix(algebra.h).det() == -delta
        complete_ok &= algebra.multiply(algebra.h, gamma) == tuple(
            Fraction(2**exponent) for exponent in c
        )
        for degree in (1, 2, 3):
            multiplicity = degree * (degree + 1) // 2
            points = [
                algebra.add(gamma, algebra.scale(algebra.h, i))
                for i in range(degree + 1)
            ]
            same_class_ok &= all(
                algebra.quotient(point, g) == algebra.quotient(gamma, g)
                for point in points
            )
            determinant = algebra.determinant(
                [
                    [algebra.power(point, j) for j in range(degree + 1)]
                    for point in points
                ]
            )
            scalar = prod(factorial(j) for j in range(1, degree + 1))
            h_power = algebra.power(algebra.h, multiplicity)
            vandermonde_ok &= determinant == algebra.scale(h_power, scalar)
            normalized = algebra.scale(determinant, Fraction(1, scalar))
            norm_ok &= algebra.matrix(normalized).det() == (-delta) ** multiplicity
            for i, point in enumerate(points):
                for j in range(degree + 1):
                    value = algebra.one
                    for previous in points[:j]:
                        value = algebra.multiply(
                            value, algebra.subtract(point, previous)
                        )
                    value = algebra.scale(value, Fraction(1, factorial(j)))
                    newton_ok &= value == algebra.scale(
                        algebra.power(algebra.h, j), comb(i, j)
                    )
                    newton_ok &= all(entry.denominator == 1 for entry in value)
        if q != 1 or period == 1:
            continue
        powers = [algebra.power(gamma, i) for i in range(4)]
        points = [
            algebra.add(gamma, algebra.multiply(algebra.h, value)) for value in powers
        ]
        determinant = algebra.determinant(
            [[algebra.power(point, j) for j in range(4)] for point in points]
        )
        residual = algebra.one
        for i in range(4):
            for j in range(i + 1, 4):
                residual = algebra.multiply(
                    residual, algebra.subtract(powers[j], powers[i])
                )
        nonlinear_ok &= determinant == algebra.multiply(
            algebra.power(algebra.h, 6), residual
        )
        residual_norm = algebra.matrix(residual).det()
        nonlinear_ok &= (
            algebra.matrix(determinant).det() == (-delta) ** 6 * residual_norm
        )
        if label == 'attained minus':
            numerator = algebra.one
            for previous in points[:3]:
                numerator = algebra.multiply(
                    numerator, algebra.subtract(points[3], previous)
                )
            cubic_failure_ok &= tuple(int(value) % 3 for value in numerator) == (
                0,
                0,
                1,
                1,
                2,
                0,
                0,
            )
            divided = algebra.scale(numerator, Fraction(1, 6))
            cubic_failure_ok &= lcm(*(value.denominator for value in divided)) == 3
            cubic_failure_ok &= divided[2] == Fraction(23736545610213983096, 3)
            quadratic = algebra.multiply(
                algebra.subtract(points[2], points[0]),
                algebra.subtract(points[2], points[1]),
            )
            cubic_failure_ok &= all((value / 2).denominator == 1 for value in quadratic)
            normalized_norm = algebra.matrix(
                algebra.scale(determinant, Fraction(1, 12))
            ).det()
            norm_denominator_ok &= Fraction(normalized_norm).denominator == 3**5
            norm_factors = [algebra.matrix(gamma).det()]
            norm_factors += [
                algebra.matrix(
                    algebra.subtract(algebra.power(gamma, j), algebra.one)
                ).det()
                for j in (1, 2, 3)
            ]
            residual_norm_ok &= norm_factors == [395, 2704, 9474816, 4770118288]
            residual_norm_ok &= (
                residual_norm == 206100555594212144464087314735525758238720000
            )
            trace_failure_ok &= algebra.matrix(algebra.h).trace() == 21
            trace_failure_ok &= gcd(int(algebra.matrix(algebra.h).trace()), g) == 1
        if label == 'repeated trivial':
            zero_component_ok &= residual_norm == 0
    if seen_controls != {
        'noncoprime rational',
        'near-trivial rational',
        'attained minus',
        'trivial',
        'repeated trivial',
    }:
        raise ValueError(
            'A mandatory interpolation or failed-division control is absent.'
        )
    checker.check(
        'interpolation uses the complete carrier and every mandatory original pair',
        complete_ok,
    )
    checker.check(
        'affine grid points retain their actual original quotient class', same_class_ok
    )
    checker.check(
        'literal ring determinants equal the full Vandermonde products', vandermonde_ok
    )
    checker.check(
        'normalized affine grids retain exactly the full determinant power', norm_ok
    )
    checker.check(
        'affine Newton entries are globally integral at the displayed divisions',
        newton_ok,
    )
    checker.check(
        'nonlinear grid determinants retain the complete marked residual norm',
        nonlinear_ok,
    )
    checker.check(
        'degree three defeats the unqualified nonlinear factorial transfer',
        cubic_failure_ok,
    )
    checker.check(
        'normalizing the nonlinear total determinant still leaves a norm denominator',
        norm_denominator_ok,
    )
    checker.check(
        'the attained residual norms match the retained exact witness', residual_norm_ok
    )
    checker.check(
        'repeated trivial words retain their vanishing components', zero_component_ok
    )
    checker.check(
        'trace projection loses original-gcd divisibility at the integral control',
        trace_failure_ok,
    )

    scalar_ok = scalar_norm_ok = True
    algebra = BalancedAlgebra(3, 6)
    delta = 2**6 - 3**3
    for n in (1, 3, 5):
        for degree in range(1, 5):
            values = [comb(n + i, i) for i in range(degree + 1)]
            vandermonde = prod(
                values[j] - values[i]
                for i in range(degree + 1)
                for j in range(i + 1, degree + 1)
            )
            scalar = prod(factorial(j) for j in range(1, degree + 1))
            residual, remainder = divmod(vandermonde, scalar)
            scalar_ok &= remainder == 0 and residual > 0
            scalar_ok &= (
                residual
                == Matrix(
                    [[comb(value, j) for j in range(degree + 1)] for value in values]
                ).det()
            )
            scalar_ok &= residual <= (n + degree) ** (
                degree * (degree + 1) * (2 * degree + 1) // 6
            )
            if n == 1:
                scalar_ok &= residual == 1
            if (n, degree) == (3, 2):
                scalar_ok &= residual == 81
            multiplicity = degree * (degree + 1) // 2
            element = algebra.scale(algebra.power(algebra.h, multiplicity), residual)
            scalar_norm_ok &= (
                algebra.matrix(element).det() == (-delta) ** multiplicity * residual**3
            )
    checker.check(
        'integer scalar grids repair division with a positive residual factor',
        scalar_ok,
    )
    checker.check(
        'the repaired scalar norm keeps its full conductor and residual height',
        scalar_norm_ok,
    )


def check_auxiliary_points(checker: Checker) -> None:
    """Run the exact controls for both auxiliary-polynomial owner pages."""
    check_saturation(checker)
    check_coordinate_zeros(checker)
    check_interpolation_grids(checker)
