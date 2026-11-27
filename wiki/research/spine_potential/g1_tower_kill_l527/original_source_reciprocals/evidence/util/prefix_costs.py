"""Exact polynomial and full-pole cost helpers for finite prefix controls.

These helpers return exact data and use the owner's Checker obligations. They
neither choose a new source nor write files. Floating logarithms are display only.
"""

from fractions import Fraction as F
from math import gcd, inf, lcm, log2, prod

from .checking import require
from .lower_moments import evaluate, mul, primitive, residues_for_numerator


def power(p, degree):
    result = [1]
    for _ in range(degree):
        result = mul(result, p)
    return result


def scaled(p, weight):
    return [weight * coefficient for coefficient in p]


def logq(value):
    """Display an exact nonzero rational; no obligation uses this logarithm."""
    value = abs(F(value))
    return log2(value.numerator) - log2(value.denominator)


def vp(value, prime):
    """Rational valuation, with infinity used only for a zero in a minimum."""
    value = abs(F(value))
    if not value:
        return inf
    order = 0
    numerator, denominator = value.numerator, value.denominator
    while numerator % prime == 0:
        numerator //= prime
        order += 1
    while denominator % prime == 0:
        denominator //= prime
        order -= 1
    return order


def full_lift(fixture, numerator):
    """Return minimal all-prime pole multiplier, residues, image and kappa.

    The integer-pole LCM construction is checked against the owner's separate
    rational-residue construction and its original-source numerator identity.
    No leading coefficient, odd content or original prefix is discarded.
    """
    k, degree = len(fixture["Q"]) - 1, len(numerator) - 1
    require(0 <= degree <= k, "full lift: numerator degree fits complete pole set")
    h = lcm(*(q.denominator for q in fixture["Q"]))
    poles = [h * q for q in fixture["Q"]]
    require(all(q.denominator == 1 for q in poles), "full lift: integral scaled poles")
    poles = [q.numerator for q in poles]
    transformed, content = primitive(
        [coefficient * h ** (degree - j) for j, coefficient in enumerate(numerator)]
    )
    products = [
        prod(a - b for j, b in enumerate(poles) if i != j) for i, a in enumerate(poles)
    ]
    values = [evaluate(transformed, -a) for a in poles]
    require(
        all(value.denominator == 1 for value in values),
        "full lift: integral pole values",
    )
    multiplier = lcm(
        *(
            abs(p) // gcd(abs(p), abs(value.numerator))
            for p, value in zip(products, values)
        )
    )
    rational_residues = [
        multiplier * value / ((-1) ** k * product)
        for product, value in zip(products, values)
    ]
    require(
        all(value.denominator == 1 for value in rational_residues),
        "full lift: every residue integral before conversion",
    )
    residues = [value.numerator for value in rational_residues]
    require(gcd(*residues) == 1, "full lift: primitive complete residue vector")
    other_residues, kappa, image = residues_for_numerator(fixture, numerator)
    require(
        residues == other_residues,
        "full lift: all-prime LCM agrees with rational residues",
    )
    require(
        kappa == F(multiplier, h ** (k - degree) * content),
        "full lift: original-coordinate multiplier",
    )
    require(
        image
        == h
        * multiplier
        * evaluate(transformed, h * fixture["M"])
        / prod(h * fixture["M"] + a for a in poles),
        "full lift: actual-source reciprocal image",
    )
    return multiplier, residues, image, kappa
