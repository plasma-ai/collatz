"""Exact shortcut orbits and fourth powers of weighted source ratios."""

from fractions import Fraction

def v3(n):
    out = 0
    while n % 3 == 0:
        out += 1
        n //= 3
    return out


def step(x, multiplier=3, sign=1):
    return (multiplier * x + sign) // 2 if x & 1 else x // 2


def renewal(x, multiplier=3, sign=1):
    k = max(1, x.bit_length() - 1)
    y, o = x, 0
    for _ in range(k):
        o += y & 1
        y = step(y, multiplier, sign)
    return y, o, k


def ratio_fourth(m, y, o, t):
    return Fraction(3**o, 2**t) * Fraction(
        2 ** (4 * v3(m + 1)) * (y + 1) ** 5,
        (m + 1) ** 5 * 2 ** (4 * v3(y + 1)),
    )
