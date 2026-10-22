"""Exact finite controls for value-discounted evaluation repair.

The representative tests cover signed integer inputs at fixed small
denominator degrees. Polynomial tests include a binary period, a nonbinary
rational-point conductor, and a double root whose second correction costs
more than the first. Integer-kernel controls retain prescribed witnesses;
they do not renew a word census or establish a uniform row supplier.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from flint import fmpz_mat, fmpz_poly

from tools import Checker


def at(polynomial: fmpz_poly, point: Fraction) -> Fraction:
    """Evaluate using exact rational arithmetic."""
    result = Fraction(0)
    for coefficient in reversed(polynomial.coeffs()):
        result = result * point + int(coefficient)
    return result


def height(*polynomials: fmpz_poly) -> int:
    """Maximum absolute coefficient, with zero height for a zero row."""
    return max((abs(int(c)) for p in polynomials for c in p.coeffs()), default=0)


def homogeneous(polynomial: fmpz_poly, point: Fraction, degree: int) -> int:
    """Clear exactly the declared homogeneous denominator."""
    value = at(polynomial, point) * point.denominator**degree
    if value.denominator != 1:
        raise ValueError('degree does not clear the denominator')
    return value.numerator


def representative(numerator: int, degree: int, x: int, den: int) -> fmpz_poly:
    """Centered integer representative of numerator/den**degree at x/den."""
    coefficients = [0] * (degree + 1)
    remaining = numerator
    for index in range(degree, 0, -1):
        residue = remaining * pow(pow(x, index, den), -1, den) % den
        if residue > den // 2:
            residue -= den
        coefficients[index] = residue
        difference = remaining - residue * x**index
        if difference % den:
            raise ArithmeticError('nonintegral representative carry')
        remaining = difference // den
    coefficients[0] = remaining
    return fmpz_poly(coefficients)


def correction(
    left: tuple[fmpz_poly, fmpz_poly],
    right: tuple[fmpz_poly, fmpz_poly],
    x: int,
    den: int,
    common_divisor: int | None = None,
) -> tuple[tuple[fmpz_poly, fmpz_poly], fmpz_poly, int, int]:
    """Remove one root, using the full gcd or a supplied common divisor."""
    p, q = left
    u, v = right
    delta, beta = max(p.degree(), q.degree()), max(u.degree(), v.degree())
    if delta > beta:
        raise ValueError('degrees are not ordered')
    point = Fraction(x, den)
    qh, vh = homogeneous(q, point, delta), homogeneous(v, point, beta)
    if qh == 0 or at(p * v - u * q, point) != 0:
        raise ValueError('invalid collinear input')
    common = gcd(qh, vh) if common_divisor is None else common_divisor
    if common <= 0 or qh % common or vh % common:
        raise ValueError('not a positive common divisor')
    scale = qh // common
    multiplier = representative(vh // common, beta - delta, x, den)
    root = fmpz_poly([-x, den])
    new_p, rem_p = divmod(scale * u - multiplier * p, root)
    new_q, rem_q = divmod(scale * v - multiplier * q, root)
    if not rem_p.is_zero() or not rem_q.is_zero():
        raise ArithmeticError('correction is not integral polynomial division')
    return (new_p, new_q), multiplier, scale, common


def representative_controls(checks: Checker) -> None:
    """Check both signs, zero, degree zero, large values and small values."""
    for depth in (6, 8):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        point = Fraction(x, den)
        for degree in (0, 1, 2, 5, 12):
            scale = den**degree
            inputs = (0, 1, -1, scale - 1, 1 - scale, 1000 * scale + 17)
            good = True
            for numerator in inputs:
                polynomial = representative(numerator, degree, x, den)
                value = Fraction(numerator, scale)
                good &= polynomial.degree() <= degree and at(polynomial, point) == value
                good &= height(polynomial) <= abs(value) + Fraction(den, 2)
                good &= all(abs(int(c)) <= den // 2 for c in polynomial.coeffs()[1:])
            checks.check(f'centered representatives d={depth}, t={degree}', good)


def contact(
    polynomials: tuple[fmpz_poly, fmpz_poly], prefix: fmpz_poly, order: int
) -> bool:
    """Literal formal contact with the declared finite prefix."""
    p, q = polynomials
    residual = q * prefix - p
    return all(residual[index] == 0 for index in range(order))


def denominator_divisor(
    left: tuple[fmpz_poly, fmpz_poly],
    right: tuple[fmpz_poly, fmpz_poly],
    order: int,
    depth: int,
    x: int,
    den: int,
) -> tuple[int, int]:
    """Exact model-denominator divisor; a repeated root gives divisor one."""
    p, q = left
    u, v = right
    delta, beta = max(p.degree(), q.degree()), max(u.degree(), v.degree())
    point = Fraction(x, den)
    z = fmpz_poly([0, 1])
    residual, remainder = divmod(p * v - u * q, z**order * (den * z - x))
    if not remainder.is_zero():
        raise ValueError('missing contact or evaluation root')
    slack = delta + beta - order - 1
    sh = homogeneous(residual, point, slack)
    common = gcd(homogeneous(q, point, delta), homogeneous(v, point, beta))
    if common == 0:
        raise ValueError('zero evaluated denominator pair')
    # Only a residue is needed; do not build the full power x**(order+1).
    residue = (den - 2**depth) * pow(x, order + 1, common) * (sh % common) % common
    return common // gcd(common, residue), sh


def repair_controls(checks: Checker) -> None:
    """Check exact contact, determinant, divisor and value-dependent prices."""
    z = fmpz_poly([0, 1])
    for depth in (6, 8):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        point = Fraction(x, den)
        root = den * z - x
        order = 8
        prefix = fmpz_poly([1 << (i // 2) for i in range(order)])
        p, q = 1 + z, 1 - 2 * z**2
        u0, v0 = 2 + 2 * z**2 + 4 * z**4 + 8 * z**6, 2 - 2 * z
        multiplier0 = 3 - 2 * z + z**3
        u, v = root * u0 + multiplier0 * p, root * v0 + multiplier0 * q
        repaired, multiplier, scale, common = correction((p, q), (u, v), x, den)
        new_p, new_q = repaired
        checks.check(
            f'binary period correction d={depth}: contact and one-root removal',
            contact((p, q), prefix, order)
            and contact((u, v), prefix, order)
            and contact(repaired, prefix, order)
            and p * v - u * q == 16 * z**order * root
            and p * new_q - new_p * q == 16 * z**order
            and repaired == (u0, v0)
            and multiplier == multiplier0
            and scale == 1,
        )
        checks.check(
            f'binary period correction d={depth}: exact common divisor',
            common == den**2 - 2 * x**2 and gcd(common, 6) == 1,
        )
        scaled_left, scaled_right = (9 * p, 9 * q), (9 * u, 9 * v)
        scaled, _, scale3, common3 = correction(scaled_left, scaled_right, x, den, 9)
        checks.check(
            f'binary period correction d={depth}: the 3-part alone is a valid divisor',
            contact(scaled, prefix, order)
            and common3 == 9
            and scale3 == common
            and (9 * p) * scaled[1] - scaled[0] * (9 * q)
            == scale3 * 81 * 16 * z**order,
        )

        divisor, residual_value = denominator_divisor(
            (p, q), (u, v), order, depth, x, den
        )
        literal = -(1 - Fraction(2**depth, den)) * at(p, point) / at(q, point)
        scaled_divisor, scaled_residual = denominator_divisor(
            scaled_left, scaled_right, order, depth, x, den
        )
        checks.check(
            f'binary period d={depth}: exact reduced-denominator divisor',
            divisor == literal.denominator > den
            and residual_value == 16
            and scaled_divisor == divisor
            and scaled_residual == 81 * 16,
        )

        proper_multiplier = 3 - 2 * z + z**7
        proper_u = root * u0 + proper_multiplier * p
        proper_v = root * v0 + proper_multiplier * q
        proper_divisor, _ = denominator_divisor(
            (p, q), (proper_u, proper_v), order, depth, x, den
        )
        changed_left = (p + root * z, q)
        changed_right = (proper_u + root, proper_v)
        changed_divisor, changed_sh = denominator_divisor(
            changed_left, changed_right, 0, depth, x, den
        )
        checks.check(
            f'binary period d={depth}: fixed-degree numerator-carry invariance',
            max(p.degree(), q.degree()) == max(t.degree() for t in changed_left)
            and max(proper_u.degree(), proper_v.degree())
            == max(t.degree() for t in changed_right)
            and changed_sh != 0
            and changed_divisor == proper_divisor == divisor,
        )
        previous_left = (q + 2 * z * p, q)
        previous_right = (proper_v + 2 * z * proper_u, proper_v)
        previous_prefix = fmpz_poly([1] + [2 * int(c) for c in prefix.coeffs()])
        previous_divisor, previous_sh = denominator_divisor(
            previous_left, previous_right, order + 1, depth, x, den
        )
        checks.check(
            f'binary period d={depth}: proper backward divisor invariance',
            p.degree() < q.degree()
            and proper_u.degree() < proper_v.degree()
            and previous_left[0].degree() < previous_left[1].degree()
            and previous_right[0].degree() < previous_right[1].degree()
            and contact(previous_left, previous_prefix, order + 1)
            and contact(previous_right, previous_prefix, order + 1)
            and previous_sh != 0
            and previous_divisor == proper_divisor
            and gcd(common, 6) == 1,
        )

    # A large, balanced 3-unit model tests the real-value discount.
    # It is an algebraic input with no binary contact claim.
    den, x, delta = 3**6, 2**7, 5
    point = Fraction(x, den)
    root = den * z - x
    p = representative(den * (den ** (delta - 1) - 2), delta, x, den)
    q = representative(1, delta, x, den)
    multiplier0 = 1 + z**2
    u, v = multiplier0 * p, multiplier0 * q + root
    repaired, _, _, common = correction((p, q), (u, v), x, den)
    literal = -(1 - Fraction(2**6, den)) * at(p, point) / at(q, point)
    beta, c1, c2 = max(u.degree(), v.degree()), height(p, q), height(u, v)
    bound = (
        2
        * (beta - delta + 2)
        * c1
        * (1 + Fraction(c2 * den ** (delta - 1), common) / abs(literal))
    )
    checks.check(
        'large balanced 3-unit model: value discount and exact repair',
        max(p.degree(), q.degree()) == delta
        and literal.denominator == 1
        and literal.numerator % 3 != 0
        and abs(literal) > den ** (delta - 1)
        and common == 1
        and repaired == (fmpz_poly(0), fmpz_poly(1))
        and height(*repaired) <= bound < 100 * c1 * c2,
    )

    # This is a nonbinary input: its first Taylor coefficient is -x.
    # It tests the price, not the actual-word supplier.
    depth, period, order = 8, 12, 32
    den = 3**depth
    x = 1 << (den.bit_length() - 3)
    point = Fraction(x, den)
    root = den * z - x
    q = 1 - z**period
    p = q + z * root
    quotient, residue = divmod(z**order, q)
    u, v = residue - z * root * quotient, residue
    prefix = fmpz_poly(
        [
            int((p * sum((z ** (j * period) for j in range(4)), fmpz_poly(0)))[i])
            for i in range(order)
        ]
    )
    repaired, multiplier, scale, common = correction((p, q), (u, v), x, den)
    new_p, new_q = repaired
    delta, beta = max(p.degree(), q.degree()), max(u.degree(), v.degree())
    c1, c2 = height(p, q), height(u, v)
    literal = -(1 - Fraction(2**depth, den)) * at(p, point) / at(q, point)
    bound = (
        2
        * (beta - delta + 2)
        * c1
        * (1 + Fraction(c2 * den ** (delta - 1), common) / abs(literal))
    )
    checks.check(
        'nonbinary conductor: simple root, exact correction and literal separation',
        int(prefix[1]) == -x
        and contact((p, q), prefix, order)
        and contact((u, v), prefix, order)
        and contact(repaired, prefix, order)
        and common == 1
        and scale == den**period - x**period
        and p * v - u * q == z ** (order + 1) * root
        and p * new_q - new_p * q == scale * z ** (order + 1)
        and at(p * new_q - new_p * q, point) != 0
        and at(multiplier, point) == scale * at(v, point) / at(q, point),
    )
    checks.check(
        'nonbinary conductor: value-dependent coefficient bound charges the cost',
        height(new_p, new_q) <= bound and height(new_p, new_q) > c1 * c2,
    )
    checks.check(
        'literal comparison is valid for either sign',
        -(1 - Fraction(2**depth, den)) * at(-p, point) / at(q, point) == -literal
        and height(-new_p, new_q) <= bound,
    )
    doubled = (root * u + p, root * v + q)
    first, _, _, _ = correction((p, q), doubled, x, den)
    second, _, _, _ = correction((p, q), first, x, den)
    checks.check(
        'a double root remains collinear after one correction and charges a second',
        p * doubled[1] - doubled[0] * q == z ** (order + 1) * root**2
        and first == (u, v)
        and at(p * first[1] - first[0] * q, point) == 0
        and second == repaired
        and height(*second) > height(*first),
    )

    divisor, residual_value = denominator_divisor((p, q), (u, v), order, depth, x, den)
    doubled_divisor, doubled_residual = denominator_divisor(
        (p, q), doubled, order, depth, x, den
    )
    checks.check(
        'denominator certificate: simple empty case and repeated-root boundary',
        divisor == 1
        and residual_value == x
        and doubled_divisor == 1
        and doubled_residual == 0,
    )
    doubled_degree = max(doubled[0].degree(), doubled[1].degree())
    split_order = doubled_degree - 1
    split = (doubled[0] + root * z**split_order, doubled[1])
    split_divisor, split_residual = denominator_divisor(
        (p, q), split, split_order, depth, x, den
    )
    checks.check(
        'numerator-only split: a simple root still has an empty denominator certificate',
        contact(split, prefix, split_order)
        and split_residual != 0
        and split_divisor == 1
        and at(p * split[1] - split[0] * q, point) == 0,
    )


def integer_kernel(values: list[int], degree: int) -> fmpz_mat:
    """Saturated integer kernel with checked unimodular HNF transform."""
    matrix = fmpz_mat(
        [
            [values[i - j] for j in range(degree + 1)]
            for i in range(degree + 1, len(values))
        ]
    )
    hermite, transform = matrix.transpose().hnf(transform=True)
    if hermite != transform * matrix.transpose() or abs(transform.det()) != 1:
        raise ArithmeticError('invalid HNF transformation')
    rows = [
        [int(transform[i, j]) for j in range(transform.ncols())]
        for i in range(transform.nrows())
        if all(hermite[i, j] == 0 for j in range(hermite.ncols()))
    ]
    if len(rows) != degree + 1 - matrix.rank():
        raise ArithmeticError('wrong saturated kernel rank')
    return fmpz_mat(rows).hnf()


def coefficient_controls(checks: Checker) -> None:
    """Retain exact initial-image and all-leading-position counterexamples."""
    z = fmpz_poly([0, 1])
    for size in (11, 16, 24, 32):
        degree = 5 * size // 8
        ramp = size - degree - 3
        bits = [0, 0] + [1] * ramp + [0] * (degree - 1) + [1]
        values = [1]
        for bit in bits:
            values.append(values[-1] << bit)
        kernel = integer_kernel(values, degree)
        image = gcd(*(int(kernel[i, 0]) for i in range(kernel.nrows())))
        coefficients = [0] * (degree + 1)
        coefficients[0] = 2 ** (ramp - 1)
        coefficients[1] = 1 - coefficients[0]
        coefficients[degree - ramp] = -1
        coefficients[degree - 1] = coefficients[0]
        coefficients[degree] = -(2**ramp)
        q = fmpz_poly(coefficients)
        prefix = fmpz_poly(values)
        p = fmpz_poly([int((q * prefix)[i]) for i in range(degree + 1)])
        sparse_q = z - z**2
        sparse_p = z * (
            1 + sum((2 ** (j - 3) * z**j for j in range(3, ramp + 3)), fmpz_poly(0))
        )
        checks.check(
            f'initial image M={size}: exact power of two and a later-leading escape',
            len(values) == size
            and image == 2 ** (ramp - 1)
            and contact((p, q), prefix, size)
            and sparse_p.degree() <= degree
            and contact((sparse_p, sparse_q), prefix, size),
        )

    bits = (0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1)
    values = [1]
    for bit in bits:
        values.append(values[-1] << bit)
    kernel = integer_kernel(values, 7)
    expected = fmpz_mat([[2, 1, -2, -3, 2, 4, 4, -16], [0, 4, -1, -7, -2, 8, 12, -16]])
    checks.check(
        'contact fourteen degree seven: every possible first coefficient is even',
        kernel == expected,
    )


def all_repair_controls(checks: Checker) -> None:
    """Run all declared exact finite controls."""
    representative_controls(checks)
    repair_controls(checks)
    coefficient_controls(checks)
