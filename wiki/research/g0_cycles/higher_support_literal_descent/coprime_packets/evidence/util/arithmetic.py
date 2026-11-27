"""Exact affine words, literal cycles and unique carry decoding."""

from fractions import Fraction as Q
from functools import lru_cache
from math import lcm


def need(ok, message):
    if not ok:
        raise ValueError(message)


def compose(f, g):
    return f[0] * g[0], f[0] * g[1] + f[1]


@lru_cache(maxsize=8192)
def lines(word, multiplier=3):
    out = [(Q(1), Q(0))]
    for e in word:
        out.append(compose((Q(multiplier, 2**e), Q(1, 2**e)), out[-1]))
    return tuple(out)


def numerator(word, multiplier=3):
    n = a = 0
    for e in word:
        n = multiplier * n + 2**a
        a += e
    return n


def phases(word, forcing=1, multiplier=3):
    d = 2 ** sum(word) - multiplier ** len(word)
    need(d != 0, 'nonzero full determinant')
    x = Q(forcing * numerator(word, multiplier), d)
    out = []
    for e in word:
        out.append(x)
        x = (multiplier * x + forcing) / 2**e
    need(x == out[0], 'full literal seam')
    return out


def primitive(word):
    for k in range(1, len(word) + 1):
        if len(word) % k == 0 and word == word[:k] * (len(word) // k):
            return k
    raise ValueError('missing primitive period')


def literal(values, word, forcing, multiplier=3):
    need(len(values) == len(word) > 0, 'literal dimensions')
    need(all(Q(x).denominator == 1 and Q(x).numerator % 2 for x in values),
         'odd integer phases')
    need(all(multiplier * x + forcing == 2**e * values[(i + 1) % len(values)]
             for i, (x, e) in enumerate(zip(values, word))), 'every literal edge')


def actual(start, multiplier, forcing):
    x, values, word = start, [], []
    for _ in range(10000):
        if x in values:
            need(x == start, 'control is purely periodic')
            return values, tuple(word)
        values.append(x)
        n = multiplier * x + forcing
        need(n != 0, 'nonzero control numerator')
        e = (abs(n) & -abs(n)).bit_length() - 1
        need(e >= 1, 'odd control phase has positive valuation')
        word.append(e)
        x = n // 2**e
    raise ValueError('control orbit limit exhausted')


def decode(n, k, a):
    """Return (word, failure); failure records the first forced obstruction."""
    n = Q(n)
    if k == a == 0 and n == 0:
        return (), None
    if k < 1 or a < k:
        return None, ('counts', k, a)
    if n.denominator != 1:
        return None, ('nonintegral carry',)
    original, n, word = n.numerator, n.numerator, []
    for rem in range(k, 1, -1):
        n -= 3 ** (rem - 1)
        if n <= 0:
            return None, ('nonpositive tail', len(word), n)
        e = (n & -n).bit_length() - 1
        if e < 1:
            return None, ('zero exponent', len(word), n)
        word.append(e)
        n >>= e
        a -= e
        if a < rem - 1:
            return None, ('exponent budget', len(word), a)
    if n != 1 or a < 1:
        return None, ('last carry', n, a)
    word.append(a)
    need(numerator(word) == original, 'decoded word reconstructs input carry')
    return tuple(word), None


def conductor(values):
    return lcm(*(x.denominator for x in values))


def core6(n):
    for p in (2, 3):
        while n and n % p == 0:
            n //= p
    return n


P = (1, 3, 4, 1, 1, 1)
PP = (2, 1, 1, 1, 1, 2, 2, 2)
U, V, R, RP, C = (2, 1), (1, 2), (1, 1, 1), (2,), (3, 1)
T, S, J = (Q(2, 9), Q(11, 9)), (Q(1), Q(2)), (Q(1, 3), Q(2, 3))
Z = Q(11, 7)


def E(n):
    return P + U * n + R


def F(n):
    return PP + V * n + RP


def G(n):
    return (4,) + (2,) * n + (1, 1)


def H(n):
    return (3,) + (2,) * (n + 1) + (1,)
