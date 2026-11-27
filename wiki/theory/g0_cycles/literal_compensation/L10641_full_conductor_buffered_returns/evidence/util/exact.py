"""Exact affine words and complete closed cycles; no assertion is optimized away."""

from fractions import Fraction as F
from math import gcd


def require(condition, message):
    if not condition:
        raise ValueError(message)


def word(text):
    return tuple(map(int, text))


U = word("12")
P = word("1212122122")
R = word("1212212122")
Z = F(148813, 6487)
O = (F(243, 128), F(319, 128))
H = 181248


def carry(w, multiplier=3):
    """Accumulate the numerator in chronological order."""
    value, power = 0, 1
    for e in w:
        value = multiplier * value + power
        power *= 2**e
    return value


def lm(w, multiplier=3):
    return F(multiplier**len(w), 2**sum(w)), F(carry(w, multiplier), 2**sum(w))


def comp(a, b):
    return a[0] * b[0], a[0] * b[1] + a[1]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def at(a, x):
    return a[0] * x + a[1]


def inv(a):
    return 1 / a[0], -a[1] / a[0]


def prefixes(w):
    result, f = [], (F(1), F(0))
    for e in w:
        result.append(f)
        f = comp((F(3, 2**e), F(1, 2**e)), f)
    return result


def ray(f, start=Z, strict=True):
    return f[0] >= 0 and at(f, start) >= 0 and (
        not strict or f[0] > 0 or at(f, start) > 0
    )


def smooth(x):
    denominator = F(x).denominator
    for prime in (2, 3):
        while denominator % prime == 0:
            denominator //= prime
    return denominator == 1


def compositions(total, length):
    if length == 1:
        if total >= 1:
            yield (total,)
        return
    for first in range(1, total - length + 2):
        for tail in compositions(total - first, length - 1):
            yield (first,) + tail


def decode(value, length, total):
    value = F(value)
    if value.denominator != 1 or value <= 0 or value.numerator % 2 == 0:
        return None
    remainder = int(value) - 3 ** (length - 1)
    used, out = 0, []
    for i in range(1, length):
        if remainder <= 0:
            return None
        valuation = (remainder & -remainder).bit_length() - 1
        if valuation < 1:
            return None
        used += valuation
        if used > total - (length - i):
            return None
        out.append(valuation)
        remainder = (remainder >> valuation) - 3 ** (length - 1 - i)
    if remainder != 0 or used >= total:
        return None
    return tuple(out + [total - used])


def phases(w, forcing, multiplier=3, positive=True):
    determinant = 2**sum(w) - multiplier**len(w)
    require(determinant != 0, "nonzero determinant")
    seed = F(forcing * carry(w, multiplier), determinant)
    require(seed.denominator == 1, "integral closed seed")
    x, out = int(seed), []
    for e in w:
        require(e >= 1 and x % 2 == 1, "literal exponent and odd phase")
        require(not positive or x > 0, "positive phase")
        out.append(x)
        numerator = multiplier * x + forcing
        require(numerator % 2**e == 0, "every incident equation")
        x = numerator // 2**e
    require(x == seed, "complete seam")
    return out


def period(w):
    return next(d for d in range(1, len(w) + 1) if len(w) % d == 0 and w == w[:d] * (len(w) // d))


def expand(text):
    require(set(text) <= {"P", "u"}, "source packet alphabet")
    return sum((P if letter == "P" else U for letter in text), ())


def native(w):
    determinant = 2**sum(w) - 3**len(w)
    numerator = carry(w)
    require(determinant > 0, "positive native forcing")
    admission = gcd(determinant, numerator)
    forcing = determinant // admission
    return determinant, numerator, admission, forcing, phases(w, forcing)


def fixture(record, chart=None, lower=True):
    source, target = tuple(record["source"]), tuple(record["target"])
    d, n, g, b, xs = native(source)
    nt = carry(target)
    require((len(source), sum(source)) == (len(target), sum(target)), "equal original counts")
    require(str(g) == str(record["G"]) and str(b) == record["forcing"], "original full G and forcing")
    require(nt % g == 0, "every cancelled factor, with multiplicity")
    if chart is not None:
        require(nt == chart[0] * n + chart[1] * d, "whole chart identity")
    ys = phases(target, b)
    require((max(ys) < max(xs)) == lower, "full original maximum comparison")
    require(str(max(xs)) == record["source_max"] and str(max(ys)) == record["target_max"], "retained exact maxima")
    require(F(max(ys), max(xs)) == F(record["ratio"]), "retained exact ratio")
    require(period(source) == record["source_period"] and period(target) == record["target_period"], "original primitive periods")
    return len(target)
