"""Exact finite controls for relative slab and primitive pole certificates.

Run from the repository root:
uv run --no-sync python <this path>

The default and --quick runs are identical: two retained coprime rows at
M=64, d=10; one constant-word factor-removal example; integer parameter
bounds at n=11,16,20,32; two delayed-pulse rational functions; and fixed
block inflations of the two retained wrong-sign recurrence controls.
The selected evaluation band is checked at n=300 without building its window.
Arithmetic is integral or rational, using python-flint for polynomials.
Expected runtime is a few seconds. No output files are written.

The two fixed rows are controls, not windows at the commissioned M(k,d).
The unbounded statements are proved on L749 and L750, not by this check.
No recurrence search, pole search, or infinite supplier is performed.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
ASSETS = Path(__file__).resolve().parent / 'assets'
WINDOW_ASSETS = Path(__file__).resolve().parents[2] / 'evidence/assets'
BAND_POINT = Fraction(2**482, 3**306)


def coefficients(poly: fmpz_poly) -> list[int]:
    """Return the exact coefficient list in increasing degree."""
    return [int(value) for value in poly.coeffs()]


def evaluate(poly: fmpz_poly, point: Fraction) -> Fraction:
    """Evaluate by exact rational Horner arithmetic."""
    result = Fraction(0)
    for value in reversed(coefficients(poly)):
        result = result * point + value
    return result


def norm(poly: fmpz_poly) -> Fraction:
    """Return the weighted coefficient norm used in the statement."""
    return sum(
        (Fraction(abs(value), 1 << j) for j, value in enumerate(coefficients(poly))),
        Fraction(0),
    )


def height(*polys: fmpz_poly) -> int:
    """Return the joint coefficient height."""
    return max(abs(value) for poly in polys for value in coefficients(poly))


def has_contact(p: fmpz_poly, q: fmpz_poly, series: fmpz_poly, order: int) -> bool:
    """Check the literal truncated contact equation."""
    return (q * series - p).truncate(order) == 0


def escapes(q: fmpz_poly, point: Fraction, order: int) -> bool:
    """Check the strict relative inequality without floating point."""
    return abs(evaluate(q, point)) > norm(q) * (2 * point) ** order / (1 - 2 * point)


def retained_rows(checks: Checker) -> None:
    """Recheck the two retained finite witnesses, including coprimality."""
    data = json.loads((ASSETS / 'coprime_slab_rows.json').read_text())
    order, degree, depth = data['order'], data['degree'], data['depth']
    den, x = data['D'], data['x']
    checks.check(
        'retained domain and exact point',
        (order, degree, depth, den, x) == (64, 40, 10, 59049, 8192),
    )
    point = Fraction(x, den)
    bits = data['bits']
    checks.check(
        'literal binary word coverage', len(bits) == order and set(bits) <= {'0', '1'}
    )
    values = [1]
    for bit in bits[:-1]:
        values.append(values[-1] << int(bit))
    series = fmpz_poly(values)
    exponent = den.bit_length() - 3
    multiplicity = (2 * order + 2 + exponent - 1) // exponent
    near = fmpz_poly([1 - x, den]) ** multiplicity
    checks.check(
        'near-factor multiplicity and point interval',
        multiplicity == data['near_factor_multiplicity']
        and Fraction(1, 8) < point < Fraction(1, 4),
    )
    checks.check(
        'two opposite-sign controls present',
        [row['label'] for row in data['rows']]
        == ['negative_quotient', 'positive_quotient'],
    )
    for row in data['rows']:
        label = row['label']
        p, q = fmpz_poly(row['P']), fmpz_poly(row['Q'])
        checks.check(
            label + ': literal degrees and contact',
            p.degree() == q.degree() == degree and has_contact(p, q, series, order),
        )
        checks.check(
            label + ': primitive integral pair and polynomial gcd',
            gcd(int(p.content()), int(q.content())) == 1 and p.gcd(q).degree() == 0,
        )
        checks.check(
            label + ': imposed denominator factor',
            q % near == 0 and q[0] != 0,
        )
        checks.check(
            label + ': explicit coefficient price',
            height(p, q) <= den ** (order // 4) * (1 << (6 * order)),
        )
        scale = values[degree + 1]
        beta = [scale // values[degree + 1 - j] for j in range(degree + 1)]
        vector = [values[degree + 1 - j] * int(q[j]) for j in range(degree + 1)]
        checks.check(
            label + ': priced normalization into the integer kernel',
            all(beta[j] * vector[j] == scale * int(q[j]) for j in range(degree + 1))
            and all(
                sum(
                    (values[n - j] // values[degree + 1 - j]) * vector[j]
                    for j in range(degree + 1)
                )
                == 0
                for n in range(degree + 1, order)
            )
            and scale <= 1 << (degree + 1),
        )
        checks.check(
            label + ': nonzero evaluation and bad relative ratio',
            evaluate(q, point) != 0 and not escapes(q, point, order),
        )
        checks.check(
            label + ': quotient sign',
            (evaluate(p, point) * evaluate(q, point) > 0)
            == (label == 'positive_quotient'),
        )
        checks.check(
            label + ': changed constant coefficient loses contact',
            not has_contact(p + 1, q, series, order),
        )


def factor_control(checks: Checker) -> None:
    """Check the constant-word example and both kinds of cancellation."""
    order, degree, den, x = 64, 40, 3**10, 2**13
    point = Fraction(x, den)
    exponent = x.bit_length() - 1
    multiplicity = (2 * order + 2 + exponent - 1) // exponent
    z = fmpz_poly([0, 1])
    near = fmpz_poly([1 - x, den]) ** multiplicity
    exact = fmpz_poly([-x, den])
    common = z**3 * exact**2 * near
    p, q = common, common * (1 - z)
    series = fmpz_poly([1] * order)
    checks.check(
        'constant row: degree and contact',
        max(p.degree(), q.degree()) <= degree and has_contact(p, q, series, order),
    )
    checks.check('constant row: bad before cancellation', not escapes(q, point, order))
    checks.check(
        'constant row: bad after z and exact-point cancellation',
        not escapes(near * (1 - z), point, order - 3),
    )
    divisor = p.gcd(q)
    rp, rq = p // divisor, q // divisor
    quotient_bound_squared = (1 << (2 * degree)) * (degree + 1) * height(p, q) ** 2
    checks.check(
        'constant row: general gcd price and retained contact',
        height(rp, rq) ** 2 <= quotient_bound_squared
        and has_contact(rp, rq, series, order - 3),
    )
    checks.check(
        'constant row: general gcd restores relative escape',
        rq.degree() == 1 and escapes(rq, point, order - 3),
    )
    a_lower = Fraction(den, 2) - x + 1
    checks.check(
        'constant row: strict slab bound in the stated units',
        abs(evaluate(near * (1 - z), point)) / norm(near * (1 - z))
        <= a_lower ** (-multiplicity)
        < Fraction(1, 4 ** (order + 1)),
    )


def parameter_bounds(checks: Checker) -> None:
    """Use integer bit bounds; never form exponential-size window data."""
    for n in (11, 16, 20, 32):
        k, depth = 1 << n, n + 6
        order = (16 * k + depth - 1) // depth
        degree = 5 * order // 8
        den = 3**depth
        exponent = den.bit_length() - 3
        x = 1 << exponent
        multiplicity = (2 * order + 2 + exponent - 1) // exponent
        columns, equations = degree - multiplicity + 1, order - degree - 1
        # J+1>2^lower_log_j, while 2VB+1<2^upper_log_image.
        lower_log_j = (order // 4) * (den.bit_length() - 1)
        upper_log_b = order - 1 + multiplicity * (den + x - 1).bit_length()
        upper_log_image = (2 * columns + 1).bit_length() + upper_log_b
        lost = equations * upper_log_image // lower_log_j
        dimension = columns - equations - lost
        checks.check(
            f'n={n}: exact mask and scale conditions',
            columns > 0
            and 8 * x > den > 4 * x
            and exponent * multiplicity >= 2 * order + 2,
        )
        checks.check(
            f'n={n}: explicit exponential price bound',
            columns.bit_length() + upper_log_b <= 6 * order
            and columns.bit_length() + upper_log_b + degree + 1 <= 7 * order,
        )
        checks.check(
            f'n={n}: conservative box-count inequality',
            (lost + 1) * lower_log_j > equations * upper_log_image,
        )
        if n >= 16:
            checks.check(f'n={n}: positive certified bad dimension', dimension > 0)


def rational_series(p: fmpz_poly, q: fmpz_poly, count: int) -> list[Fraction]:
    """Compute Taylor coefficients of a denominator nonzero at zero."""
    result = []
    for n in range(count):
        value = Fraction(int(p[n]))
        for j in range(1, min(n, q.degree()) + 1):
            value -= int(q[j]) * result[n - j]
        result.append(value / int(q[0]))
    return result


def delayed_controls(checks: Checker) -> None:
    """Check two specified delayed prefixes and their stable denominators."""
    z = fmpz_poly([0, 1])
    t = 2 * z**2
    point = Fraction(2**13, 3**10)
    for period1, period2 in ((5, 6), (6, 7)):
        a, b = 1 - t**period1, 1 - t**period2
        q = (1 - t) * a * b
        p = (1 + z) * a * b + z * t ** (period1 - 1) * (1 - t) * b
        p += z * t ** (period2 - 1) * (1 - t) * a
        common = p.gcd(q)
        p, q = p // common, q // common
        order = 2 * period1 * period2 - 1
        degree = 2 * (period1 + period2 - 1)
        values = rational_series(p, q, order + 1)
        label = f'delayed periods {period1},{period2}'
        checks.check(
            label + ': proper reduced degrees',
            q.degree() == degree and p.degree() < degree and p.gcd(q).degree() == 0,
        )
        checks.check(
            label + ': exact binary prefix and first failed ratio',
            values[0] == 1
            and all(values[j + 1] / values[j] in (1, 2) for j in range(order - 1))
            and values[order] / values[order - 1] == 3,
        )
        checks.check(
            label + ': contact and relative certificate',
            has_contact(
                p, q, fmpz_poly([int(value) for value in values[:order]]), order
            )
            and (1 << (order - 1)) >= 6**degree
            and abs(evaluate(q, point)) / norm(q) >= Fraction(1, 6**degree)
            and escapes(q, point, order),
        )
        checks.check(
            label + ': fixed-prefix deformation degree obstruction',
            degree + 3 * order // 8 < order,
        )
        checks.check(
            label + ': weaker pole certificate on the cofinal band',
            Fraction(749, 1000) * Fraction(27, 1000) ** degree
            > Fraction(251, 1000) ** order
            and abs(evaluate(q, BAND_POINT)) / norm(q) >= Fraction(27, 1000) ** degree
            and escapes(q, BAND_POINT, order),
        )


def compose(poly: fmpz_poly, argument: fmpz_poly) -> fmpz_poly:
    """Substitute a polynomial by exact Horner arithmetic."""
    result = fmpz_poly([])
    for value in reversed(coefficients(poly)):
        result = result * argument + value
    return result


def block_inflation_controls(checks: Checker) -> None:
    """Apply specified substitutions to two fixed inputs, with no search."""
    data = json.loads((WINDOW_ASSETS / 'witnesses.json').read_text())
    controls = data['sign_controls']
    checks.check(
        'block inputs: the two retained degree/contact pairs',
        [(row['r'], row['valid_length']) for row in controls] == [(5, 10), (8, 18)],
    )
    z = fmpz_poly([0, 1])
    for row in controls:
        p, q = fmpz_poly(row['P']), fmpz_poly(row['Q'])
        degree, order = row['r'], row['valid_length']
        old = rational_series(p, q, order + 1)
        identities, bounds, failures = [], [], []
        for block in (2, 3, 5):
            for bits in (
                [0] * (block - 1),
                [1] * (block - 1),
                [j % 2 for j in range(block - 1)],
            ):
                prefix = [0]
                for bit in bits:
                    prefix.append(prefix[-1] + bit)
                total = prefix[-1]
                multiplier = fmpz_poly([1 << power for power in prefix])
                argument = (1 << total) * z**block
                new_p = multiplier * compose(p, argument)
                new_q = compose(q, argument)
                divisor = new_p.gcd(new_q)
                new_p, new_q = new_p // divisor, new_q // divisor
                length = block * order
                values = rational_series(new_p, new_q, length + 1)
                expected = [
                    old[i] * (1 << (total * i + prefix[j]))
                    for i in range(order + 1)
                    for j in range(block)
                ][: length + 1]
                identities.append(values == expected)
                bounds.append(
                    new_p.degree() < new_q.degree()
                    and new_q.degree() >= block * (degree - 1) + 1
                    and 3 * length < 8 * new_q.degree()
                )
                failures.append(
                    all(values[j + 1] / values[j] in (1, 2) for j in range(length - 1))
                    and values[length] / values[length - 1]
                    == old[order] / old[order - 1]
                    and values[length] / values[length - 1] not in (1, 2)
                )
        checks.check(f'degree {degree}: block coefficient identities', all(identities))
        checks.check(f'degree {degree}: reduced degree obstruction', all(bounds))
        checks.check(
            f'degree {degree}: exact first forbidden transition', all(failures)
        )


def main() -> int:
    """Run all declared controls and propagate every failed predicate."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    retained_rows(checks)
    factor_control(checks)
    parameter_bounds(checks)
    delayed_controls(checks)
    block_inflation_controls(checks)
    checks.check('root-certificate asymptotic slack is positive', 6**3 < 2**8)
    checks.check(
        'cofinal-band asymptotic slack is positive',
        27**3 * 1000**5 > 251**8,
    )
    checks.check(
        'actual n=300 evaluation point belongs to the selected band',
        (3**306).bit_length() - 3 == 482
        and Fraction(1, 8) < BAND_POINT < Fraction(251, 2000),
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
