"""Exact finite controls for structured denominator arguments.

The count controls cover all binary words only in the two small displayed
domains. They check the affine continuation bound, including shifted rows,
and pin a degree-seven contact space with no two-term denominator.
The polynomial controls distinguish within-band cancellation from a
cross-band cancellation outside the small-height hypothesis.
None of these checks proves the unbounded approximation theorem.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from math import comb

from flint import fmpz_poly

from tools import Checker


def echelon(rows: list[list[int]], columns: int) -> tuple[int, bool]:
    """Return coefficient rank and exact consistency of an augmented system."""
    matrix = [[Fraction(value) for value in row] for row in rows]
    pivot = 0
    for column in range(columns):
        selected = next(
            (index for index in range(pivot, len(matrix)) if matrix[index][column]),
            None,
        )
        if selected is None:
            continue
        matrix[pivot], matrix[selected] = matrix[selected], matrix[pivot]
        leading = matrix[pivot][column]
        matrix[pivot] = [value / leading for value in matrix[pivot]]
        for index in range(len(matrix)):
            if index != pivot and matrix[index][column]:
                scale = matrix[index][column]
                matrix[index] = [
                    left - scale * right
                    for left, right in zip(matrix[index], matrix[pivot], strict=True)
                ]
        pivot += 1
    consistent = all(any(row[:columns]) or row[-1] == 0 for row in matrix)
    return pivot, consistent


def coefficients(bits: tuple[int, ...]) -> list[int]:
    """Dyadic coefficients with c_0=1, in increasing exponent order."""
    result = [1]
    for bit in bits:
        result.append(result[-1] << bit)
    return result


def fits(values: list[int], degree: int, support: tuple[int, ...]) -> bool:
    """A contact row exists with its least supported coefficient normalized to 1."""
    rows = [
        [values[index - exponent] for exponent in support[1:]]
        + [-values[index - support[0]]]
        for index in range(degree + 1, len(values))
    ]
    return echelon(rows, len(support) - 1)[1]


def word_count(size: int, degree: int, sparse: int) -> int:
    """Exhaust only the explicitly small finite domain named by a caller."""
    supports = [
        support
        for count in range(1, sparse + 1)
        for support in combinations(range(degree + 1), count)
    ]
    total = 0
    for bits in product((0, 1), repeat=size - 1):
        values = coefficients(bits)
        total += any(fits(values, degree, support) for support in supports)
    return total


def upper_bound(degree: int, sparse: int) -> int:
    """Integer form of the bound, also valid when degree is zero."""
    return sum(
        (1 << (degree + count - 1)) * comb(degree + 1, count)
        for count in range(1, sparse + 1)
    )


def count_controls(checks: Checker) -> None:
    """Pin exact counts, strict and attained continuation bounds, and shifts."""
    for size, degree, sparse, expected in ((10, 3, 2, 56), (12, 4, 3, 172)):
        actual = word_count(size, degree, sparse)
        checks.check(
            f'sparse contact ({size},{degree},{sparse}): exact count and nontrivial bound',
            actual == expected <= upper_bound(degree, sparse) < (1 << (size - 1)),
        )
    checks.check('sparse contact M=1 boundary', word_count(1, 0, 1) == 1)
    checks.check('sparse contact constant-row rejection', word_count(2, 0, 1) == 0)

    for degree, support, suffix, expected in (
        (3, (0, 1, 2), 4, 3),
        (4, (0, 1, 3), 4, 4),
        (3, (0, 2), 4, 2),
    ):
        maximum = max(
            sum(
                fits(coefficients(prefix + tail), degree, support)
                for tail in product((0, 1), repeat=suffix)
            )
            for prefix in product((0, 1), repeat=degree)
        )
        checks.check(
            f'fixed-support continuation {degree},{support}: maximum {expected}',
            maximum == expected <= 1 << (len(support) - 1),
        )

    shifted = coefficients((0, 0, 0, 1, 0))
    checks.check(
        'least exponent two changes the contact obligation',
        fits(shifted, 3, (2, 3)) and not fits(shifted, 3, (0, 1)),
    )

    # The eight length-three windows starting at bit 1 are all distinct.
    bits = (0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0)
    values = coefficients(bits)
    rows = [[values[index - j] for j in range(8)] + [0] for index in range(8, 12)]
    checks.check(
        'degree-seven contact space exists but has no two-term denominator',
        echelon(rows, 8)[0] == 4
        and all(
            not fits(values, 7, support)
            for count in (1, 2)
            for support in combinations(range(8), count)
        ),
    )


def at(polynomial: fmpz_poly, point: Fraction) -> Fraction:
    """Evaluate an integer polynomial in exact rationals."""
    value = Fraction(0)
    for coefficient in reversed(polynomial.coeffs()):
        value = value * point + int(coefficient)
    return value


def band_controls(checks: Checker) -> None:
    """Check common-root extraction and a cancellation beyond its height scope."""
    den, x = 3**6, 2**7
    point = Fraction(x, den)
    z = fmpz_poly([0, 1])
    root = den * z - x
    left = root**2 * (1 - 2 * z)
    right = root**2 * (3 + z)
    original = left + z**12 * right
    quotient, remainder = divmod(original, root**2)
    checks.check(
        'common evaluation root is extracted independently in both bands',
        at(left, point) == at(right, point) == at(original, point) == 0
        and remainder.is_zero()
        and quotient == (1 - 2 * z) + z**12 * (3 + z)
        and at(quotient, point) != 0,
    )
    checks.check(
        'common-root coefficient price',
        max(abs(int(c)) for c in quotient.coeffs()) * (den - x) ** 2
        <= max(abs(int(c)) for c in original.coeffs()),
    )

    # Two singleton bands can cancel if their coefficients already cost D^12.
    outside_height_scope = den**12 * z**12 - x**12
    dense_quotient, remainder = divmod(outside_height_scope, root)
    checks.check(
        'large coefficient height permits cross-band cancellation',
        at(outside_height_scope, point) == 0
        and remainder.is_zero()
        and len([c for c in dense_quotient.coeffs() if c]) == 12
        and Fraction(den**12) * point**12 == x**12,
    )


def denominator_controls(checks: Checker) -> None:
    """Run the full declared finite control set."""
    count_controls(checks)
    band_controls(checks)
