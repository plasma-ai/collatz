"""Small exact helpers for the collision-prime and transducer attacks."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations

from tools import Checker

CHECK = Checker(quiet=True)


def need(test, text):
    if not CHECK.check(text, bool(test)):
        raise ArithmeticError(text)


def carry(w, m=3):
    r, p = 0, 1
    for a in w:
        r = m * r + p
        p <<= a
    return r


def det(w, m=3):
    return (1 << sum(w)) - m ** len(w)


def V(r):
    return (1, 1) + (2, 1) * (r - 1) + (3,)


def word(rs):
    return sum((V(r) for r in rs), ())


def period(w):
    return next(
        p
        for p in range(1, len(w) + 1)
        if len(w) % p == 0 and w == w[:p] * (len(w) // p)
    )


def cycle(w, m=3, b=1):
    d = det(w, m)
    x = start = F(b * carry(w, m), d)
    out = []
    for a in w:
        out.append(x)
        z = m * x + b
        need(z.numerator != 0 and z.denominator % 2, 'nonzero edge')
        need((abs(z.numerator) & -abs(z.numerator)) == 1 << a, 'exact valuation')
        x = z / (1 << a)
    need(x == start, 'literal return')
    return tuple(out)


def decode(x, k, a, bound=None, m=3, b=1):
    start = x
    w, xs, used = [], [], 0
    for i in range(k):
        if x.denominator % 2 == 0 or x.numerator % 2 == 0:
            return None
        if bound is not None and not 0 < x < bound:
            return None
        xs.append(x)
        z = m * x + b
        if not z:
            return None
        n = abs(z.numerator)
        e = (n & -n).bit_length() - 1
        if e < 1:
            return None
        used += e
        if used + k - i - 1 > a:
            return None
        w.append(e)
        x = z / (1 << e)
    if x != start or used != a:
        return None
    return tuple(w), tuple(xs)


@lru_cache(None)
def compositions(k, a):
    out = []
    for c in combinations(range(1, a), k - 1):
        z = (0,) + c + (a,)
        out.append(tuple(z[i + 1] - z[i] for i in range(k)))
    return tuple(out)


@lru_cache(None)
def targets(k, a):
    return tuple((t, carry(t)) for t in compositions(k, a))


def lines(w, h=(F(1), F(0)), m=3, b=1):
    s, c = h
    out = []
    for e in w:
        out.append((s, c))
        s, c = m * s / (1 << e), (m * c + b) / (1 << e)
    return out


def residue(x, p):
    need(x.denominator % p != 0, 'integral at residue prime')
    return x.numerator * pow(x.denominator, -1, p) % p


def v(n, p):
    n = abs(n)
    if n == 0:
        return 1000000
    r = 0
    while n % p == 0:
        n //= p
        r += 1
    return r


def maps(X, Y):
    dx, dy = det(X), det(Y)
    rx, ry = carry(X), carry(Y)
    nn = rx * dy - ry * dx
    if not nn:
        return
    for tx, rtx in targets(len(X), sum(X)):
        for ty, rty in targets(len(Y), sum(Y)):
            alpha = F(rtx * dy - rty * dx, nn)
            if alpha <= 0:
                continue
            beta = F(rx * rty - ry * rtx, nn)
            if alpha == 1 and beta == 0:
                continue
            yield (alpha, beta), (tx, ty)


def render(x):
    if isinstance(x, F):
        return str(x)
    raise TypeError(type(x))
