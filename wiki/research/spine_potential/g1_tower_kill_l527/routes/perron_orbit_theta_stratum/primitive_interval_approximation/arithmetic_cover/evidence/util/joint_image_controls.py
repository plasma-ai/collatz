"""Exact prescribed controls for integer quotients and pair transport.

Eight fixed binary words test equality with a saturated integer kernel,
not a modular nullspace. Pair changes include strict loss of a certificate,
unit determinants, actual affine prefix transport and a change of evaluation
point. Two fixed pairs test the degree-for-height correction. These checks
are finite controls, not a word search or a uniform arithmetic supplier.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from flint import fmpz_mat, fmpz_poly
from util.repair_controls import at, contact, height, homogeneous, representative

from tools import Checker


def coefficients(bits: list[int]) -> list[int]:
    """Exact coefficients of a prescribed binary word."""
    values = [1]
    for bit in bits:
        values.append(values[-1] << bit)
    return values


def contact_matrix(values: list[int], degree: int) -> fmpz_mat:
    """The normalized contact matrix, including its actual powers of two."""
    return fmpz_mat(
        [
            [
                values[degree + 1 + h - j] // values[degree + 1 - j]
                for j in range(degree + 1)
            ]
            for h in range(len(values) - degree - 1)
        ]
    )


def integer_kernel_rows(matrix: fmpz_mat) -> list[list[int]]:
    """Whole integer kernel from a checked unimodular transformation."""
    hermite, transform = matrix.transpose().hnf(transform=True)
    if hermite != transform * matrix.transpose() or abs(transform.det()) != 1:
        raise ArithmeticError('invalid unimodular kernel transformation')
    rows = [
        [int(transform[i, j]) for j in range(transform.ncols())]
        for i in range(transform.nrows())
        if all(hermite[i, j] == 0 for j in range(hermite.ncols()))
    ]
    if len(rows) != matrix.ncols() - matrix.rank():
        raise ArithmeticError('incorrect integer-kernel rank')
    return rows


def normalized_row(
    values: list[int], degree: int, vector: list[int]
) -> tuple[fmpz_poly, fmpz_poly]:
    """Convert a normalized integer vector to its polynomial contact row."""
    q = fmpz_poly(
        [
            values[degree + 1] // values[degree + 1 - j] * vector[j]
            for j in range(degree + 1)
        ]
    )
    product = q * fmpz_poly(values)
    return fmpz_poly([product[j] for j in range(degree + 1)]), q


def quotient_controls(checks: Checker) -> None:
    """Check the full zero-value lattice, its formula and its norm bounds."""
    den, x = 3**6, 2**7
    point, root = Fraction(x, den), fmpz_poly([-x, den])
    prescribed = (
        ([0] * 13, 8),
        ([1] * 13, 8),
        ([0, 1] * 7, 9),
        ([0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1], 7),
        ([0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1], 8),
        ([0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1], 7),
        ([0, 1, 0, 0, 1, 1, 1, 1, 0], 6),
        ([0, 1, 1], 2),
    )
    for case, (bits, degree) in enumerate(prescribed):
        values = coefficients(bits)
        lower = integer_kernel_rows(contact_matrix(values, degree - 1))
        higher = contact_matrix(values, degree)
        gamma = 1 << bits[degree]
        images = []
        good = True
        for vector in lower:
            extended = [*vector, 0]
            image = [
                den * (vector[i - 1] if i else 0)
                - x * (1 << bits[degree - i]) * extended[i]
                for i in range(degree + 1)
            ]
            p, q = normalized_row(values, degree, image)
            old_p, old_q = normalized_row(values, degree - 1, vector)
            norm, old_norm = max(map(abs, image)), max(map(abs, vector))
            good &= p == gamma * root * old_p and q == gamma * root * old_q
            good &= contact((p, q), fmpz_poly(values), len(values))
            good &= (den - 2 * x) * old_norm <= norm <= (den + 2 * x) * old_norm
            images.append(image)

        # Independently append both homogeneous value equations, then take
        # its saturated integer kernel. Equal HNFs certify equal lattices.
        equations = higher.tolist()
        p_values, q_values = [], []
        for j in range(degree + 1):
            unit = [0] * (degree + 1)
            unit[j] = 1
            p, q = normalized_row(values, degree, unit)
            p_values.append(homogeneous(p, point, degree))
            q_values.append(homogeneous(q, point, degree))
        equations += [p_values, q_values]
        full = integer_kernel_rows(fmpz_mat(equations))
        equal = fmpz_mat(images).hnf() == fmpz_mat(full).hnf() if images else not full
        checks.check(
            f'normalized root quotient case {case}: full integer image and height',
            good and equal,
        )


def outside(number: int) -> int:
    """Remove the 2- and 3-parts, including the harmless zero boundary."""
    number = abs(number)
    for prime in (2, 3):
        while number and number % prime == 0:
            number //= prime
    return number


def literal_certificate(
    left: tuple[fmpz_poly, fmpz_poly],
    right: tuple[fmpz_poly, fmpz_poly],
    point: Fraction,
) -> int:
    """Outside-prime derivative certificate of the literal polynomial rows."""
    if outside(point.numerator * point.denominator) != 1:
        raise ValueError('point must be a unit of Z[1/6]')
    p, q = left
    u, v = right
    determinant = p * v - u * q
    if at(determinant, point) != 0:
        raise ValueError('evaluations must be collinear')
    common = outside(gcd(at(q, point).numerator, at(v, point).numerator))
    if common == 0:
        raise ValueError('zero denominator-value vector')
    derivative = at(determinant.derivative(), point)
    return common // gcd(common, derivative.numerator)


def periodic_pair() -> tuple[
    tuple[fmpz_poly, fmpz_poly], tuple[fmpz_poly, fmpz_poly], fmpz_poly
]:
    """A prescribed binary-period pair with a simple evaluation root."""
    z = fmpz_poly([0, 1])
    root = 729 * z - 128
    p, q = 1 + z, 1 - 2 * z**2
    u0, v0 = 2 + 2 * z**2 + 4 * z**4 + 8 * z**6, 2 - 2 * z
    multiplier = 3 - 2 * z + z**3
    return (
        (p, q),
        (root * u0 + multiplier * p, root * v0 + multiplier * q),
        fmpz_poly([1 << (i // 2) for i in range(8)]),
    )


def substitute(
    row: tuple[fmpz_poly, fmpz_poly], numerator: int, denominator: int
) -> tuple[fmpz_poly, fmpz_poly]:
    """Substitute a rational multiple of z, clearing a common unit of Z[1/6]."""
    degree = max(polynomial.degree() for polynomial in row)
    result = [
        fmpz_poly(
            [
                polynomial[j] * numerator**j * denominator ** (degree - j)
                for j in range(degree + 1)
            ]
        )
        for polynomial in row
    ]
    return result[0], result[1]


def transport_controls(checks: Checker) -> None:
    """Check exact loss, invariance and the actual affine prefix formula."""
    left, right, _ = periodic_pair()
    p0, q0 = left
    u0, v0 = right
    p, q, u, v = -665 * p0, 729 * q0, -665 * u0, 729 * v0
    point, z = Fraction(128, 729), fmpz_poly([0, 1])
    original = literal_certificate((p, q), (u, v), point)
    transformations = (
        (1, z, 0, 1),
        (1 + z, z, 1, 1),
        (7, 0, 0, 1),
        (7, 0, 0, 7),
        (1, z, 1, 0),
        (3 * z + 2, 5 * z - 1, 2 * z, z + 1),
    )
    for case, entries in enumerate(transformations):
        aa, bb, cc, dd = (
            fmpz_poly(item) if isinstance(item, int) else item for item in entries
        )
        new_left, new_right = (
            (aa * p + bb * u, aa * q + bb * v),
            (
                cc * p + dd * u,
                cc * q + dd * v,
            ),
        )
        factor = at(aa * dd - bb * cc, point)
        result = literal_certificate(new_left, new_right, point)
        good = factor != 0 and original == 71239 and original % result == 0
        if outside(factor.numerator) == 1:
            good &= result == original
        if case == 3:
            good &= result == 10177 < original
        checks.check(f'polynomial pair change {case}: certificate monotonicity', good)

    for depth, bit in ((6, 0), (8, 1), (10, 0)):
        den = 3**depth
        alpha_numerator = 1 << (den.bit_length() - 3 + bit)
        toll_numerator = den - 2**depth
        new_left = (alpha_numerator * p - toll_numerator * q, den * q)
        new_right = (alpha_numerator * u - toll_numerator * v, den * v)
        old_value = at(p, point) / at(q, point)
        new_value = at(new_left[0], point) / at(new_left[1], point)
        checks.check(
            f'actual affine prefix depth {depth}: literal value and invariant divisor',
            new_value
            == Fraction(alpha_numerator, den) * old_value
            - Fraction(toll_numerator, den)
            and literal_certificate(new_left, new_right, point) == original,
        )

    for numerator, denominator in ((2, 3), (4, 3), (3, 2), (3, 4)):
        new_left = substitute((p, q), numerator, denominator)
        new_right = substitute((u, v), numerator, denominator)
        new_point = point * Fraction(denominator, numerator)
        checks.check(
            f'point change by {numerator}/{denominator}: invariant divisor',
            at(new_left[0], new_point) / at(new_left[1], new_point)
            == at(p, point) / at(q, point)
            and literal_certificate(new_left, new_right, new_point) == original,
        )
    root = 729 * z - 128
    checks.check(
        'literal numerator carries preserve the derivative certificate',
        literal_certificate((p + root * z, q), (u - 7 * root, v), point) == original,
    )
    repeated = (root * u + p, root * v + q)
    checks.check(
        'repeated determinant root has the empty derivative certificate',
        literal_certificate((p, q), repeated, point) == 1,
    )


def degree_tradeoff_controls(checks: Checker) -> None:
    """Check the two-multiplier construction on binary and conductor inputs."""
    z = fmpz_poly([0, 1])
    binary_left, binary_right, binary_prefix = periodic_pair()
    depth, period, order = 8, 12, 32
    den, x = 3**depth, 1 << ((3**depth).bit_length() - 3)
    root = den * z - x
    q = 1 - z**period
    p = q + z * root
    quotient, residue = divmod(z**order, q)
    conductor_right = (residue - z * root * quotient, residue)
    series = p * sum((z ** (j * period) for j in range(4)), fmpz_poly(0))
    conductor_prefix = fmpz_poly([series[j] for j in range(order)])
    cases = (
        ('binary period', 6, 128, 8, binary_left, binary_right, binary_prefix),
        (
            'nonbinary conductor',
            depth,
            x,
            order,
            (p, q),
            conductor_right,
            conductor_prefix,
        ),
    )
    for name, depth, x, order, left, right, prefix in cases:
        den, point = 3**depth, Fraction(x, 3**depth)
        root = den * z - x
        p, q = left
        u, v = right
        delta, beta = max(p.degree(), q.degree()), max(u.degree(), v.degree())
        qh, vh = homogeneous(q, point, delta), homogeneous(v, point, beta)
        common, t = gcd(qh, vh), beta - delta
        c1, c2 = height(p, q), height(u, v)
        literal = -(1 - Fraction(2**depth, den)) * at(p, point) / at(q, point)
        for extra_degree in (0, 1, 3, 8):
            aa = representative(qh // common, extra_degree, x, den)
            bb = representative(vh // common, extra_degree + t, x, den)
            new_p, remainder_p = divmod(aa * u - bb * p, root)
            new_q, remainder_q = divmod(aa * v - bb * q, root)
            bound = (
                4
                * (2 * extra_degree + t + 2)
                * (
                    c1
                    + c2
                    + c1
                    * c2
                    * Fraction(den) ** (delta - extra_degree - 1)
                    / (common * abs(literal))
                )
            )
            checks.check(
                f'{name} degree tradeoff r={extra_degree}: exact contact and price',
                remainder_p.is_zero()
                and remainder_q.is_zero()
                and max(new_p.degree(), new_q.degree()) <= beta + extra_degree - 1
                and contact((new_p, new_q), prefix, order)
                and root * (p * new_q - new_p * q) == aa * (p * v - u * q)
                and at(p * new_q - new_p * q, point) != 0
                and height(new_p, new_q) <= bound,
            )


def coefficient_index(rows: list[list[int]]) -> int:
    """Rank-two lattice index in its saturation, by its maximal minors."""
    left, right = rows
    result = 0
    for i in range(len(left)):
        for j in range(i + 1, len(left)):
            result = gcd(result, left[i] * right[j] - left[j] * right[i])
    return result


def saturate_pair(
    left: tuple[fmpz_poly, fmpz_poly], right: tuple[fmpz_poly, fmpz_poly]
) -> tuple[tuple[fmpz_poly, fmpz_poly], tuple[fmpz_poly, fmpz_poly], int]:
    """Exact rank-two saturation using bounded parallelogram replacements."""
    degree = max(p.degree() for row in (left, right) for p in row)
    rows = [
        [int(p[j]) for p in row for j in range(degree + 1)] for row in (left, right)
    ]
    ceiling = max(abs(c) for row in rows for c in row)
    initial_index = coefficient_index(rows)
    if initial_index == 0:
        raise ValueError('coefficient vectors are dependent')

    # Unimodular coordinate change sends the rational column span to two
    # coordinate axes. Inverse images of those axes form a saturation basis.
    matrix = fmpz_mat(rows).transpose()
    hermite, transform = matrix.hnf(transform=True)
    if hermite != transform * matrix or abs(transform.det()) != 1:
        raise ArithmeticError('invalid saturation coordinate change')
    positions = [
        i for i in range(hermite.nrows()) if any(hermite[i, j] for j in range(2))
    ]
    if len(positions) != 2:
        raise ArithmeticError('wrong rank in saturation coordinate change')
    inverse = transform.inv()
    fixed_basis = []
    for column in positions:
        vector = [Fraction(str(inverse[i, column])) for i in range(matrix.nrows())]
        if any(value.denominator != 1 for value in vector):
            raise ArithmeticError('unimodular inverse is not integral')
        fixed_basis.append([value.numerator for value in vector])
    if coefficient_index(fixed_basis) != 1:
        raise ArithmeticError('coordinate saturation basis is not primitive')

    i, j = next(
        (i, j)
        for i in range(len(rows[0]))
        for j in range(i + 1, len(rows[0]))
        if rows[0][i] * rows[1][j] != rows[0][j] * rows[1][i]
    )
    index, steps = initial_index, 0
    while index > 1:
        first, second = rows
        determinant = first[i] * second[j] - first[j] * second[i]
        coordinates = None
        for vector in fixed_basis:
            aa = Fraction(vector[i] * second[j] - vector[j] * second[i], determinant)
            bb = Fraction(first[i] * vector[j] - first[j] * vector[i], determinant)
            if any(
                aa * a + bb * b != c
                for a, b, c in zip(first, second, vector, strict=True)
            ):
                raise ArithmeticError('saturation basis left the rational span')
            if aa.denominator != 1 or bb.denominator != 1:
                coordinates = aa, bb
                break
        if coordinates is None:
            raise ArithmeticError('nontrivial index without a nontrivial coset')
        aa, bb = coordinates
        aa_shift, bb_shift = aa + Fraction(1, 2), bb + Fraction(1, 2)
        aa -= aa_shift.numerator // aa_shift.denominator
        bb -= bb_shift.numerator // bb_shift.denominator
        candidate = [aa * a + bb * b for a, b in zip(first, second, strict=True)]
        if any(value.denominator != 1 for value in candidate):
            raise ArithmeticError('centered coset point is not integral')
        vector = [value.numerator for value in candidate]
        if max(map(abs, vector)) > ceiling:
            raise ArithmeticError('saturation increased the coefficient height')
        rows[1 if bb else 0] = vector
        new_index = coefficient_index(rows)
        if not 0 < new_index <= index // 2:
            raise ArithmeticError('saturation index did not halve')
        index, steps = new_index, steps + 1
    if steps > initial_index.bit_length() - 1:
        raise ArithmeticError('incorrect saturation termination bound')
    result = [
        (fmpz_poly(row[: degree + 1]), fmpz_poly(row[degree + 1 :])) for row in rows
    ]
    return result[0], result[1], initial_index


def saturation_controls(checks: Checker) -> None:
    """Check a strict gain without individual content and an empty boundary."""
    left, right, prefix = periodic_pair()
    p, q = left
    u, v = right
    point = Fraction(128, 729)
    for case, (aa, bb, cc, dd) in enumerate(((7, 0, 0, 7), (1, 0, 1, 7), (7, 2, 3, 5))):
        old_left = (aa * p + bb * u, aa * q + bb * v)
        old_right = (cc * p + dd * u, cc * q + dd * v)
        new_left, new_right, index = saturate_pair(old_left, old_right)
        old_det = old_left[0] * old_right[1] - old_right[0] * old_left[1]
        new_det = new_left[0] * new_right[1] - new_right[0] * new_left[1]
        old_certificate = literal_certificate(
            (-665 * old_left[0], 729 * old_left[1]),
            (-665 * old_right[0], 729 * old_right[1]),
            point,
        )
        new_certificate = literal_certificate(
            (-665 * new_left[0], 729 * new_left[1]),
            (-665 * new_right[0], 729 * new_right[1]),
            point,
        )
        good = (
            index == abs(aa * dd - bb * cc)
            and height(*new_left, *new_right) <= height(*old_left, *old_right)
            and contact(new_left, prefix, 8)
            and contact(new_right, prefix, 8)
            and old_det in (index * new_det, -index * new_det)
            and new_certificate == 71239
            and new_certificate % old_certificate == 0
        )
        if case == 1:
            good &= old_certificate == 10177 and all(
                gcd(*(int(c) for p in row for c in p.coeffs())) == 1
                for row in (old_left, old_right)
            )
        checks.check(
            f'constant-span saturation case {case}: exact index, height and divisor',
            good,
        )

    z = fmpz_poly([0, 1])
    den, x, period, order = 3**8, 2**10, 12, 32
    root, point = den * z - x, Fraction(x, den)
    q = 1 - z**period
    p = q + z * root
    quotient, residue = divmod(z**order, q)
    right = (residue - z * root * quotient, residue)
    new_left, new_right, index = saturate_pair((p, q), right)
    f0 = den - 2**8
    checks.check(
        'constant-span saturation does not remove the nonbinary point conductor',
        index >= 1
        and height(*new_left, *new_right) <= height(p, q, *right)
        and literal_certificate(
            (-f0 * new_left[0], den * new_left[1]),
            (-f0 * new_right[0], den * new_right[1]),
            point,
        )
        == 1,
    )


def joint_image_controls(checks: Checker) -> None:
    """Run the complete fixed finite domain."""
    quotient_controls(checks)
    transport_controls(checks)
    degree_tradeoff_controls(checks)
    saturation_controls(checks)
