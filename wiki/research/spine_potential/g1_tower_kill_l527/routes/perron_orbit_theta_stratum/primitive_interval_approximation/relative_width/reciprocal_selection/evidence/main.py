"""Exact controls for reciprocal numerator selection.

The default and --quick have identical coverage. Check a complete retained
M=64 binary row, formula-defined strict-enlargement rows at M=64 and the
actual n=11 scale, the three-run failure of nonnegative numerators, and a
separate rational nonbinary control. The inverse coefficient bound is
checked on one complete 63-transition word and on the retained row.

Integer and rational arithmetic only, one python-flint thread. No search,
optimizer, private input, cached success or file write is used. Finite
checks do not establish uniform affordable selection.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import pairwise
from math import gcd
from pathlib import Path

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
ASSETS = Path(__file__).resolve().parent / 'assets'
Z = fmpz_poly([0, 1])
BAND = Fraction(251, 2000)
INVERSE_WORD = '110111100111000000110110011111100000100110101100111011101100000'


def coefficients(poly: fmpz_poly) -> list[int]:
    """Return all integer coefficients in increasing degree."""
    return [int(x) for x in poly.coeffs()]


def value(poly: fmpz_poly, point: Fraction) -> Fraction:
    """Evaluate by exact rational Horner iteration."""
    result = Fraction(0)
    for x in reversed(coefficients(poly)):
        result = result * point + x
    return result


def norm(poly: fmpz_poly) -> Fraction:
    """Return the weighted coefficient norm."""
    return sum(
        (Fraction(abs(x), 2**j) for j, x in enumerate(coefficients(poly))), Fraction(0)
    )


def height(*polys: fmpz_poly) -> int:
    """Return the joint integer coefficient height."""
    return max(abs(x) for poly in polys for x in coefficients(poly))


def binary_coefficients(bits: str) -> list[int]:
    """Expand every literal binary transition."""
    values = [1]
    for bit in bits:
        values.append(values[-1] << int(bit))
    return values


def inverse(values: list[int]) -> list[int]:
    """Invert a unit-constant integer series through its whole prefix."""
    result = [1]
    for n in range(1, len(values)):
        result.append(-sum(values[j] * result[n - j] for j in range(1, n + 1)))
    return result


def prefix(poly: fmpz_poly, degree: int) -> list[int]:
    """Coordinates in the degree-L scaled-prefix basis."""
    result = []
    previous = 0
    for j in range(degree + 1):
        previous = 7 * previous + int(poly[j])
        result.append(previous)
    return result


def contact(p: fmpz_poly, q: fmpz_poly, values: list[int]) -> bool:
    """Check every coefficient through the stated contact order."""
    return (q * fmpz_poly(values) - p).truncate(len(values)) == 0


def escape(q: fmpz_poly, point: Fraction, order: int, factor: int = 1) -> bool:
    """Check a positive, not merely absolute, relative margin."""
    return value(q, point) > factor * norm(q) * (2 * point) ** order / (1 - 2 * point)


def reciprocal_checks(check: Checker, bits: str, label: str) -> list[int]:
    """Check the renewal proof's exact coefficient identities."""
    values = binary_coefficients(bits)
    order = len(values)
    g = inverse(values)
    s = [0] + [2 * values[n - 1] - values[n] for n in range(1, order)]
    renew = inverse([1] + [-x for x in s[1:]])
    check.check(label + ': literal binary input', set(bits) <= {'0', '1'})
    check.check(
        label + ': all renewal and inverse bounds',
        all(0 <= x <= 2**n for n, x in enumerate(renew))
        and all(abs(x) <= 2**n for n, x in enumerate(g)),
    )
    check.check(
        label + ': reciprocal identity through the whole prefix',
        (fmpz_poly(g) * fmpz_poly(values)).truncate(order) == 1
        and all(
            g[n] == renew[n] - (2 * renew[n - 1] if n else 0) for n in range(order)
        ),
    )
    check.check(
        label + ': every telescoping normalized deficit',
        all(
            sum((Fraction(s[j], 2**j) for j in range(1, n + 1)), Fraction(0))
            == 1 - Fraction(values[n], 2**n)
            for n in range(order)
        ),
    )
    return g


def margin_constants(check: Checker) -> None:
    """Check the uniform proof's numerical inequalities exactly."""
    theta = 2 * BAND
    check.check(
        'numerator cone constant',
        Fraction(27, 251) == (1 - 7 * BAND) / (9 * BAND),
    )
    check.check(
        'error comparison prefactor',
        Fraction(251, 27) / (1 - theta) < 15 and theta < Fraction(1, 3),
    )
    check.check('initial eight-contact block', Fraction(1065, 3**24) < Fraction(1, 8))
    check.check(
        'all later eight-contact blocks decrease',
        Fraction(79, 71 * 27) < 1,
    )
    check.check('real extension upper bound', 1 / (1 - theta) < Fraction(3, 2))
    check.check('factor-two conclusion', Fraction(7, 12) / Fraction(1, 8) > 2)
    eta = Fraction(27, 1000)
    check.check(
        'primitive numerator root endpoint',
        (Fraction(1, 7) - BAND) / (Fraction(1, 7) + Fraction(1, 2)) == eta,
    )
    check.check('primitive numerator root exponent', 27**3 * 1000**5 > 251**8)
    r = 1928 - 1205 - 1
    check.check(
        'primitive numerator numerical certificate at M=1928 and E=0',
        (1 - theta) * eta**r > 4 * (r + 1) * theta**1928,
    )
    for order in (64, 1928):
        degree = 5 * order // 8
        check.check(
            f'M={order}: full numerator margin comparison',
            Fraction(251, 27) * (degree + 1) * theta ** (order - degree) / (1 - theta)
            < Fraction(1, 8),
        )


def enlarged_row(order: int) -> tuple[str, fmpz_poly, fmpz_poly, fmpz_poly, fmpz_poly]:
    """Reconstruct the formula family without a discovery dependency."""
    degree = 5 * order // 8
    period = order - degree
    offset = order - 2 * period - 1
    scale = 4 * 7**order * 5**degree
    a = fmpz_poly([1] + [2] * (period - 1))
    b = 1 - 2 * Z**period
    p1 = Z**offset + Z ** (offset + 1) + 2 * Z**degree
    q1 = Z**offset - Z ** (offset + 1)
    p = scale * (1 - 7 * Z) * a + p1
    q = scale * (1 - 7 * Z) * b + q1
    bits = (('1' + '0' * (period - 1)) * ((order + period - 1) // period))[: order - 1]
    return bits, p, q, a, b


def bernstein_functional_values(degree: int, period: int) -> list[int]:
    """Scaled values of every Bernstein generator in linear many steps.

    For j<=period, C_j is [z^(period-j)](1-4z)^(degree-j)/(1-7z).
    C_j=3 C_(j+1)+binom(degree-j-1,period-j)(-4)^(period-j).
    Binomial coefficients and powers are updated once per step.
    """
    c = [0] * (degree + 1)
    choose, power, previous = 1, 1, 0
    difference = degree - period - 1
    for i in range(period + 1):
        if i:
            choose = choose * (difference + i) // i
            power *= -4
        j = period - i
        previous = 3 * previous + choose * power
        c[j] = previous
    scale = 2 * 7**period * 5**degree
    return [scale * 3 ** (degree - j) + c[j] for j in range(degree + 1)]


def strict_enlargement(check: Checker, order: int, point: Fraction) -> None:
    """Check complete contact, price, primitive status and the exact dual."""
    degree = 5 * order // 8
    period = order - degree
    offset = order - 2 * period - 1
    bits, p, q, a, b = enlarged_row(order)
    values = binary_coefficients(bits)
    label = f'M={order}: enlargement'
    eta = Fraction(1, 2 * 7**order * 5**degree)
    check.check(
        label + ': every index and transition',
        len(bits) == order - 1
        and 2 <= offset < offset + 1 < period < period + 1 <= degree
        and all(v in (u, 2 * u) for u, v in pairwise(values)),
    )
    check.check(
        label + ': exact determinant and full contact',
        q * a - p * b == 4 * Z**order
        and (1 - Z) * a == b + Z
        and max(p.degree(), q.degree()) <= degree
        and contact(p, q, values),
    )
    check.check(
        label + ': no integer or polynomial common factor',
        gcd(int(p.content()), int(q.content())) == 1 and p.gcd(q).degree() == 0,
    )
    check.check(label + ': uniform exponential height', height(p, q) < 2 ** (5 * order))
    check.check(label + ': numerator prefix membership', min(prefix(p, degree)) >= 0)
    check.check(
        label + ': two-sided norm comparison',
        norm(p) <= (degree + 1) * norm(q) and norm(q) <= (degree + 1) * norm(p),
    )
    dual = value(q, Fraction(1, 7)) + eta * prefix(q, degree)[period]
    check.check(
        label + ': explicit negative functional',
        dual
        == -4 + Fraction(6, 7 ** (offset + 1)) + eta * 6 * 7 ** (period - offset - 1)
        and dual < 0,
    )
    check.check(
        label + ': functional on every prefix generator',
        all((eta if j == period else Fraction(0)) >= 0 for j in range(degree))
        and Fraction(1, 7**degree) > 0,
    )
    check.check(
        label + ': functional on every Bernstein generator',
        min(bernstein_functional_values(degree, period)) > 0,
    )
    check.check(
        label + ': factor-two band margin and second point escape',
        escape(q, BAND, order, 2) and escape(q, point, order),
    )
    check.check(
        label + ': existing cheap period direction still works',
        contact(a, b, values)
        and height(a, b) == 2
        and min(prefix(b, degree)) > 0
        and escape(b, BAND, order, 2),
    )
    if order == 64:
        data = json.loads((ASSETS / 'reciprocal_row.json').read_text())
        check.check(
            'retained row: exact complete reconstruction',
            data['M'] == order
            and data['L'] == degree
            and data['bits'] == bits
            and data['P'] == coefficients(p)
            and data['Q'] == coefficients(q)
            and data['separating_functional']
            == {
                'point': '1/7',
                'prefix_index': period,
                'prefix_base': 7,
                'weight': str(eta),
            },
        )
        g = reciprocal_checks(check, bits, 'retained word')
        u = prefix(p, degree)
        check.check(
            'retained row: complete reciprocal contact equations',
            (p * fmpz_poly(g) - q).truncate(order) == 0
            and all(
                sum(
                    u[j] * (g[degree + t - j] - 7 * g[degree + t - j - 1])
                    for j in range(degree)
                )
                + u[degree] * g[t]
                == 0
                for t in range(1, order - degree)
            ),
        )
        check.check(
            'retained row: numerator mutation breaks contact',
            not contact(p + 1, q, values),
        )
        check.check(
            'retained row: every Bernstein functional recurrence',
            all(
                bernstein_functional_values(degree, period)[j]
                == 2 * 7**period * 5**degree * 3 ** (degree - j)
                + prefix(Z**j * (1 - 4 * Z) ** (degree - j), degree)[period]
                for j in range(degree + 1)
            ),
        )
    print(
        f'{label}; joint height {height(p, q).bit_length()} bits; complete exact checks'
    )


def three_run(check: Checker, order: int) -> None:
    """Check the all-valuation nonnegative-numerator obstruction's inputs."""
    degree = 5 * order // 8
    h = (order + 1) // 3
    values = [1 if n <= h else 2 ** min(n - h, h) for n in range(order)]
    g = 1 + 2**h * Z**h
    p = (1 - 2 * Z) * g + Z ** (h + 1)
    q = (1 - Z) * (1 - 2 * Z) * g
    label = f'M={order}: three-run'
    check.check(
        label + ': full binary contact and uniqueness degree gap',
        all(v in (u, 2 * u) for u, v in pairwise(values))
        and contact(p, q, values)
        and h + 2 <= degree
        and h + 2 + degree < order,
    )
    check.check(
        label + ': primitive numerator has a positive real zero',
        p.gcd(q).degree() == 0 and int(p[0]) == 1 and value(p, Fraction(1)) == -(2**h),
    )
    check.check(
        label + ': cheap prefix repair with the full relative margin',
        height(p, q) <= 3 * 2**h
        and min(prefix(p, degree)) > 0
        and min(prefix(q, degree)) > 0
        and escape(q, BAND, order, 2),
    )


def continuous_control(check: Checker) -> None:
    """A rational nonbinary prefix satisfying the inverse bounds but no cone."""
    order, degree = 64, 40
    u, v = 2 ** (4 * order + 7) - 1, 2 ** (4 * order + 10)
    sigma, rho = Fraction(u, v), Fraction(1, 8)
    mass = (rho - sigma) / (rho * (1 - sigma))
    values = [1 - mass + mass / sigma**n for n in range(order)]
    p = u * (1 - 8 * Z)
    q = (1 - Z) * (u - v * Z)
    g = [Fraction(1), 7 - 1 / sigma] + [
        7 * (8 - 1 / sigma) * 8 ** (n - 2) for n in range(2, order)
    ]
    check.check(
        'continuous control: positive ratios but not a binary word',
        values[0] == 1
        and 1 < values[1] < 2
        and all(Fraction(1) <= c < 1 + Fraction(1, 1024) for c in values)
        and all(a <= b < 2 * a for a, b in pairwise(values)),
    )
    check.check(
        'continuous control: complete exact rational contact',
        all(
            sum(int(q[j]) * values[n - j] for j in range(min(n, q.degree()) + 1))
            == int(p[n])
            for n in range(order)
        ),
    )
    check.check(
        'continuous control: reciprocal identity and coefficient bound',
        all(abs(c) <= 2**n for n, c in enumerate(g))
        and all(
            sum(int(p[j]) * g[n - j] for j in range(min(n, p.degree()) + 1))
            == int(q[n])
            for n in range(order)
        ),
    )
    check.check(
        'continuous control: primitive cheap pair and uniqueness gap',
        gcd(int(p.content()), int(q.content())) == 1
        and p.gcd(q).degree() == 0
        and height(p, q) < 2 ** (5 * order)
        and degree + 2 < order,
    )
    check.check(
        'continuous control: exact numerator evaluation annihilator',
        value(p, rho) == 0
        and all(rho**j * (1 - 7 * rho) > 0 for j in range(degree))
        and rho**degree > 0,
    )
    check.check(
        'continuous control: selector failure still leaves relative escape',
        abs(value(q, BAND)) > norm(q) / 3000
        and (2 * BAND) ** order / (1 - 2 * BAND) < Fraction(1, 3000),
    )


def contact_boundary(check: Checker) -> None:
    """Refute applying the numerator margin before imposing full contact."""
    order, degree = 64, 40
    p = Z ** (degree - 1) * (1 - 7 * Z)
    q = Z ** (degree - 1) * (1 - 9 * Z)
    values = [2**n for n in range(order)]
    check.check(
        'contact boundary: numerator in cone but inverse image evaluates negative',
        min(prefix(p, degree)) >= 0 and value(p, BAND) > 0 and value(q, BAND) < 0,
    )
    check.check(
        'contact boundary: missing tail equation is explicit',
        ((q * fmpz_poly(values) - p).truncate(order))[degree + 1] == -14
        and not contact(p, q, values),
    )


def main() -> int:
    """Run every exact predicate, also under Python -O."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    margin_constants(check)
    reciprocal_checks(check, INVERSE_WORD, 'inverse control')
    strict_enlargement(check, 64, Fraction(8192, 59049))
    n = 11
    den = 3 ** (n + 6)
    order = (16 * 2**n + n + 5) // (n + 6)
    check.check(
        'actual prescribed parameters',
        (order, 5 * order // 8, den.bit_length() - 3) == (1928, 1205, 24),
    )
    strict_enlargement(check, order, Fraction(2 ** (den.bit_length() - 3), den))
    three_run(check, 64)
    three_run(check, order)
    continuous_control(check)
    contact_boundary(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
