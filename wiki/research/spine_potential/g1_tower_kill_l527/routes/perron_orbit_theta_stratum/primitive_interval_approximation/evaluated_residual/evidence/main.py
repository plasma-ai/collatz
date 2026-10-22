"""Exact finite controls for first-discrepancy and literal-model exits.

Run from the repository root with ``uv run --no-sync python -O`` and this
path. Default and --quick run the same fixed cases, using integer and
Fraction arithmetic. No files, cached successes, or external inputs are read.

The cases are two generated rows for one specified 32-term binary word,
valuation-boundary controls, rational continuation models, a shifted
wrong-sign control at its exact large depth, and a literal first-different-
parity check. They do not enumerate words or prove the universal claims,
whose arguments are in L757, L758 and L759. The large-depth inequalities
are the computational part of the finite claim L760.
"""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from math import gcd, isqrt, lcm

from flint import fmpz, fmpz_poly

from tools import Checker, evidence_parser

Poly = list[int]


def evaluate(poly: Poly, point: Fraction) -> Fraction:
    """Evaluate an integer polynomial exactly, in increasing coefficient order."""
    result = Fraction(0)
    for coefficient in reversed(poly):
        result = result * point + coefficient
    return result


def valuation(value: Fraction | int) -> int:
    """Return v_2 of a nonzero rational; reject zero rather than cap it."""
    value = Fraction(value)
    if not value:
        raise ValueError('zero has no finite valuation')
    num, den = abs(value.numerator), value.denominator
    return (num & -num).bit_length() - (den & -den).bit_length()


def taylor(num: Poly, den: Poly, count: int) -> list[Fraction]:
    """Expand a rational function with nonzero constant denominator."""
    if not den or not den[0]:
        raise ValueError('nonzero constant denominator required')
    result: list[Fraction] = []
    for n in range(count):
        value = Fraction(num[n] if n < len(num) else 0)
        value -= sum(
            (den[i] * result[n - i] for i in range(1, min(n + 1, len(den)))),
            Fraction(0),
        )
        result.append(value / den[0])
    return result


def first_binary_failure(values: list[Fraction]) -> int | None:
    """Locate the first failure within the supplied finite list."""
    if not values or values[0] != 1:
        return 0
    return next(
        (
            i
            for i in range(1, len(values))
            if values[i] not in (values[i - 1], 2 * values[i - 1])
        ),
        None,
    )


def integer_kernel(rows: list[list[Fraction]]) -> list[Poly]:
    """Produce a rational nullspace basis cleared to primitive integer vectors."""
    matrix = [row[:] for row in rows]
    width = len(matrix[0])
    pivots = []
    level = 0
    for col in range(width):
        pivot = next((i for i in range(level, len(matrix)) if matrix[i][col]), None)
        if pivot is None:
            continue
        matrix[level], matrix[pivot] = matrix[pivot], matrix[level]
        scale = matrix[level][col]
        matrix[level] = [value / scale for value in matrix[level]]
        for i, row in enumerate(matrix):
            if i == level:
                continue
            scale = row[col]
            matrix[i] = [
                value - scale * base
                for value, base in zip(row, matrix[level], strict=True)
            ]
        pivots.append(col)
        level += 1
        if level == len(matrix):
            break
    result = []
    for col in range(width):
        if col in pivots:
            continue
        vector = [Fraction(0)] * width
        vector[col] = Fraction(1)
        for i, pivot in enumerate(pivots):
            vector[pivot] = -matrix[i][col]
        denominator = lcm(*(value.denominator for value in vector))
        integers = [int(value * denominator) for value in vector]
        content = reduce(gcd, integers)
        result.append([value // content for value in integers])
    return result


def specified_prefix() -> Poly:
    """Return the one shared 32-term binary coefficient input."""
    fixed_bits = 0x9E3779B97F4A7C15
    bits = [0, 1, 0] + [(fixed_bits >> i) & 1 for i in range(28)]
    coefficients = [1]
    for bit in bits:
        coefficients.append(coefficients[-1] << bit)
    return coefficients


def collision_control(checks: Checker) -> None:
    """Construct and verify one expensive collision with the Fibonacci value."""
    count, degree, depth = 32, 20, 64
    denominator = 3**depth
    exponent = denominator.bit_length() - 3
    point = Fraction(1 << exponent, denominator)
    coefficients = specified_prefix()
    target = 1 / (1 - point - point * point)
    constraints = [
        [Fraction(coefficients[n - i]) for i in range(degree + 1)]
        for n in range(degree + 1, count)
    ]
    constraints.append(
        [
            sum(
                (coefficients[n - i] * point**n for n in range(i, degree + 1)),
                Fraction(0),
            )
            - target * point**i
            for i in range(degree + 1)
        ]
    )
    candidates = integer_kernel(constraints)
    den = next(
        (candidate for candidate in candidates if evaluate(candidate, point)), None
    )
    if not checks.check(
        'collision: a nonzero evaluated kernel vector exists', den is not None
    ):
        return
    if den is None:
        raise RuntimeError('checked missing denominator')
    num = [
        sum(den[i] * coefficients[n - i] for i in range(n + 1))
        for n in range(degree + 1)
    ]
    residual = [
        sum(
            den[i] * coefficients[n - i]
            for i in range(degree + 1)
            if 0 <= n - i < count
        )
        - (num[n] if n < len(num) else 0)
        for n in range(count + degree)
    ]
    height = max(map(abs, num + den))
    den_value = evaluate(den, point)
    discrepancy = evaluate(coefficients, point) - target
    checks.check(
        'collision: exact binary prefix and first Fibonacci discrepancy',
        len(coefficients) == count and coefficients[:4] == [1, 1, 2, 2],
    )
    checks.check('collision: order-M formal contact', not any(residual[:count]))
    checks.check(
        'collision: actual quotient equals the comparison value',
        evaluate(num, point) == target * den_value and bool(den_value),
    )
    checks.check(
        'collision: exact discrepancy valuation', valuation(discrepancy) == 3 * exponent
    )
    checks.check(
        'collision: transferred denominator valuation',
        valuation(den_value) >= exponent * (count - 3),
    )
    bound = Fraction(1 << (exponent * (count - 3))) * (1 - point) / denominator**degree
    checks.check(
        'collision: coefficient height meets L757 lower bound', height >= bound
    )
    checks.check(
        'collision: this lower bound exceeds the longer-window height',
        bound > denominator ** (count // 4),
    )
    checks.check(
        'collision: clearing the evaluated denominator preserves v_2',
        (den_value * denominator**degree).denominator == 1
        and valuation(den_value * denominator**degree) == valuation(den_value),
    )


def separation_controls(checks: Checker) -> None:
    """Check the common valuation floor and failure at its strict endpoint."""
    denominator, exponent = 729, 7
    point = Fraction(1 << exponent, denominator)
    count, first = 16, 10
    coefficients = [1 << min(i, first - 1) for i in range(count)]
    model = 1 / (1 - 2 * point)
    gamma = first - 1
    checks.check(
        'valuation floor: first discrepancy can exceed a',
        gamma >= exponent and coefficients[first] - (1 << first) == -(1 << gamma),
    )
    checks.check(
        'valuation floor: exact comparison error',
        valuation(evaluate(coefficients, point) - model) == exponent * first + gamma,
    )
    checks.check(
        'valuation floor: later differences retain the common factor',
        all(
            (coefficients[i] - (1 << i)) % (1 << gamma) == 0
            for i in range(first, count)
        ),
    )

    first = 1
    # G=1/(1-z)+(Dz-x)z; the row (1,1-z) collides with G at q.
    geometric = 1 / (1 - point)
    pulse = [-int(point * denominator), denominator]
    checks.check(
        'carry endpoint: the nonzero pulse vanishes at q',
        any(pulse) and evaluate(pulse, point) == 0,
    )
    error = evaluate([1] * count, point) - geometric
    checks.check(
        'carry endpoint: first-term valuation prediction fails',
        valuation(error) == exponent * count
        and valuation(error) != exponent * (first + 1),
    )
    false_bound = Fraction(1 << (exponent * (count - first - 1)))
    checks.check(
        'carry endpoint: the unseparated collision height bound is false',
        false_bound > denominator / (1 - point),
    )


def model_controls(checks: Checker) -> None:
    """Check exact finite continuation and price inputs on specified models."""
    models = [
        ('alternating binary', [1, 1], [1, 0, -2], None),
        ('Fibonacci', [1], [1, -1, -1], 3),
        (
            'proper wrong-sign model',
            [1, -9, 16, -10, 30],
            [1, -10, 24, -16, 16, -16],
            10,
        ),
        ('shifted wrong-sign model', [1, -8, 6, 14, 16], [1, -10, 24, -16, 16, -16], 9),
    ]
    for label, num, den, expected in models:
        order = len(den) - 1
        bound = order * (order + 1) // 2
        values = taylor(num, den, bound + 1)
        checks.check(
            label + ': finite binary continuation test',
            first_binary_failure(values) == expected,
        )
        if expected is not None:
            preceding = values[expected - 1]
            differences = [
                preceding - values[expected],
                2 * preceding - values[expected],
            ]
            checks.check(
                label + ': the two binary choices have finite discrepancy',
                all(value and value.denominator == 1 for value in differences),
            )
        else:
            checks.check(
                label + ': exact geometric coefficient formula',
                values == [Fraction(1 << (i // 2)) for i in range(bound + 1)],
            )

    depth, count, degree = 64, 256, 160
    denominator = 3**depth
    exponent = denominator.bit_length() - 3
    x = 1 << exponent
    height = denominator**64
    order, model_height = 5, 30
    bound = order * (order + 1) // 2
    factor = (order + 2) * model_height
    checks.check(
        'model class: discrete valuation separation at a literal plateau',
        (1 << order) * factor < x,
    )
    checks.check(
        'model class: exact longer-window exclusion inequality',
        (denominator - x) * (1 << (exponent * (count - bound) - bound))
        > factor * height * denominator ** (degree + 1),
    )


def away_six(value: int) -> int:
    """Remove the powers of 2 and 3 from a nonzero integer."""
    value = abs(value)
    if not value:
        raise ValueError('nonzero integer required')
    for prime in (2, 3):
        while value % prime == 0:
            value //= prime
    return value


def modular_gcd(left: Poly, right: Poly, prime: int) -> Poly:
    """Return the monic polynomial gcd over the stated prime field."""

    def trim(poly: Poly) -> Poly:
        while poly and not poly[-1]:
            poly.pop()
        return poly

    left = trim([value % prime for value in left])
    right = trim([value % prime for value in right])
    while right:
        remainder = left[:]
        while len(remainder) >= len(right):
            shift = len(remainder) - len(right)
            scale = remainder[-1] * pow(right[-1], -1, prime) % prime
            for i, value in enumerate(right):
                remainder[shift + i] = (remainder[shift + i] - scale * value) % prime
            trim(remainder)
        left, right = right, remainder
    scale = pow(left[-1], -1, prime)
    return [value * scale % prime for value in left]


def homogeneous(poly: Poly, x: fmpz, denominator: fmpz) -> fmpz:
    """Return D^degree poly(x/D) with exact FLINT integers."""
    value = fmpz(0)
    power = fmpz(1)
    for coefficient in reversed(poly):
        value = value * x + coefficient * power
        power *= denominator
    return value


def denominator_control(checks: Checker) -> None:
    """Reconstruct the row with an extraneous odd resultant factor at zero."""
    coefficients = specified_prefix()
    degree = 16
    equations = [
        [Fraction(coefficients[n - i]) for i in range(degree + 1)]
        for n in range(degree, len(coefficients))
    ]
    basis = integer_kernel(equations)
    if not checks.check(
        'denominator: the specified proper row is unique', len(basis) == 1
    ):
        return
    den = basis[0]
    if den[0] < 0:
        den = [-value for value in den]
    num = [
        sum(den[i] * coefficients[n - i] for i in range(n + 1)) for n in range(degree)
    ]
    p, q = fmpz_poly(num), fmpz_poly(den)
    error = q * fmpz_poly(coefficients) - p
    prime = 34473617
    checks.check(
        'denominator: primitive proper order-32 row',
        p.degree() == 15
        and q.degree() == 16
        and not any(error[i] for i in range(32))
        and reduce(gcd, num + den) == 1
        and den[0] == prime,
    )
    checks.check(
        'denominator: the only odd resultant prime is prime',
        all(prime % divisor for divisor in range(2, isqrt(prime) + 1)),
    )
    resultant = int(p.resultant(q))
    checks.check(
        'denominator: exact resultant and its extraneous size',
        resultant == -(1 << 85) * prime**32 and away_six(resultant).bit_length() == 802,
    )
    checks.check(
        'denominator: its only common root modulo that prime is zero',
        modular_gcd(num, den, prime) == [0, 1],
    )
    denominator = fmpz(3) ** 64
    x = fmpz(1) << 99
    ph = homogeneous(num, x, denominator)
    qh = homogeneous(den, x, denominator)
    n = denominator - (fmpz(1) << 64)
    checks.check(
        'denominator: evaluations have no common factor outside 2 and 3',
        away_six(int(ph.gcd(qh))) == 1,
    )
    xi = Fraction(int(-n * ph), int(qh))
    lower = Fraction(away_six(int(qh)), gcd(away_six(int(qh)), int(n)))
    checks.check(
        'denominator: L759 gives the actual denominator lower bound',
        away_six(xi.denominator) >= lower > 1,
    )
    raw_lower = Fraction(away_six(int(qh)), away_six(resultant) * int(n))
    checks.check(
        'denominator: the monomial certificate strictly improves the raw resultant',
        lower > raw_lower,
    )


def shifted_sign_control(checks: Checker) -> None:
    """Check L760's one large-depth input, with no renewed sign search."""
    original = [1, -9, 16, -10, 30]
    num = [1, -8, 6, 14, 16]
    den = [1, -10, 24, -16, 16, -16]
    coefficients = [1, 2, 2, 2, 4, 8, 16, 32, 32]
    p0, p, q = map(fmpz_poly, (original, num, den))
    error = q * fmpz_poly(coefficients) - p
    checks.check(
        'shifted sign: exact tail transform and binary contact',
        p * fmpz_poly([0, 1]) == p0 - q and not any(error[i] for i in range(9)),
    )
    checks.check('shifted sign: resultant is a power of two', p.resultant(q) == 512)
    depth, exponent = 1990028, 3154117
    denominator = fmpz(3) ** depth
    x = fmpz(1) << exponent
    n = denominator - (fmpz(1) << depth)
    p0h = homogeneous(original, x, denominator)
    qh = homogeneous(den, x, denominator)
    ph = homogeneous(num, x, denominator)
    checks.check(
        'shifted sign: exact actual plateau and wrong signs',
        4 * x < denominator < 8 * x
        and p0h < 0
        and qh > n > 0
        and x * ph == denominator * p0h - qh
        and ph < 0,
    )
    checks.check(
        'shifted sign: both homogeneous entries are 3-units',
        ph % 3 != 0 and qh % 3 != 0,
    )
    # The leading-term identity proves the full modulo-D congruence,
    # without materializing a large rational quotient.
    checks.check(
        'shifted sign: the preceding-run congruence holds',
        num[-1] == -den[-1] == 16
        and (
            (-n % denominator)
            * (ph % denominator)
            * pow(fmpz(2), exponent - depth, denominator)
            + qh
        )
        % denominator
        == 0,
    )
    checks.check(
        'shifted sign: odd evaluation denominator cannot cancel through P',
        qh % 2 != 0 and ph.gcd(qh) == 1,
    )
    checks.check(
        'shifted sign: the positive approximant is nonintegral', qh // qh.gcd(n) > 1
    )


def seed(prefix: list[int]) -> Fraction:
    """Return the finite parity-seed sum, with zeros after the prefix."""
    ones = 0
    value = Fraction(0)
    for index, bit in enumerate(prefix):
        if bit:
            ones += 1
            value -= Fraction(1 << index, 3**ones)
    return value


def literal_control(checks: Checker) -> None:
    """Check the valuation at a first change of one-run depth."""
    common = [1] * 6 + [0] * 1 + [1] * 6 + [0] * 2
    fixed = common + [1] * 6 + [0] * 2 + [1] * 6 + [0] * 1
    changing = common + [1] * 7 + [0] * 2 + [1] * 8 + [0] * 1
    first = len(common) + 6
    checks.check(
        'literal exit: first different parity has the claimed position',
        fixed[:first] == changing[:first] and fixed[first] != changing[first],
    )
    checks.check(
        'literal exit: finite seed difference has exact first-position valuation',
        valuation(seed(fixed) - seed(changing)) == first,
    )


def main() -> int:
    """Run the complete fixed evidence suite."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    collision_control(checks)
    separation_controls(checks)
    model_controls(checks)
    denominator_control(checks)
    shifted_sign_control(checks)
    literal_control(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
