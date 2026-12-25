"""Replay the rational coefficient tests for L15100, Sections 3 to 8.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/evidence/main.py
Both modes check all eleven rows and all subintervals in a few seconds.
Use exact SymPy polynomials, Python fractions and the repository checker.
This checks the numerical comparisons, not the reduction to these tests.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise
from math import comb

from sympy import Poly, Rational, Symbol, cancel

from tools import Checker, evidence_parser


def main() -> int:
    """Clear the denominators and test every coefficient including both endpoints."""
    evidence_parser(__doc__ or 'Check the L15100 comparisons.').parse_args()
    check = Checker()
    b, c = Rational(3419, 2000), Rational(593, 100)
    lo, hi = Rational(23, 10), Rational(17, 4)
    k, price = b / (2 * (1 + b)), b * (b + 2)
    ymax = 1 - b / (c - b)
    check.check('lower bound for beta', 3**3419 < 2**5419)
    check.check(
        'coverage and upper endpoint',
        bool(ymax < Rational(595, 1000) and c - 1 / ymax < hi),
    )
    check.check('positive H', bool((1 + b) * ymax < b))
    ratio = price / (1 + b)
    check.check('width one exclusion', bool((c - 1 - ratio) ** 2 < 4 * ratio))
    check.check('lower endpoint', bool(c + b - 2 * lo > 1 and (lo - b) * (c - lo) < lo))
    check.check('slopes', bool(1 + price * ymax < c and 1 + hi < c))
    check.check(
        'preceding width',
        bool((1 + b) * (1 - ymax) > 1 and c / (b + c / (c - lo)) < 1 + b),
    )
    for x in (lo, hi):
        check.check(
            f'zero endpoint at {x}', bool(c * (1 - k) * (x - b) - (1 + b) * x < -1)
        )

    a = Symbol('A')
    v, d, q = c - a, a - b, a / c
    y, z, r = 1 / v, 1 - 1 / v, c / (b + c / v)
    f, h = (1 - k) * d, b - (1 + b) * y
    slope1, slope2 = (1 + b * y) / c, (1 + price * y) / c
    rows = [
        ((z * r * d - b) * (b * v + c), 2, 357),
        ((c * z**2 * d - b * (1 + b)) * v**2, 3, None),
        ((d - 1 - b * (1 + b) / (c * z)) * c * (v - 1), 2, None),
        (
            ((1 + b) * z * d / b - 1 - b * (1 + b) / (c * z)) * b * c * v * (v - 1),
            3,
            None,
        ),
    ]
    for u, t, degree, cut1, cut2 in [
        (0, a * q, 3, 350, None),
        (d * q, a * q, 3, 326, 334),
        (d, d + b * q, 2, 310, 317),
    ]:
        e1 = f + k * u - q - slope1 * t - y * u + (f + k * u - y * a) / 4
        e2 = f + k * u - q - slope2 * t + y * h * u
        rows.append((e1 * c**2 * v, degree, cut1))
        rows.append((e2 * c**2 * v**2, degree + 1, cut2))
    rows.append(((z * r * d - (1 + b) * q) * c * (b * v + c), 2, 311))

    for number, (expression, m, cut) in enumerate(rows, 1):
        poly = Poly(cancel(expression), a, domain='QQ')
        check.check(f'row {number} degree', poly.degree() == m)
        points = [Fraction(lo), Fraction(hi)]
        if cut is not None:
            points.insert(1, Fraction(cut, 100))
        for left, right in pairwise(points):
            # Expand each g_i (left+right*z)^i (1+z)^(m-i).
            coeffs = [Fraction(0)] * (m + 1)
            for i in range(m + 1):
                for j in range(i + 1):
                    term = (
                        Fraction(poly.nth(i)) * comb(i, j) * left ** (i - j) * right**j
                    )
                    for power in range(m - i + 1):
                        coeffs[j + power] += term * comb(m - i, power)
            check.check(
                f'row {number} on [{left}, {right}]',
                left < right and max(coeffs) < Fraction(-1, 2),
            )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
