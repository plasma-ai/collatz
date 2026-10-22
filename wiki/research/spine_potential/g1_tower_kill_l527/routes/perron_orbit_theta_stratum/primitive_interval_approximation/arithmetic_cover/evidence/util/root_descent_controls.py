"""Prescribed exact controls for full image indices and priced root descent.

The binary inputs are explicit one-jump words, not a word census. The
nonbinary conductor is a separate price control. Every intermediate row
is checked for contact, degree, determinant multiplicity and height.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import gcd

from flint import fmpz_mat, fmpz_poly
from util.joint_image_controls import (
    contact_matrix,
    integer_kernel_rows,
    normalized_row,
)
from util.repair_controls import at, contact, height, homogeneous, representative

from tools import Checker

Row = tuple[fmpz_poly, fmpz_poly]


def degree(row: Row) -> int:
    """Maximum of the two polynomial degrees."""
    return max(polynomial.degree() for polynomial in row)


def determinant(left: Row, right: Row) -> fmpz_poly:
    """The ordered two-row determinant."""
    return left[0] * right[1] - right[0] * left[1]


def root_order(polynomial: fmpz_poly, root: fmpz_poly) -> int:
    """Exact linear-factor multiplicity, refusing the zero polynomial."""
    if not polynomial:
        raise ValueError('zero polynomial has no finite root multiplicity')
    count = 0
    while polynomial.degree() >= 1:
        quotient, remainder = divmod(polynomial, root)
        if remainder:
            break
        polynomial = quotient
        count += 1
    return count


def divide_row(row: Row, root: fmpz_poly) -> Row:
    """Integral division with a checked zero remainder in both coordinates."""
    left, left_remainder = divmod(row[0], root)
    right, right_remainder = divmod(row[1], root)
    if left_remainder or right_remainder:
        raise ArithmeticError('row is not integrally divisible by the root')
    return left, right


@dataclass(frozen=True)
class Step:
    """Exact mathematical data for one division, not a cached verdict."""

    before: tuple[Row, Row]
    after: tuple[Row, Row]
    factor: int
    price: Fraction
    multiplier: fmpz_poly | None
    coordinate: int


def descend(left: Row, right: Row, point: Fraction) -> tuple[Row, Row, list[Step]]:
    """Use centered graded relations until the evaluated determinant is nonzero."""
    den, x = point.denominator, point.numerator
    if not 0 < x < den or not determinant(left, right):
        raise ValueError('invalid point or dependent input')
    root = fmpz_poly([-x, den])
    limit = root_order(determinant(left, right), root)
    steps = []
    while at(determinant(left, right), point) == 0:
        if len(steps) >= limit:
            raise ArithmeticError('root descent did not terminate at its degree bound')
        if degree(left) > degree(right):
            left, right = right, left
        before = left, right
        if all(at(polynomial, point) == 0 for polynomial in left):
            left = divide_row(left, root)
            factor, price, multiplier, coordinate = 1, Fraction(1), None, -1
        elif all(at(polynomial, point) == 0 for polynomial in right):
            right = divide_row(right, root)
            factor, price, multiplier, coordinate = 1, Fraction(1), None, -1
        else:
            coordinate = 1 if at(left[1], point) else 0
            delta, beta = degree(left), degree(right)
            fh = homogeneous(left[coordinate], point, delta)
            gh = homogeneous(right[coordinate], point, beta)
            common = gcd(fh, gh)
            factor = fh // common
            multiplier = representative(gh // common, beta - delta, x, den)
            numerator = (
                factor * right[0] - multiplier * left[0],
                factor * right[1] - multiplier * left[1],
            )
            right = divide_row(numerator, root)
            relation_size = abs(factor) + sum(abs(int(c)) for c in multiplier.coeffs())
            price = max(Fraction(1), Fraction(relation_size, den - x))
        steps.append(Step(before, (left, right), factor, price, multiplier, coordinate))
    return left, right, steps


def check_descent(
    checks: Checker,
    label: str,
    left: Row,
    right: Row,
    prefix: fmpz_poly,
    order: int,
    point: Fraction,
    expected_steps: int,
) -> tuple[Row, Row, list[Step], Fraction]:
    """Check the whole path against polynomial identities and the original bounds."""
    final_left, final_right, steps = descend(left, right, point)
    root = fmpz_poly([-point.numerator, point.denominator])
    initial_height, initial_degree = (
        height(*left, *right),
        max(degree(left), degree(right)),
    )
    original = determinant(left, right)
    good = len(steps) == expected_steps == root_order(original, root)
    good &= all(contact(row, prefix, order) for row in (left, right))
    good &= (
        point.denominator**expected_steps
        <= 2 * (initial_degree + 1) * initial_height**2
    )
    product = Fraction(1)
    for step in steps:
        old = determinant(*step.before)
        new = determinant(*step.after)
        product *= step.price
        good &= new * root == step.factor * old and new != 0
        good &= root_order(new, root) + 1 == root_order(old, root)
        good &= sum(map(degree, step.after)) < sum(map(degree, step.before))
        good &= max(map(degree, step.after)) <= initial_degree
        good &= all(contact(row, prefix, order) for row in step.after)
        good &= height(*step.after[0], *step.after[1]) <= initial_height * product
        if step.multiplier is not None:
            v, w = step.before
            gap = degree(w) - degree(v)
            good &= step.multiplier.degree() <= gap
            good &= at(step.multiplier, point) * at(
                v[step.coordinate], point
            ) == step.factor * at(w[step.coordinate], point)
            bound = (
                abs(step.factor) * height(*w)
                + sum(abs(int(c)) for c in step.multiplier.coeffs()) * height(*v)
            ) / Fraction(point.denominator - point.numerator)
            good &= height(*step.after[1]) <= bound
            fh = homogeneous(v[step.coordinate], point, degree(v))
            gh = homogeneous(w[step.coordinate], point, degree(w))
            common = gcd(fh, gh)
            kappa = (abs(fh) + Fraction(abs(gh), point.denominator**gap)) / common
            error = Fraction(point.denominator, 2) * (
                gap + sum((point**j for j in range(1, gap + 1)), Fraction(0))
            )
            charge = abs(step.factor) + sum(
                abs(int(c)) for c in step.multiplier.coeffs()
            )
            good &= kappa <= charge <= kappa + error
            minimal_scale = abs(fh) // common
            good &= abs(step.factor) == minimal_scale
            if minimal_scale > 1:
                good &= Fraction((minimal_scale - 1) * gh, fh).denominator > 1
    good &= at(determinant(final_left, final_right), point) != 0
    checks.check(label, good)
    return final_left, final_right, steps, product


def one_jump(order: int, jump: int) -> tuple[Row, Row, fmpz_poly]:
    """An explicit binary contact basis with determinant -2 z**order."""
    if not 2 <= jump <= order // 2:
        raise ValueError('invalid one-jump parameters')
    z = fmpz_poly([0, 1])
    beta = order - jump
    p, q = 1 + z**jump, 1 - z
    u, remainder = divmod(1 + z**jump - 2 * z**beta, 1 - z)
    if remainder:
        raise ArithmeticError('one-jump quotient is not a polynomial')
    return (p, q), (u, 1 - 2 * z**beta), fmpz_poly([1] * jump + [2] * beta)


def full_image_controls(checks: Checker) -> None:
    """Compute true integer kernels and primitive literal images on fixed words."""
    z = fmpz_poly([0, 1])
    for order, jump, ell, depth in ((12, 5, 8, 6), (20, 8, 13, 8), (32, 14, 20, 12)):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        point = Fraction(x, den)
        left, right, prefix = one_jump(order, jump)
        values = [int(c) for c in prefix.coeffs()]
        basis = integer_kernel_rows(contact_matrix(values, ell))
        lower = integer_kernel_rows(contact_matrix(values, ell - 1))
        lifted = (
            tuple(2 * z ** (ell - jump) * f for f in left),
            tuple(2 * z ** (ell - (order - jump)) * f for f in right),
        )
        good = len(basis) == 2 * ell + 2 - order and len(lower) == 2 * ell - order
        good &= determinant(left, right) == -2 * z**order
        for row in lifted:
            normalizers = [
                values[ell + 1] // values[ell + 1 - j] for j in range(ell + 1)
            ]
            good &= all(int(row[1][j]) % normalizers[j] == 0 for j in range(ell + 1))
            vector = [int(row[1][j]) // normalizers[j] for j in range(ell + 1)]
            good &= normalized_row(values, ell, vector) == row
        images = [[homogeneous(f, point, ell) for f in row] for row in lifted]
        good &= int(fmpz_mat(images).det()) == -8 * x ** (2 * ell)
        all_rows = [normalized_row(values, ell, vector) for vector in basis]
        for bit in (0, 1):
            past_residue = -pow(2, -(x.bit_length() - 1 - depth + bit), den) % den
            numerator, denominator = 5 * past_residue - 7 * den, 5
            image_gcd = 0
            for p, q in all_rows:
                literal = denominator * (den - 2**depth) * homogeneous(
                    p, point, ell
                ) + numerator * den * homogeneous(q, point, ell)
                image_gcd = gcd(image_gcd, literal)
            good &= image_gcd % 3 != 0
            good &= all(
                gcd(image_gcd, 3**exponent) == 1 for exponent in (1, depth, 3 * depth)
            )
        checks.check(
            f'one-jump M={order}: full integer rank and exact 3-power index', good
        )


def repeated_controls(checks: Checker) -> None:
    """Repeated binary roots, a numerator pivot and D-x=1 are all exercised."""
    z = fmpz_poly([0, 1])
    for depth, order, jump, multiplicity in (
        (6, 24, 11, 1),
        (8, 40, 19, 3),
        (12, 64, 31, 5),
    ):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        point, root = Fraction(x, den), den * z - x
        left, right, prefix = one_jump(order, jump)
        for _ in range(multiplicity):
            left, right = (
                (left[0] + right[0], left[1] + right[1]),
                (left[0] + (1 + root) * right[0], left[1] + (1 + root) * right[1]),
            )
        _, _, steps, product = check_descent(
            checks,
            f'binary repeated root mu={multiplicity}: complete priced descent',
            left,
            right,
            prefix,
            order,
            point,
            multiplicity,
        )
        checks.check(
            f'binary mu={multiplicity}: all relation prices are one', product == 1
        )
        if multiplicity == 5:
            checks.check(
                'binary repeated-root path includes a common-row root',
                any(s.multiplier is None for s in steps),
            )

    point, root, order = Fraction(128, 729), 729 * z - 128, 6
    base, unit = (root - z**order, root), (fmpz_poly([1]), fmpz_poly([1]))
    left = (base[0] + root * unit[0], base[1] + root * unit[1])
    right = (base[0] + 2 * root * unit[0], base[1] + 2 * root * unit[1])
    _, _, steps, _ = check_descent(
        checks,
        'zero denominator values: numerator pivot retains contact',
        left,
        right,
        fmpz_poly([1]),
        order,
        point,
        1,
    )
    checks.check('the numerator pivot is actually used', steps[0].coordinate == 0)
    left, right, prefix = one_jump(8, 4)
    check_descent(
        checks, 'no determinant root: empty descent', left, right, prefix, 8, point, 0
    )
    root = 5 * z - 4
    check_descent(
        checks,
        'D-x=1: common-root division boundary',
        (root * left[0], root * left[1]),
        right,
        prefix,
        8,
        Fraction(4, 5),
        1,
    )
    signed_left = (left[0] + root * right[0], left[1] + root * right[1])
    signed_right = (
        -3 * left[0] + 2 * root * right[0],
        -3 * left[1] + 2 * root * right[1],
    )
    _, _, steps, product = check_descent(
        checks,
        'D-x=1 and degree gap zero: signed relation and nontrivial charge',
        signed_left,
        signed_right,
        prefix,
        8,
        Fraction(4, 5),
        1,
    )
    checks.check(
        'degree gap zero: the arithmetic charge bound is attained',
        steps[0].multiplier == -3 and steps[0].factor == 1 and product == 4,
    )


def degree_gap_controls(checks: Checker) -> None:
    """Large constant projective relations can have cheap polynomial replacements."""
    z = fmpz_poly([0, 1])
    for depth, half, shift in ((6, 12, 3), (8, 24, 6), (12, 40, 10)):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        point, root = Fraction(x, den), den * z - x
        base, left, prefix = one_jump(2 * half, half)
        right = (
            z**shift * left[0] + root * base[0],
            z**shift * left[1] + root * base[1],
        )
        final_left, final_right, steps, product = check_descent(
            checks,
            f'binary degree gap s={shift}: polynomial relation removes root',
            left,
            right,
            prefix,
            2 * half,
            point,
            1,
        )
        ratio = at(right[1], point) / at(left[1], point)
        checks.check(
            f'degree gap s={shift}: constant price is large but graded price is one',
            ratio == point**shift
            and ratio.denominator == den**shift
            and steps[0].multiplier == z**shift
            and steps[0].factor == 1
            and product == 1
            and final_left == left
            and final_right == base
            and max(degree(left), degree(right)) <= 5 * (2 * half) // 8,
        )


def higher_jet_controls(checks: Checker) -> None:
    """A higher determinant derivative alone is not a repeated-root divisor."""
    z, den, x, half = fmpz_poly([0, 1]), 729, 128, 4
    point, root = Fraction(x, den), den * z - x
    base, proper, prefix = one_jump(2 * half, half)
    literal = -Fraction(den - 64, den) * at(proper[0], point) / at(proper[1], point)
    for power in (1, 4, 9):
        common = 11**power
        left = (
            common * proper[0] + root * base[0],
            common * proper[1] + root * base[1],
        )
        right = (left[0] + root * proper[0], left[1] + root * proper[1])
        delta = determinant(left, right)
        jet = at(delta.derivative().derivative(), point) / 2
        values = [at(row[1], point) for row in (left, right)]
        vectors = [
            [int(poly[j]) for poly in row for j in range(half + 2)]
            for row in (left, right)
        ]
        minor_gcd = 0
        for i in range(len(vectors[0])):
            for j in range(i):
                minor_gcd = gcd(
                    minor_gcd,
                    vectors[0][i] * vectors[1][j] - vectors[1][i] * vectors[0][j],
                )
        checks.check(
            f'higher-jet counterexample, prime power {power}',
            root_order(delta, root) == 2
            and jet.numerator % 11 != 0
            and all(
                value.numerator % common == 0 and value.numerator % (11 * common) != 0
                for value in values
            )
            and literal.denominator % 11 != 0
            and minor_gcd % 11 != 0
            and (den * (den - 64)) % 11 != 0,
        )
        check_descent(
            checks,
            f'higher-jet counterexample {power}: two divisions remain valid',
            left,
            right,
            prefix,
            2 * half,
            point,
            2,
        )


def conductor_controls(checks: Checker) -> None:
    """A separate nonbinary family defeats a universal small graded price."""
    z = fmpz_poly([0, 1])
    for depth, period, order in ((6, 7, 20), (8, 12, 32), (12, 19, 52)):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        point, root = Fraction(x, den), den * z - x
        q = 1 - z**period
        p = q + z * root
        quotient, remainder = divmod(z**order, q)
        left, right = (p, q), (remainder - z * root * quotient, remainder)
        coefficients = []
        for n in range(order):
            coefficients.append(
                int(p[n])
                - sum(
                    int(q[j]) * coefficients[n - j]
                    for j in range(1, min(n, period) + 1)
                )
            )
        _, _, steps, product = check_descent(
            checks,
            f'nonbinary conductor p={period}: complete one-root price',
            left,
            right,
            fmpz_poly(coefficients),
            order,
            point,
            1,
        )
        checks.check(
            f'nonbinary p={period}: relation scale retains the conductor',
            coefficients[1] == -x
            and at(p, point) == at(q, point)
            and abs(steps[0].factor) == den**period - x**period
            and product >= Fraction(den**period - x**period, den - x),
        )


def content_division_controls(checks: Checker) -> None:
    """Divisible evaluated coordinates need not have a divided integer preimage."""
    values = [1]
    for bit in (0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1):
        values.append(values[-1] << bit)
    point = Fraction(128, 729)
    vector = [8, 2, -4, -3, 1, 2, 2, -8]
    row = normalized_row(values, 7, vector)
    matrix = contact_matrix(values, 7)
    weights = (0, 1, 1, 1, 1, 4)
    functional = []
    for j in range(8):
        unit = [0] * 8
        unit[j] = 1
        functional.append(homogeneous(normalized_row(values, 7, unit)[0], point, 7))
    pair = [homogeneous(f, point, 7) for f in row]
    checks.check(
        'binary evaluated-content division: a degree-seven integer preimage is impossible',
        contact(row, fmpz_poly(values), 14)
        and row
        == (
            fmpz_poly([8, 12, 4, -8, 0, 24, 60, -4]),
            fmpz_poly([8, 4, -8, -12, 8, 16, 16, -64]),
        )
        and [value % 5 for value in functional] == [2, 1, 0, 3, 0, 3, 4, 1]
        and all(8 % (values[8] // values[8 - j]) == 0 for j in range(8))
        and all(
            (functional[j] - sum(weights[i] * int(matrix[i, j]) for i in range(6))) % 5
            == 0
            for j in range(8)
        )
        and all(value % 25 == 20 for value in pair),
    )

    def lattice_rows(rows: list[list[int]]) -> list[list[int]]:
        return [row for row in fmpz_mat(rows).hnf().tolist() if any(row)]

    good = True
    for ell, expected_index in ((7, 5 * 2**106), (8, 2**102)):
        basis = integer_kernel_rows(contact_matrix(values, ell))
        image = [
            [homogeneous(f, point, ell) for f in normalized_row(values, ell, vector)]
            for vector in basis
        ]
        minors = 0
        for i in range(len(image)):
            for j in range(i):
                minors = gcd(
                    minors, image[i][0] * image[j][1] - image[i][1] * image[j][0]
                )
        target = [729 ** (ell - 7) * (value // 5) for value in pair]
        member = lattice_rows(image) == lattice_rows([*image, target])
        good &= minors == expected_index and member == (ell == 8)
    checks.check(
        'binary content division: one extra degree restores this preimage', good
    )


def root_descent_controls(checks: Checker) -> None:
    """Run all prescribed index, descent and failed-shortcut controls."""
    full_image_controls(checks)
    repeated_controls(checks)
    degree_gap_controls(checks)
    higher_jet_controls(checks)
    conductor_controls(checks)
    content_division_controls(checks)
