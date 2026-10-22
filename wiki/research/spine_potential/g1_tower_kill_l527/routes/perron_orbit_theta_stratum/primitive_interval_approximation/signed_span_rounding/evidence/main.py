"""Exact controls for affordable-span rounding and signed comparison.

Default and --quick both run the full deterministic checks. Formula-defined
constant binary words and one fixed mixed binary word test every contact
coefficient, integer rounding, the joint height and width, cone loss,
normalized weight membership, and a literal integer's finite valuation.
A bounded negative fixed point guards the unbounded-depth hypothesis.
Exact Python rationals and integers, one python-flint thread; no input files
or output files, expected runtime below one second. These controls do not
prove uniform width in every affordable span or an infinite orbit result.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise
from math import comb

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
Z = fmpz_poly([0, 1])


def norm(poly: fmpz_poly) -> Fraction:
    """Return the weighted coefficient norm at radius one half."""
    return sum((Fraction(abs(int(a)), 2**j) for j, a in enumerate(poly)), Fraction(0))


def value(poly: fmpz_poly, q: Fraction) -> Fraction:
    """Evaluate a polynomial exactly by Horner's rule."""
    result = Fraction(0)
    for a in reversed(list(poly)):
        result = result * q + int(a)
    return result


def height(*polys: fmpz_poly) -> int:
    """Return joint integer coefficient height."""
    return max(abs(int(a)) for poly in polys for a in poly)


def nearest(number: Fraction) -> int:
    """Use floor(number+1/2), including for negative numbers."""
    return (2 * number.numerator + number.denominator) // (2 * number.denominator)


def bernstein(poly: fmpz_poly, cap: int) -> list[int]:
    """Change to z^j(1-2z)^(cap-j) coordinates by the exact triangular map."""
    return [
        sum(int(poly[i]) * comb(cap - i, j - i) * 2 ** (j - i) for i in range(j + 1))
        for j in range(cap + 1)
    ]


def check_constant(check: Checker, order: int, cap: int, q: Fraction) -> None:
    """Round in the cap-dimensional span of (z^i,(1-z)z^i)."""
    label = f'constant {order}/{cap}'
    series = fmpz_poly([1] * order)
    p_star = (1 - 2 * Z) ** (cap - 1)
    q_star = (1 - Z) * p_star
    denominator_norm = norm(q_star)
    gamma = Fraction(1, 4**cap)
    scale = 8 * cap * 4**cap
    coefficients = [Fraction(scale * int(a), 1) / denominator_norm for a in p_star]
    rounded = [nearest(a) for a in coefficients]
    p = fmpz_poly(rounded)
    q_poly = (1 - Z) * p
    check.check(
        label + ': target contact', not (q_star * series - p_star).truncate(order)
    )
    check.check(
        label + ': target is in Bernstein cone', min(bernstein(q_star, cap)) >= 0
    )
    check.check(
        label + ': normalized target width',
        abs(value(q_star, q)) >= gamma * denominator_norm,
    )
    check.check(
        label + ': each coefficient rounding error',
        all(
            abs(a - b) <= Fraction(1, 2)
            for a, b in zip(coefficients, rounded, strict=True)
        ),
    )
    check.check(
        label + ': rounded exact contact', not (q_poly * series - p).truncate(order)
    )
    check.check(label + ': degree cap', max(p.degree(), q_poly.degree()) <= cap < order)
    check.check(
        label + ': resulting width', abs(value(q_poly, q)) > gamma * norm(q_poly) / 2
    )
    check.check(
        label + ': full coefficient price',
        height(p, q_poly) <= 10 * cap * 2 ** (3 * cap),
    )
    check.check(
        label + ': finite numerator estimate', abs(value(p, q)) < 2 * norm(q_poly)
    )
    check.check(
        label + ': comparison size', abs(value(p, q) / value(q_poly, q)) < 4 / gamma
    )
    check.check(
        label + ': numerator mutation breaks contact',
        bool((q_poly * series - p - 1).truncate(order)),
    )
    if cap == 2:
        check.check('cone loss: exact rounded numerator', p == fmpz_poly([85, -171]))
        check.check(
            'cone loss: negative Bernstein coordinate',
            bernstein(q_poly, cap) == [85, 84, -1],
        )
    else:
        epsilon = (2 * q) ** order / (1 - 2 * q)
        check.check(
            'large span: strict relative escape fails',
            abs(value(q_poly, q)) <= epsilon * norm(q_poly),
        )
        check.check('large span: dimension is the full cap', cap == 53)


def check_weight_and_literal(check: Checker) -> None:
    """Verify a mixed binary row, its actual integer weights, and literal loss."""
    coefficients = [1, 1, 1, 2, 2, 2, 4, 8, 16, 32, 32]
    order, cap = len(coefficients), 6
    series = fmpz_poly(coefficients)
    p = fmpz_poly([0, 1, -1, -1, 0, -2, -2])
    q_poly = Z - 2 * Z**2
    check.check(
        'mixed word: all ratios binary',
        all(b in (a, 2 * a) for a, b in pairwise(coefficients)),
    )
    check.check('mixed word: exact contact', not (q_poly * series - p).truncate(order))
    check.check('mixed word: height two', height(p, q_poly) == 2)
    weights = [coefficients[cap + 1 - j] * int(q_poly[j]) for j in range(cap + 1)]
    check.check('weights: exact vector', weights == [0, 4, -4, 0, 0, 0, 0])
    for h in range(order - cap - 1):
        ratios = [
            Fraction(coefficients[cap + 1 + h - j], coefficients[cap + 1 - j])
            for j in range(cap + 1)
        ]
        check.check(
            f'weights: integral row {h}', all(a.denominator == 1 for a in ratios)
        )
        check.check(
            f'weights: contact row {h}',
            sum(a * w for a, w in zip(ratios, weights, strict=True)) == 0,
        )
    scalar = coefficients[cap + 1]
    lifted = [
        Fraction(scalar * weights[j], coefficients[cap + 1 - j]) for j in range(cap + 1)
    ]
    check.check(
        'weights: conversion is the stated scalar',
        lifted == [scalar * int(q_poly[j]) for j in range(cap + 1)],
    )
    check.check('weights: scalar price', scalar <= 2 ** (cap + 1))
    depth, den, x = 6, 3**6, 2**7
    q = Fraction(x, den)
    u = Fraction(2**depth, den)
    gamma = Fraction(1, 4**cap)
    check.check('mixed word: cone width', value(q_poly, q) >= gamma * norm(q_poly))
    check.check(
        'weights: width unchanged',
        value(scalar * q_poly, q) / norm(scalar * q_poly)
        == value(q_poly, q) / norm(q_poly),
    )
    # Tail zero defines a finite rational cylinder, not an infinite realizer.
    y = -(1 - u) * value(series, q)
    p_h = den**cap * value(p, q)
    q_h = den**cap * value(q_poly, q)
    literal = y.denominator * (den - 2**depth) * p_h + y.numerator * den * q_h
    xi = -(1 - u) * value(p, q) / value(q_poly, q)
    check.check(
        'literal: homogenized coordinates integral',
        p_h.denominator == q_h.denominator == 1,
    )
    check.check('literal: integer form', literal.denominator == 1)
    check.check(
        'literal: comparison identity',
        literal == y.denominator * den ** (cap + 1) * value(q_poly, q) * (y - xi),
    )
    check.check('literal: full precision retained', literal.numerator % x**order == 0)
    check.check('literal: finite cylinder non-equality', literal != 0)
    check.check(
        'literal: stated size bound',
        abs(literal)
        <= 4
        * max(abs(y.numerator), y.denominator)
        * height(p, q_poly)
        * den ** (cap + 1),
    )
    check.check(
        'literal: mutation loses precision', (literal.numerator + 1) % x**order != 0
    )


def check_depth_boundary(check: Checker) -> None:
    """A fixed-depth rational model must not become an excluded orbit."""
    depth, den, x = 6, 3**6, 2**7
    q, u = Fraction(x, den), Fraction(2**depth, den)
    y = -Fraction(den - 2**depth, den - x)
    check.check('bounded model: exact value', y == -Fraction(665, 601))
    check.check('bounded model: affine identity', (y + 1 - u) / q == y)
    check.check('bounded model: inside nonescaping interval', -2 < y < 0)
    check.check(
        'bounded model: denominator exceeds depth threshold', y.denominator > 2**depth
    )
    check.check(
        'bounded model: exact depth',
        (y + 1).numerator % 2**depth == 0 and (y + 1).numerator % 2 ** (depth + 1) != 0,
    )
    check.check('bounded model: comparison can equal literal', -(1 - u) / (1 - q) == y)
    for initial in (Fraction(1, 3), Fraction(-7, 3)):
        rho = lambda v: max(v, -v - 2, Fraction(0))
        following = (initial + 1 - u) / q
        check.check(
            f'signed expansion {initial}',
            rho(following) >= rho(initial) / q > 2 * rho(initial),
        )


def main() -> int:
    """Run the full exact controls in every CLI mode."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    check_constant(check, 4, 2, Fraction(1, 5))
    check_constant(check, 86, 53, Fraction(2**17, 3**12))
    check_weight_and_literal(check)
    check_depth_boundary(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
