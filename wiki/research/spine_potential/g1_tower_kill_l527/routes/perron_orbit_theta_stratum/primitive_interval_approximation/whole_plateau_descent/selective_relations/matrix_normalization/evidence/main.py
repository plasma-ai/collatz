"""Check finite controls for the binary matrix normalization argument.

Run from the repository root with uv run --no-sync python <this path>.
Default and --quick use identical inputs and take a few seconds. All
arithmetic is exact, using one python-flint thread. The universal parity,
normalization-cost and conductor implications are proved in the owning
page; these finite checks do not supply a binary lift or literal exclusion.
No private files, other evidence drivers or saved output are imported.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise, product
from math import gcd, lcm

from flint import ctx, fmpq, fmpq_poly

from tools import Checker, evidence_parser

ctx.threads = 1
Z = fmpq_poly([0, 1])
Matrix = tuple[fmpq_poly, fmpq_poly, fmpq_poly, fmpq_poly]


def require(checks: Checker, name: str, condition: bool) -> None:
    """Fail a prerequisite explicitly, including under python -O."""
    if not checks.check(name, condition):
        raise RuntimeError(name)


def series(numerator: fmpq_poly, denominator: fmpq_poly, length: int) -> list:
    """Expand a rational function with constant-one denominator exactly."""
    if denominator[0] != 1:
        raise ValueError('series requires a constant-one denominator')
    result = []
    for j in range(length):
        result.append(
            numerator[j]
            - sum(
                denominator[i] * result[j - i]
                for i in range(1, min(j, denominator.degree()) + 1)
            )
        )
    return result


def odd_at_two(value: fmpq) -> bool:
    """Test valuation zero without treating rational values as integers."""
    return int(value.numerator) % 2 != 0 and int(value.denominator) % 2 != 0


def binary(values: list) -> bool:
    """Check the actual adjacent binary ratios and initial coefficient."""
    return values[0] == 1 and all(
        right in (left, 2 * left) for left, right in pairwise(values)
    )


def transformed(u: Matrix, p: int, den: int, x: int) -> tuple:
    """Return the full conductor row and its low-degree comparison row."""
    root = den * Z - x
    base_den = 1 - Z**p
    base_num = base_den + Z * root
    low = 1 + Z * root
    a, b, c, d = u
    return (
        (a * base_num + b * base_den, c * base_num + d * base_den),
        (a * low + b, c * low + d),
    )


def parity_controls(checks: Checker) -> None:
    """Test the discrepancy and failure on integral and odd-normalized rows."""
    count = 0
    for p, den, x, odd_scale in product((12, 16, 20), (81, 243), (8, 32), (1, 3)):
        for alpha, beta, gamma in product((-3, 0, 2), repeat=3):
            upper = (alpha * Z + beta * Z**2) / odd_scale
            lower = gamma * Z / (1 if odd_scale == 1 else 5)
            u = (1 + upper * lower, upper, lower, fmpq_poly([1]))
            (num, div), (low_num, low_div) = transformed(u, p, den, x)
            full, low = series(num, div, p + 3), series(low_num, low_div, p + 3)
            degree = max(poly.degree() for poly in u)
            label = (
                f'parity p={p},D={den},x={x},s={odd_scale},a={alpha},b={beta},c={gamma}'
            )
            require(
                checks,
                label + ' matrix hypotheses',
                u[0] * u[3] - u[1] * u[2] == 1
                and p >= 2 * (degree + 2)
                and all(
                    int(coefficient.denominator) % 2
                    for poly in u
                    for coefficient in poly
                ),
            )
            require(
                checks,
                label + ' two exact discrepancies',
                full[: p + 1] == low[: p + 1]
                and full[p + 1] - low[p + 1] == -x
                and odd_at_two(full[p + 2] - low[p + 2]),
            )
            checks.check(label + ' fails binary contact', not binary(full))
            count += 1
    checks.check('complete prescribed odd-normalized family', count == 648)

    for p, multiplier in product((12, 20, 28), (1, 2)):
        x, den = 2**p, 5 * 2**p + 1
        root = den * Z - x
        u = (
            fmpq_poly([1]),
            -Z * root,
            -multiplier * Z,
            1 + multiplier * Z**2 * root,
        )
        (num, div), (low_num, low_div) = transformed(u, p, den, x)
        full, low = series(num, div, p + 3), series(low_num, low_div, p + 3)
        label = f'geometric p={p},multiplier={multiplier}'
        require(
            checks,
            label + ' low model and shared prefix',
            low == [multiplier**j for j in range(p + 3)]
            and full[: p + 1] == low[: p + 1],
        )
        if multiplier == 1:
            checks.check(label + ' sign failure', full[p + 1] == 1 - x < 0)
        else:
            checks.check(
                label + ' delayed parity failure',
                binary(full[: p + 2])
                and full[p + 1] == 2**p
                and full[p + 2] == den
                and not binary(full),
            )


def evaluate(poly: list, q: Fraction) -> Fraction:
    """Evaluate an integer-coefficient list by rational Horner arithmetic."""
    value = Fraction(0)
    for coefficient in reversed(poly):
        value = value * q + coefficient
    return value


def convolution(left: list, right: list) -> list:
    """Compute the complete product, including its unmatched high tail."""
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def finite_tail_controls(checks: Checker) -> None:
    """Check the finite bound against complete direct products."""
    count = 0
    for bits in product((0, 1), repeat=7):
        coefficients = [1]
        for bit in bits:
            coefficients.append(coefficients[-1] << bit)
        for denominator in ([1], [1, -3, 2], [2, -13, 7, 5], [3, 0, -17, 1]):
            numerator = convolution(denominator, coefficients)[:8]
            norm = sum(Fraction(abs(a), 1 << j) for j, a in enumerate(denominator))
            for q in (Fraction(1, 8), Fraction(2, 9), Fraction(1, 4)):
                q_value = evaluate(denominator, q)
                p_value = evaluate(numerator, q)
                error = abs(q_value * evaluate(coefficients, q) - p_value)
                error_bound = norm * (2 * q) ** 8 / (1 - 2 * q)
                ratio_ok = not q_value or abs(p_value / q_value) <= (
                    1 + norm * (2 * q) ** 8 / abs(q_value)
                ) / (1 - 2 * q)
                checks.check(f'finite tail {count}', error <= error_bound and ratio_ok)
                count += 1
    checks.check('complete seven-bit finite-tail family', count == 1536)


def critical_parameters(checks: Checker) -> None:
    """Check displayed degree inequalities, without inferring an infinite law."""
    for n in range(6, 51):
        size, depth = 2**n, n + 6
        degree = (4 * size + 3 * depth - 1) // (3 * depth)
        checks.check(
            f'critical degree parity exclusion n={n}', size // 2 >= 2 * (degree + 2)
        )
    for n in (11, 12, 13, 14):
        size, depth = 2**n, n + 6
        den = 3**depth
        degree = (4 * size + 3 * depth - 1) // (3 * depth)
        deficit = (7 * size + depth - 1) // depth
        checks.check(
            f'critical paid-degree room n={n}',
            den**degree > 2 ** (2 * size)
            and den ** (deficit + 1 - degree) > 2 ** (8 * size + 20 * depth)
            and size // 2 + 1 + degree <= size - deficit - 1,
        )


def normalized_arithmetic_controls(checks: Checker) -> None:
    """Show why the C=1 divisor restriction cannot survive paid clearing."""
    for depth in (6, 8, 12):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        factor = den - 2**depth
        common = gcd(x, den + 1)
        clearing = x // common
        u = (
            fmpq_poly([1]),
            fmpq_poly([]),
            -fmpq(den + 1, x) * Z,
            fmpq_poly([1]),
        )
        paid = tuple(clearing * poly for poly in u)
        q = fmpq(x, den)
        a_value = den * (paid[0](q) + paid[1](q))
        b_value = den * (paid[2](q) + paid[3](q))
        (num, div), _ = transformed(u, 12, den, x)
        require(
            checks,
            f'paid arithmetic divisor control d={depth}',
            clearing > 1
            and all(value.denominator == 1 for poly in paid for value in poly)
            and paid[0] * paid[3] - paid[1] * paid[2] == clearing**2
            and a_value == clearing * den
            and b_value == -clearing
            and -factor * a_value / (den * b_value) == factor
            and int(a_value) % x == int(b_value) % x == clearing * den % x
            and factor % clearing != 0
            and series(num, div, 2)[1] < 0,
        )


def bezout_matrix(
    checks: Checker, numerator: fmpq_poly, denominator: fmpq_poly, root: fmpq_poly
) -> Matrix:
    """Construct, then verify, a normalized rational Bezout matrix."""
    common, first, second = numerator.xgcd(denominator)
    require(checks, 'scalar model is coprime', common == 1)
    a, c = second, -first
    constant = c[0]
    a, c = a - constant * numerator, c - constant * denominator
    require(
        checks,
        'normalized Bezout identity',
        a * denominator - c * numerator == 1 and a[0] == 1 and c[0] == 0,
    )
    low = 1 + Z * root
    return a, numerator - a * low, c, denominator - c * low


def paid_rational_control(checks: Checker) -> None:
    """Reconstruct the even-normalized partial and its failed second half."""
    base_num = fmpq_poly([1, fmpq(1, 2), 0, 1, -1, 0, fmpq(7, 2)])
    base_den = fmpq_poly([1, fmpq(-1, 2), fmpq(-1, 2), 1, -2, 0, 2, -2])
    prescribed = [1, 1, 1, 1, 1, 2, 4, 4, 4, 4, 8, 8, 8, 8, 16, 20]
    require(
        checks,
        'base rational model and first failed continuation',
        series(base_num, base_den, 16) == prescribed
        and binary(prescribed[:15])
        and not binary(prescribed),
    )
    stretch, p, den, x = 12, 178, 3**12, 2**17
    numerator = base_num(Z**stretch) * fmpq_poly([1] * stretch)
    denominator = base_den(Z**stretch)
    root = den * Z - x
    u = bezout_matrix(checks, numerator, denominator, root)
    clearing = lcm(*(int(value.denominator) for poly in u for value in poly))
    integral = tuple(poly * clearing for poly in u)
    norm = sum(abs(int(value)) for poly in integral for value in poly)
    common_content = gcd(*(abs(int(value)) for poly in integral for value in poly))
    degree = max(poly.degree() for poly in u)
    require(
        checks,
        'paid primitive even normalization',
        clearing == 2**18
        and degree == 86
        and p >= 2 * (degree + 2)
        and all(value.denominator == 1 for poly in integral for value in poly)
        and common_content == 1
        and integral[0] * integral[3] - integral[1] * integral[2] == clearing**2
        and [poly[0] for poly in integral] == [clearing, 0, 0, clearing]
        and norm < 2**45,
    )
    (full_num, full_den), (low_num, low_den) = transformed(u, p, den, x)
    require(
        checks,
        'scalar model preserved by its matrix',
        (low_num, low_den) == (numerator, denominator),
    )
    full = series(full_num, full_den, 2 * p)
    low = series(numerator, denominator, 2 * p)
    correction = series(root, denominator**2, p - 1)
    formula = low[: p + 1] + [
        low[j] + correction[j - p - 1] for j in range(p + 1, 2 * p)
    ]
    require(
        checks,
        'full reciprocal-square formula and its failed binary correction',
        full == formula
        and binary(low[:180])
        and low[p] == low[p + 1] == 16
        and full[p + 1] == 16 - 2**17 < 0
        and not binary(full),
    )
    q = fmpq(x, den)
    require(
        checks,
        'same finite evaluation',
        denominator(q) != 0
        and full_den(q) != 0
        and full_num(q) * denominator(q) == numerator(q) * full_den(q),
    )
    for number, shift in enumerate((Z, -3 * Z**2, Z + Z**2)):
        a, c = u[0] + shift * numerator, u[2] + shift * denominator
        low_input = 1 + Z * root
        varied = (a, numerator - a * low_input, c, denominator - c * low_input)
        (new_num, new_den), _ = transformed(varied, p, den, x)
        require(
            checks,
            f'Bezout variation {number} leaves full prefix and value unchanged',
            varied[0] * varied[3] - varied[1] * varied[2] == 1
            and series(new_num, new_den, 2 * p) == full
            and new_den(q) != 0
            and new_num(q) * denominator(q) == numerator(q) * new_den(q),
        )


def main() -> int:
    """Run the complete finite author check; --quick has identical scope."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    parity_controls(checks)
    finite_tail_controls(checks)
    critical_parameters(checks)
    normalized_arithmetic_controls(checks)
    paid_rational_control(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
