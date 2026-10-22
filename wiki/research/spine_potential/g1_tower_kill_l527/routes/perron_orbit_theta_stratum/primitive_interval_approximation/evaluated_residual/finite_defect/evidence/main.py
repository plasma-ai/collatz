"""Exact fixed controls for finite binary defects, L762 and L763.

Reconstruct one unique proper row, check its nonzero modular root and
actual evaluated gcd, and check one explicit smaller row. The periodic
recentring controls use three specified periods and boundary defect
positions. Default and --quick are identical. No files or caches are read
or written, and no word census is performed.
"""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from math import gcd

from flint import ctx, fmpz, fmpz_mat, fmpz_mod_poly_ctx, fmpz_poly

from tools import Checker, evidence_parser


def coefficients(bits: list[int]) -> list[int]:
    """Return the normalized coefficient prefix defined by the given choices."""
    values = [1]
    for bit in bits:
        if bit not in (0, 1):
            raise ValueError('binary choice required')
        values.append(values[-1] << bit)
    return values


def homogeneous(poly: fmpz_poly, numerator: int, denominator: int) -> fmpz:
    """Evaluate homogeneously at the polynomial's actual degree."""
    value, power = fmpz(0), fmpz(1)
    for coefficient in reversed(poly.coeffs()):
        value = value * numerator + coefficient * power
        power *= denominator
    return value


def strip_six(value: int) -> int:
    """Remove all factors of 2 and 3 from a nonzero integer."""
    value = abs(value)
    if not value:
        raise ValueError('nonzero integer required')
    for prime in (2, 3):
        while value % prime == 0:
            value //= prime
    return value


def evaluate(poly: fmpz_poly, point: Fraction) -> Fraction:
    """Evaluate by exact rational Horner arithmetic."""
    value = Fraction(0)
    for coefficient in reversed(poly.coeffs()):
        value = value * point + int(coefficient)
    return value


def eta(den: fmpz_poly, count: int, point: Fraction) -> Fraction:
    """Compute the relative real-error ratio."""
    weight = sum(
        (Fraction(abs(int(value)), 1 << j) for j, value in enumerate(den.coeffs())),
        Fraction(0),
    )
    return abs(evaluate(den, point)) * (1 - 2 * point) / (weight * (2 * point) ** count)


def proper_control(checks: Checker) -> None:
    """Construct the unique proper row for the specified 64-term prefix."""
    bits = [int(i % 24 < 11) for i in range(63)]
    bits[32] = 0
    values = coefficients(bits)
    matrix = fmpz_mat([[values[k - j] for j in range(33)] for k in range(32, 64)])
    kernel, nullity = matrix.nullspace()
    if not checks.check(
        'proper: rank 32 and nullity one', matrix.rank() == 32 and nullity == 1
    ):
        return
    den = [int(kernel[j, 0]) for j in range(33)]
    num = [sum(den[j] * values[k - j] for j in range(k + 1)) for k in range(32)]
    content = reduce(gcd, num + den)
    if den[0] < 0:
        content = -content
    p, q = (fmpz_poly([value // content for value in poly]) for poly in (num, den))
    height = max(abs(int(value)) for poly in (p, q) for value in poly.coeffs())
    residual = q * fmpz_poly(values) - p
    checks.check(
        'proper: degrees and primitive normalization',
        p.degree() == 31
        and q.degree() == 32
        and gcd(int(p.content()), int(q.content())) == 1
        and q[0] > 0,
    )
    checks.check('proper: coefficient height', 1 << 116 < height < 1 << 117)
    checks.check('proper: order-64 contact', not any(residual[i] for i in range(64)))
    original = coefficients([int(i % 24 < 11) for i in range(63)])
    unaltered_residual = q * fmpz_poly(original) - p
    checks.check(
        'proper: restoring the changed bit breaks contact',
        any(unaltered_residual[i] for i in range(64)),
    )

    ring = fmpz_mod_poly_ctx(17)
    checks.check(
        'proper: nonzero modular gcd',
        ring(p.coeffs()).gcd(ring(q.coeffs())) == ring([5, 1]) and q[0] % 17 == 4,
    )
    resultant = int(p.resultant(q))
    checks.check(
        'proper: resultant has exact 17-adic valuation one',
        resultant != 0 and resultant % 17 == 0 and resultant % (17 * 17) != 0,
    )
    depth, exponent = 21, 31
    modulus, numerator = 3**depth, 1 << exponent
    checks.check(
        'proper: actual plateau point hits the nonzero root',
        modulus.bit_length() - 3 == exponent
        and numerator * pow(modulus, -1, 17) % 17 == 12,
    )
    ph, qh = homogeneous(p, numerator, modulus), homogeneous(q, numerator, modulus)
    checks.check(
        'proper: actual common divisor away from 2 and 3',
        strip_six(int(ph.gcd(qh))) == 17,
    )
    point = Fraction(numerator, modulus)
    checks.check(
        'proper: positive quotient and relative escape',
        ph * qh > 0 and eta(q, 64, point) > 1,
    )


def explicit_control(checks: Checker) -> None:
    """Check the retained explicit 32-term row, with no discovery routine."""
    bits = [int(i % 12 < 5) for i in range(31)]
    bits[12] = 0
    p = fmpz_poly(
        [
            -13,
            25,
            -3214,
            -2,
            0,
            -208,
            608,
            -416,
            102464,
            99200,
            105600,
            108880,
            102640,
            102240,
            152832,
            206080,
            64,
        ]
    )
    q = fmpz_poly(
        [
            -13,
            51,
            -3264,
            6426,
            4,
            -208,
            608,
            -416,
            64,
            -3328,
            9728,
            -6448,
            208,
            -1024,
            52832,
            -103232,
        ]
    )
    residual = q * fmpz_poly(coefficients(bits)) - p
    checks.check(
        'explicit: order-32 contact and primitive row',
        not any(residual[i] for i in range(32))
        and gcd(int(p.content()), int(q.content())) == 1,
    )
    checks.check(
        'explicit: resultant', abs(int(p.resultant(q))) == (1 << 99) * 13**32 * 43
    )
    ring = fmpz_mod_poly_ctx(43)
    checks.check(
        'explicit: nonzero modular gcd',
        ring(p.coeffs()).gcd(ring(q.coeffs())) == ring([26, 1]) and q[0] % 43 != 0,
    )
    depth, exponent = 46, 70
    modulus, numerator = 3**depth, 1 << exponent
    checks.check(
        'explicit: actual point hits root 17',
        modulus.bit_length() - 3 == exponent
        and numerator * pow(modulus, -1, 43) % 43 == 17,
    )
    ph, qh = homogeneous(p, numerator, modulus), homogeneous(q, numerator, modulus)
    checks.check('explicit: actual homogeneous gcd', ph.gcd(qh) == 43)
    corrupted = q * fmpz_poly(coefficients(bits)) - (p + 1)
    checks.check(
        'explicit: corrupted numerator fails contact',
        any(corrupted[i] for i in range(32)),
    )


def recentering_controls(checks: Checker) -> None:
    """Test boundary defect positions for three fixed period words."""
    cases = ((16, 2, 8), (32, 5, 20), (64, 11, 46))
    for count, ones, depth in cases:
        period = count - 5 * count // 8
        base = [int(i < ones) for i in range(period)]
        for defect in (None, 0, count // 2 - 1, count - 2):
            bits = [base[i % period] for i in range(count - 1)]
            if defect is not None:
                bits[defect] ^= 1
            values = coefficients(bits)
            start = 0
            length = count if defect is None else defect + 1
            if defect is not None and count - defect - 1 > length:
                start, length = defect + 1, count - defect - 1
            phase = [base[(start + i) % period] for i in range(period)]
            num = fmpz_poly(coefficients(phase)[:-1])
            den = fmpz_poly([1] + [0] * (period - 1) + [-(1 << sum(phase))])
            segment = [values[start + i] // values[start] for i in range(length)]
            residual = den * fmpz_poly(segment) - num
            label = f'recenter M={count}, defect={defect}'
            checks.check(
                label + ': correct contact, offset and degree',
                length >= (count + 1) // 2
                and start <= count // 2
                and period < length
                and not any(residual[i] for i in range(length)),
            )
            checks.check(
                label + ': height bound',
                all(
                    abs(int(value)) <= 1 << period
                    for poly in (num, den)
                    for value in poly.coeffs()
                ),
            )
            modulus = 3**depth
            exponent = modulus.bit_length() - 3
            point = Fraction(1 << exponent, modulus)
            candidate = (
                -(1 - Fraction(1 << depth, modulus))
                * evaluate(num, point)
                / evaluate(den, point)
            )
            checks.check(
                label + ': signed value and denominator exit',
                -2 < candidate < -1 and candidate.denominator > 1 << depth,
            )
            checks.check(
                label + ': relative-width bound',
                eta(den, length, point) > 1 << (length - 3),
            )

    # These are only arithmetic checks of the proved asymptotic price,
    # not construction of astronomically large coefficient arrays.
    for n in (1024, 2048):
        start, depth = 1 << n, n + 6
        count = (16 * start + depth - 1) // depth
        period = count - 5 * count // 8
        length = (count + 1) // 2
        exponent = (3**depth).bit_length() - 3
        log_upper = exponent + 3
        # H(y)<=2^20 * 2^(3(k+t)+2), with t<=floor(M/2).
        margin = (
            exponent * length
            - (period + 1) * log_upper
            - period
            - 3 * (start + count // 2)
            - 23
            - (period + 1).bit_length()
        )
        checks.check(
            f'price n={n}: interval fits and strict margin',
            count < start and margin > 0,
        )


def main() -> int:
    """Recompute all fixed controls with one arithmetic thread."""
    evidence_parser(__doc__ or '').parse_args()
    ctx.threads = 1
    checks = Checker()
    proper_control(checks)
    explicit_control(checks)
    recentering_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
