"""Exact finite controls for the positive-generator construction.

The default and --quick have identical coverage: the complete retained
64-coefficient binary row; formula-defined periodic and three-run words at
M=64 and the actual n=11 scale; an affordable integral-square failure at
n=11; both uniform margin constants; and the explicitly nonbinary
continuous-ratio dual at M=64. Arithmetic is integral
or rational with one python-flint thread. No optimizer or discovery search
is used, no files are written, and finite success gives no uniform supplier.

Run from the repository root with the prepared environment:
uv run --no-sync python -B -O <this path>
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import pairwise
from math import comb, gcd
from pathlib import Path

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
ASSETS = Path(__file__).resolve().parent / 'assets'
Z = fmpz_poly([0, 1])
BAND = Fraction(251, 2000)


def coefficients(poly: fmpz_poly) -> list[int]:
    """Return increasing-degree integer coefficients."""
    return [int(x) for x in poly.coeffs()]


def value(poly: fmpz_poly, point: Fraction) -> Fraction:
    """Use rational Horner evaluation."""
    result = Fraction(0)
    for x in reversed(coefficients(poly)):
        result = result * point + x
    return result


def norm(poly: fmpz_poly) -> Fraction:
    """Return the contact remainder's weighted coefficient norm."""
    return sum(
        (Fraction(abs(x), 2**j) for j, x in enumerate(coefficients(poly))), Fraction(0)
    )


def height(*polys: fmpz_poly) -> int:
    """Return the joint integer height."""
    return max(abs(x) for poly in polys for x in coefficients(poly))


def contact(p: fmpz_poly, q: fmpz_poly, values: list[int]) -> bool:
    """Check every contact coefficient, not a sampled tail."""
    return (q * fmpz_poly(values) - p).truncate(len(values)) == 0


def escape(q: fmpz_poly, point: Fraction, order: int) -> bool:
    """Check the full relative inequality at the stated contact."""
    return abs(value(q, point)) > norm(q) * (2 * point) ** order / (1 - 2 * point)


def prefix_coordinates(q: fmpz_poly, degree: int, gamma: int) -> list[int]:
    """Coordinates in z^j(1-gamma z), z^L."""
    values = []
    previous = 0
    for j in range(degree + 1):
        previous = gamma * previous + int(q[j])
        values.append(previous)
    return values


def bernstein_coordinates(q: fmpz_poly, degree: int) -> list[int]:
    """Exact degree-L coordinates in z^j(1-4z)^(L-j).

    Keep sparse input support; the actual-scale controls have only a few
    nonzero denominator coefficients. No dense quadratic polynomial sum
    is needed for those controls.
    """
    support = [(i, x) for i, x in enumerate(coefficients(q)) if x]
    return [
        sum(x * comb(degree - i, j - i) * 4 ** (j - i) for i, x in support if i <= j)
        for j in range(degree + 1)
    ]


def margins(check: Checker) -> None:
    """Check exact constants behind both uniform estimates."""
    a, b = Fraction(251, 1000), Fraction(83, 500)
    check.check(
        'prefix endpoint constant', Fraction(27, 251) == (1 - 7 * BAND) / (9 * BAND)
    )
    check.check(
        'prefix factor-two margin at contact gap three',
        Fraction(20223, 251000) > 2 * a**3,
    )
    check.check('Bernstein margin per eight contacts', b**5 > 7 * a**8)
    check.check(
        'Bernstein factor-two margin at M=64',
        Fraction(1000, 749) / 7**8 < Fraction(1, 2),
    )
    for order in (64, 1928):
        degree = 5 * order // 8
        epsilon = a**order / (1 - a)
        check.check(
            f'M={order}: both cone bounds beat twice the error',
            min(Fraction(27, 251) * a**degree, b**degree) > 2 * epsilon,
        )


def retained_row(check: Checker) -> None:
    """Recheck the coprime row in both new cones but outside the old one."""
    data = json.loads((ASSETS / 'positive_row.json').read_text())
    order, degree = data['M'], data['L']
    bits = data['bits']
    check.check(
        'retained domain and complete word',
        (order, degree) == (64, 40)
        and len(bits) == order - 1
        and set(bits) <= {'0', '1'},
    )
    values = [1]
    for bit in bits:
        values.append(values[-1] << int(bit))
    p, q = fmpz_poly(data['P']), fmpz_poly(data['Q'])
    check.check(
        'retained row: degree and complete contact',
        max(p.degree(), q.degree()) <= degree and contact(p, q, values),
    )
    check.check(
        'retained row: primitive pair with no polynomial cancellation',
        gcd(int(p.content()), int(q.content())) == 1 and p.gcd(q).degree() == 0,
    )
    check.check(
        'retained row: explicit finite price',
        height(p, q) <= (3**10) ** (order // 4) * 2 ** (11 * order),
    )
    prefix = prefix_coordinates(q, degree, 7)
    bernstein = bernstein_coordinates(q, degree)
    check.check(
        'retained row: positive prefix and Bernstein coordinates',
        min(prefix) > 0 and min(bernstein) > 0,
    )
    rebuilt_prefix = (
        sum((prefix[j] * Z**j * (1 - 7 * Z) for j in range(degree)), fmpz_poly([]))
        + prefix[-1] * Z**degree
    )
    rebuilt_bernstein = sum(
        (bernstein[j] * Z**j * (1 - 4 * Z) ** (degree - j) for j in range(degree + 1)),
        fmpz_poly([]),
    )
    check.check(
        'retained row: both complete basis reconstructions',
        rebuilt_prefix == q and rebuilt_bernstein == q,
    )
    check.check(
        'retained row: both integral Bernstein coordinate prices',
        max(bernstein) <= 5**degree * height(q)
        and height(q) <= 5**degree * max(bernstein),
    )
    weak_mass = sum(
        (Fraction(abs(int(q[j])), 7**j) for j in range(1, degree + 1)), Fraction(0)
    )
    check.check(
        'retained row: failure of the previous weak cone',
        int(q[0]) > 0 and weak_mass > int(q[0]),
    )
    for point in (BAND, Fraction(8192, 59049)):
        check.check(
            f'retained row: strict relative escape at {point}', escape(q, point, order)
        )
    check.check(
        'retained row: numerator mutation breaks contact', not contact(p + 1, q, values)
    )
    # All backward equations and the geometric residual are checked exactly.
    r = order - degree - 1
    newton = [
        [
            sum(comb(p, i) * (-4) ** (p - i) * values[t + i] for i in range(p + 1))
            for p in range(degree + 1)
        ]
        for t in range(1, r + 1)
    ]
    check.check(
        'retained word: every binary Newton valuation and positive relation',
        all(
            entry % values[t + p] == 0 and (entry // values[t + p]) % 2 == 1
            for t, row in enumerate(newton, 1)
            for p, entry in enumerate(row)
        )
        and all(
            sum(entry * bernstein[degree - p] for p, entry in enumerate(row)) == 0
            for row in newton
        ),
    )
    deficits = [0] + [7 * values[n - 1] - values[n] for n in range(1, order)]
    check.check(
        'retained row: every positive backward equation',
        all(
            prefix[-1] * values[t]
            == sum(prefix[degree - i] * deficits[t + i] for i in range(1, degree + 1))
            for t in range(1, r + 1)
        ),
    )
    check.check(
        'retained word: every telescoping residual',
        all(
            sum(
                (Fraction(deficits[t + i], 7**i) for i in range(1, degree + 1)),
                Fraction(0),
            )
            == values[t] - Fraction(values[t + degree], 7**degree)
            for t in range(1, r + 1)
        ),
    )
    print(
        f'retained binary row: M={order}, L={degree}, height={height(p, q).bit_length()} bits; both cones, old weak cone fails'
    )


def binary_families(check: Checker, order: int, den: int, x: int) -> None:
    """Reconstruct both exact failure families and their cheap replacements."""
    degree = 5 * order // 8
    period = order - degree - 1
    point = Fraction(x, den)
    label = f'M={order}'
    check.check(
        label + ': periodic determinant and degree gaps',
        period + degree == order - 1 and period <= degree < 2 * period,
    )
    bits = ('1' + '0' * (period - 1)) * ((order + period - 2) // period)
    values = [1]
    for bit in bits[: order - 1]:
        values.append(values[-1] << int(bit))
    a = fmpz_poly([1] + [2] * (period - 1))
    b = 1 - 2 * Z**period
    check.check(
        label + ': periodic identity and full binary contact',
        (1 - Z) * a == b + Z and contact(a, b, values),
    )
    check.check(
        label + ': periodic primitive cheap pair',
        a.gcd(b).degree() == 0 and height(a, b) == 2,
    )
    check.check(
        label + ': reciprocal has the Eisenstein coefficients',
        coefficients(Z**period - 2) == [-2] + [0] * (period - 1) + [1],
    )
    check.check(
        label + ': no square generator can share the positive root',
        degree // 2 < period,
    )
    check.check(
        label + ': periodic replacement in both cones',
        min(prefix_coordinates(b, degree, 7)) > 0
        and min(bernstein_coordinates(b, degree)) > 0,
    )
    check.check(
        label + ': periodic relative escape at prescribed point and band',
        escape(b, point, order) and escape(b, BAND, order),
    )
    h = (order + 1) // 3
    values = [1 if n <= h else 2 ** min(n - h, h) for n in range(order)]
    g = 1 + 2**h * Z**h
    p = (1 - 2 * Z) * g + Z ** (h + 1)
    q = (1 - Z) * (1 - 2 * Z) * g
    check.check(
        label + ': three-run determinant degree gap',
        h == (order - 1 + 2) // 3 and h + 2 <= degree and h + 2 + degree < order,
    )
    check.check(
        label + ': three-run literal binary ratios and contact',
        all(v in (u, 2 * u) for u, v in pairwise(values)) and contact(p, q, values),
    )
    check.check(
        label + ': three-run primitive pair and two roots',
        p.gcd(q).degree() == 0
        and value(q, Fraction(1, 2)) == value(q, Fraction(1)) == 0,
    )
    functional = [2 ** (degree + 1 - j) - 1 for j in range(degree + 1)]
    check.check(
        label + ': critical cone strict dual on every generator',
        functional[-1] == 1
        and all(functional[j] - 2 * functional[j + 1] == 1 for j in range(degree)),
    )
    support = [(i, value) for i, value in enumerate(coefficients(q)) if value]
    check.check(
        label + ': dual annihilates every permitted polynomial multiple',
        all(
            sum(value * functional[j + i] for i, value in support) == 0
            for j in range(degree - q.degree() + 1)
        ),
    )
    check.check(
        label + ': three-run replacement belongs to both cones',
        min(prefix_coordinates(q, degree, 7)) > 0
        and min(bernstein_coordinates(q, degree)) > 0,
    )
    check.check(
        label + ': three-run price and full relative escape',
        height(p, q) <= 3 * 2**h and escape(q, point, order) and escape(q, BAND, order),
    )
    print(
        f'{label}: periodic p={period} and three-run h={h}; exact failures and cheap primitive relative replacements'
    )


def nonbinary_dual(check: Checker) -> None:
    """Check the precise limitation of ratio bounds and a small residual."""
    order, degree = 64, 40
    scale = 2 ** (4 * order + 10)
    rho, omega = BAND - Fraction(1, scale), Fraction(128, scale)
    values = [Fraction(1)] + [1 + omega / rho ** (n - 1) for n in range(1, order)]
    check.check(
        'continuous control: nonbinary despite ratio bounds',
        values[1] not in (1, 2) and all(u <= v <= 2 * u for u, v in pairwise(values)),
    )
    f = [values[i + 2] - values[i + 1] for i in range(degree + 1)]
    check.check(
        'continuous control: exact two-row functional',
        all(f[i] == omega * (1 / rho - 1) / rho**i for i in range(degree + 1)),
    )
    check.check(
        'continuous control: strict prefix dual',
        f[0] > 0 and all(f[i] > 7 * f[i - 1] for i in range(1, degree + 1)),
    )
    differences = f
    good = True
    for p in range(degree + 1):
        good = (
            good and differences[0] == f[0] * (1 / rho - 4) ** p and differences[0] > 0
        )
        differences = [v - 4 * u for u, v in pairwise(differences)]
    check.check('continuous control: every Bernstein dual difference', good)
    r = order - degree - 1
    residuals = [
        Fraction(values[t + degree], 7**degree) / values[t] for t in range(1, r + 1)
    ]
    check.check(
        'continuous control: exponentially small residual coexists with strict dual',
        all(0 < value <= Fraction(2, 7) ** degree for value in residuals),
    )


def square_margin_control(check: Checker) -> None:
    """Global positivity of an affordable square need not give relative width."""
    order, degree, den, x = 1928, 1205, 3**17, 2**24
    exponent = x.bit_length() - 1
    h = (order + exponent) // exponent
    factor = fmpz_poly([1 - x, den]) ** (2 * h)
    p, q = (1 - Z) * factor, (1 - Z) ** 2 * factor
    point = Fraction(x, den)
    check.check(
        'global square: actual degree and complete constant-word contact',
        q.degree() == 2 * h + 2 <= degree and contact(p, q, [1] * order),
    )
    check.check(
        'global square: literal integral square',
        q == ((1 - Z) * fmpz_poly([1 - x, den]) ** h) ** 2,
    )
    check.check(
        'global square: exact evaluation and norm',
        value(q, point) == (1 - point) ** 2
        and norm(q) == Fraction(9, 4) * (Fraction(den, 2) + x - 1) ** (2 * h),
    )
    check.check(
        'global square: failure of strict relative escape', not escape(q, point, order)
    )
    check.check(
        'global square: small explicit height',
        height(p, q) <= 4 * (den + x) ** (2 * h) and height(p, q) ** 4 < den**order,
    )
    common = p.gcd(q)
    rp, rq = p // common, q // common
    check.check(
        'global square: exact common-factor repair',
        rp * (1 - Z) == rq and rp.degree() == 0,
    )
    check.check(
        'global square: repaired primitive contact and escape',
        contact(rp, rq, [1] * order) and escape(rq, point, order),
    )


def main() -> int:
    """Run all controls; false predicates remain failures under Python -O."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    margins(check)
    retained_row(check)
    binary_families(check, 64, 3**10, 2**13)
    n = 11
    den = 3 ** (n + 6)
    order = (16 * 2**n + n + 5) // (n + 6)
    check.check(
        'actual shifted-window parameters',
        (order, 5 * order // 8, den.bit_length() - 3) == (1928, 1205, 24),
    )
    binary_families(check, order, den, 2 ** (den.bit_length() - 3))
    nonbinary_dual(check)
    square_margin_control(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
