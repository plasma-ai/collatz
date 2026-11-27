"""Rational logarithm enclosures with explicit geometric remainders."""

from fractions import Fraction as Q
from functools import lru_cache
from util.checks import need


@lru_cache(None)
def log_bounds(n):
    need(n > 0, 'positive log input')
    if n == 1:
        return Q(0), Q(0)

    # log 2 and the mantissa both use t=(x-1)/(x+1)<=1/3.
    def atanh(t):
        terms = 48
        lo = 2 * sum((t ** (2 * j + 1) / Q(2 * j + 1) for j in range(terms)), Q(0))
        tail = 2 * t ** (2 * terms + 1) / (Q(2 * terms + 1) * (1 - t * t))
        return lo, lo + tail

    k = n.bit_length() - 1
    a, b = atanh(Q(1, 3))
    c, d = atanh(Q(n - 2**k, n + 2**k))
    return k * a + c, k * b + d


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale(c, a):
    return (c * a[0], c * a[1]) if c >= 0 else (c * a[1], c * a[0])


def sub(a, b):
    return add(a, scale(-1, b))


def pos(a):
    return max(Q(0), a[0]), max(Q(0), a[1])


def isum(seq):
    z = (Q(0), Q(0))
    for a in seq:
        z = add(z, a)
    return z


def logq(q):
    q = Q(q)
    return sub(log_bounds(q.numerator), log_bounds(q.denominator))


def binary_eval(n, r):
    need(n > 0 and 0 < r < 1, 'positive integer binary evaluation')
    value = Q(0)
    for b in bin(n)[2:]:
        value = r * value + int(b)
    return value
