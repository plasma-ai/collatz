"""Exact fixed controls for L761's depth and relative-width certificate.

Default and --quick use the same cases. No files are read or written.
The universal implication is proved on the claim's proof page. These
checks test the rational normalization, contact and depth hypotheses,
monomial covariance, and the specified large-depth wrong-sign control.
"""

from __future__ import annotations

from fractions import Fraction

from flint import ctx, fmpz, fmpz_poly

from tools import Checker, evidence_parser


def evaluate(poly: list[int], point: Fraction) -> Fraction:
    """Evaluate coefficients in increasing order by exact Horner arithmetic."""
    value = Fraction(0)
    for coefficient in reversed(poly):
        value = value * point + coefficient
    return value


def valuation(value: Fraction | int) -> int:
    """Return a finite 2-adic valuation, refusing zero."""
    value = Fraction(value)
    if not value:
        raise ValueError('zero has no finite 2-adic valuation')
    num, den = abs(value.numerator), value.denominator
    return (num & -num).bit_length() - (den & -den).bit_length()


def width(denominator: list[int], count: int, point: Fraction) -> Fraction:
    """Compute eta exactly, without assuming the row has formal contact."""
    weight = sum(
        (
            Fraction(abs(coefficient), 1 << j)
            for j, coefficient in enumerate(denominator)
        ),
        Fraction(0),
    )
    if not weight or not 0 < point < Fraction(1, 2):
        raise ValueError('nonzero denominator and 0<q<1/2 required')
    error = weight * (2 * point) ** count / (1 - 2 * point)
    return abs(evaluate(denominator, point)) / error


def small_controls(checks: Checker) -> None:
    """Check three fixed binary rational models and the sharp depth identity."""
    cases = (
        (8, 12, [1], [1, -1], [0]),
        (12, 18, [1], [1, -2], [1]),
        (20, 24, [1, 1], [1, 0, -2], [0, 1]),
    )
    for depth, count, num, den, period in cases:
        modulus = 3**depth
        exponent = modulus.bit_length() - 3
        point = Fraction(1 << exponent, modulus)
        scale = 1 - Fraction(1 << depth, modulus)
        coefficients = [1]
        for index in range(count - 1):
            coefficients.append(coefficients[-1] << period[index % len(period)])
        residual = fmpz_poly(den) * fmpz_poly(coefficients) - fmpz_poly(num)
        checks.check(
            f'd={depth}: formal contact', not any(residual[i] for i in range(count))
        )
        eta = width(den, count, point)
        candidate = -scale * evaluate(num, point) / evaluate(den, point)
        upper = (2 * point - (1 - scale)) / (1 - 2 * point) + scale / eta
        height = max(abs(v) for v in den)
        degree = max(len(num), len(den)) - 1
        checks.check(
            f'd={depth}: sufficient contact-height condition',
            Fraction(height * modulus**degree, 1 - point)
            < 1 << (exponent * count - depth),
        )
        checks.check(
            f'd={depth}: inherited exact depth', valuation(candidate + 1) == depth
        )
        checks.check(
            f'd={depth}: denominator inequality',
            candidate.denominator * upper >= 1 << depth
            and candidate.denominator > (1 << depth) * eta / (1 + eta),
        )
        checks.check(
            f'd={depth}: wrong literal candidate is excluded',
            upper < 1 << depth and candidate != (1 << depth) - 1,
        )
        shifted_den = [0, 0, 0, *den]
        checks.check(
            f'd={depth}: monomial covariance changes contact',
            width(shifted_den, count + 3, point) == eta,
        )
        checks.check(
            f'd={depth}: failing to change contact changes eta',
            width(shifted_den, count, point) != eta,
        )

    for depth, bound in ((3, 1), (8, 5), (13, 17)):
        value = Fraction((1 << depth) - bound, bound)
        checks.check(
            f'depth boundary d={depth}: exact denominator identity',
            valuation(value + 1) == depth
            and value.denominator * abs(value + 1) == 1 << depth,
        )
    checks.check(
        'missing depth: the same bounded value need not obey a larger depth bound',
        Fraction(1, 3).denominator * abs(Fraction(1, 3) + 1) < 1 << 8,
    )


def homogeneous(poly: list[int], numerator: fmpz, denominator: fmpz) -> fmpz:
    """Evaluate at the rational point, homogenized to the actual degree."""
    value = fmpz(0)
    power = fmpz(1)
    for coefficient in reversed(poly):
        value = value * numerator + coefficient * power
        power *= denominator
    return value


def wrong_sign_control(checks: Checker) -> None:
    """Recompute the specified L760 value and the weaker width certificate."""
    depth, exponent, count = 1990028, 3154117, 9
    modulus = fmpz(3) ** depth
    numerator = fmpz(2) ** exponent
    p = [1, -8, 6, 14, 16]
    q = [1, -10, 24, -16, 16, -16]
    coefficients = [1, 2, 2, 2, 4, 8, 16, 32, 32]
    residual = fmpz_poly(q) * fmpz_poly(coefficients) - fmpz_poly(p)
    checks.check(
        'wrong sign: order-nine contact', not any(residual[i] for i in range(count))
    )
    checks.check(
        'wrong sign: actual depth parameter',
        modulus.bit_length() - 3 == exponent
        and 8 * numerator > modulus > 4 * numerator,
    )
    ph = homogeneous(p, numerator, modulus)
    qh = homogeneous(q, numerator, modulus)
    checks.check('wrong sign: P(q)<0<Q(q)', ph < 0 < qh)

    # deg P=4 and deg Q=5: the extra D in P/Q cancels the D in 1-u.
    candidate_num = -(modulus - fmpz(2) ** depth) * ph
    candidate_den = qh
    checks.check(
        'wrong sign: bounded positive candidate',
        4 * candidate_den < candidate_num < 16 * candidate_den,
    )
    weight_numerator = sum(
        abs(coefficient) * (1 << (5 - j)) for j, coefficient in enumerate(q)
    )
    # eta = (qh/D^5) / [(weight_numerator/32)(2x)^9/(D^8(D-2x))].
    eta_num = abs(qh) * 32 * (modulus - 2 * numerator) * modulus**3
    eta_den = weight_numerator * (2 * numerator) ** count
    checks.check('wrong sign: stronger relative sign test fails', eta_num < eta_den)
    checks.check(
        'wrong sign: weaker relative bound holds', eta_num * (fmpz(2) ** 32) > eta_den
    )

    checks.check(
        'wrong sign: denominator odd and candidate depth exact',
        candidate_den % 2 == 1
        and valuation(int(candidate_num + candidate_den)) == depth,
    )
    reduced_den = candidate_den // candidate_den.gcd(candidate_num)
    checks.check(
        'wrong sign: relative-width denominator bound',
        reduced_den > fmpz(2) ** (depth - 33),
    )
    checks.check(
        'wrong sign: direct-size denominator bound',
        17 * reduced_den > fmpz(2) ** depth,
    )


def main() -> int:
    """Run the fixed cases; no census or external data are used."""
    evidence_parser(__doc__ or '').parse_args()
    ctx.threads = 1
    checks = Checker()
    small_controls(checks)
    wrong_sign_control(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
