"""Exact affine words and every unhalved production, in application order."""

from fractions import Fraction as F
from functools import lru_cache

from .checks import require

P = (1, 2, 1, 2, 2)
Q = (1, 2, 1, 2, 1, 2, 2)
T = (F(16, 3), F(-4, 3))


def word(digits):
    return tuple(map(int, digits))


def compose(f, g):
    """f after g."""
    a, b = f
    p, q = g
    return a * p, a * q + b


def value(f, x):
    return f[0] * x + f[1]


def inverse(f):
    return 1 / f[0], -f[1] / f[0]


@lru_cache(None)
def data(w, multiplier=3, constant=1):
    a, b = F(1), F(0)
    productions = []
    for exponent in w:
        require(exponent > 0, "positive exponent")
        productions.append((multiplier * a, multiplier * b + constant))
        a, b = multiplier * a / 2**exponent, (multiplier * b + constant) / 2**exponent
    n, total = len(w), sum(w)
    numerator = b * 2**total
    require(numerator.denominator == 1, "integral word numerator")
    return n, total, int(numerator), 2**total - multiplier**n, a, b, tuple(productions)


def affine(w, multiplier=3, constant=1):
    return data(w, multiplier, constant)[4:6]


def fixed(w, multiplier=3, constant=1):
    _, _, numerator, denominator, *_ = data(w, multiplier, constant)
    return F(numerator, denominator)


def productions(w, entry=(F(1), F(0))):
    return [compose(line, entry) for line in data(w)[6]]


def dominates(envelope, lines, left, label):
    for j, line in enumerate(lines):
        require(envelope[0] >= line[0], (label, j, "slope"))
        require(value(envelope, left) >= value(line, left), (label, j, "endpoint"))


def six_core(integer):
    require(integer > 0, "positive denominator")
    for prime in (2, 3):
        while integer % prime == 0:
            integer //= prime
    return integer


def cycle(w, multiplier=3, constant=1):
    start = fixed(w, multiplier, constant)
    current, labels = start, []
    for exponent in w:
        labels.append(current)
        production = multiplier * current + constant
        numerator = abs(production.numerator)
        require(
            numerator > 0 and production.denominator % 2 == 1,
            "native rational production",
        )
        require(
            (numerator & -numerator).bit_length() - 1 == exponent,
            "exact native valuation",
        )
        current = production / 2**exponent
    require(current == start, "cyclic closure")
    return labels, max(multiplier * x + constant for x in labels)
