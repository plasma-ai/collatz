"""Exact affine maps and literal positive-source guards."""

from fractions import Fraction as F


def require(ok, detail):
    if not ok:
        raise AssertionError(detail)


def affine(w, a=3, b=1):
    p, c, d = 1, 0, 1
    for bit in w:
        if bit == '1':
            p, c = a * p, a * c + b * d
        d *= 2
    return p, c, d


def value(z, w, a=3, b=1):
    p, c, d = affine(w, a, b)
    return (p * F(z) + c) / d


def actual(n, w, a=3, b=1):
    p, c, d = affine(w, a, b)
    x = n
    for bit in w:
        require(x % 2 == int(bit), ('parity', n, w, x, bit))
        x = (a * x + b) // 2 if bit == '1' else x // 2
    require(d * x == p * n + c, 'full affine identity')
    return x


def canonical(w, a=3, b=1):
    n, p, c, d = 0, 1, 0, 1
    for bit in w:
        if ((p * n + c) // d) % 2 != int(bit):
            n += d
        if bit == '1':
            p, c = a * p, a * c + b * d
        d *= 2
    return n or d
