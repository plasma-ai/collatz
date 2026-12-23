"""Rational checks for segment averaging, using the paired depth-20 tree."""

from __future__ import annotations

from fractions import Fraction as F
from math import ceil, floor

A, Amin = F('1.585'), F('1.584')
e, lam, beta, w, b = F('.055'), F(1, 16), F(3, 8), F(7, 2), F('.00605')
loss = F('23.79')
E = 1 - e * w


def possible(k, x):
    return (
        (k < 4 and x % 4 == 2)
        or (k < 8 and x % 8 == 5)
        or (k < 2 and x % 2 == 1)
        or (k < 4 and x % 4 == 0)
        or (k < 16 and x % 16 == 0)
        or x % 64 == 0
    )


def logup(x):
    if not (x > 0):
        raise ArithmeticError('x > 0')
    y = ceil(x * 2**50)
    return F((y**512).bit_length(), 512) - 50


def check_constants():
    if not (64**5000 * 5**4574 < 2**40625):
        raise ArithmeticError('64**5000 * 5**4574 < 2**40625')
    if not (7 + F(5, 2) * F(7, 3) + F('25.423') < 40):
        raise ArithmeticError('7+F(5, 2)*F(7, 3)+F("25.423") < 40')
    if not (2**7 > 5**3 and 2**198 < 3**125 and 3**200 < 2**317):
        raise ArithmeticError('2**7 > 5**3 and 2**198 < 3**125 and 3**200 < 2**317')
    if not (20 + 6 / A < loss and lam > b / A):
        raise ArithmeticError('20+6/A < loss and lam > b/A')
    if not (pow(3, 16, 64) == 1):
        raise ArithmeticError('pow(3, 16, 64) == 1')
    maximum = max(
        sum(F(1, k) for k in range(1, 64) if possible(k, v + k * q)) / 3
        for q in (pow(3, j, 64) for j in range(16))
        for v in range(64)
    )
    if not (maximum < F('.712')):
        raise ArithmeticError('maximum < F(".712")')
    # Logarithm series at (1+x)/(1-x) with x=1/3 or 1/7.
    low = sum(F(2, (2 * i + 1) * 3 ** (2 * i + 1)) for i in range(6))
    high = low + F(9, 8) * F(2, 13 * 3**13)
    if not (F('1.442') * high < 1 < F('1.443') * low):
        raise ArithmeticError('F("1.442")*high < 1 < F("1.443")*low')
    if not (3**3125 > 2**4953):
        raise ArithmeticError('3**3125 > 2**4953')
    if not (
        F('3.47606') * sum(F(2, (2 * i + 1) * 7 ** (2 * i + 1)) for i in range(6)) > 1
    ):
        raise ArithmeticError(
            'F("3.47606")*sum(F(2, (2*i+1)*7**(2*i+1)) for i in range(6)) > 1'
        )
    if not (2 * 65536 + 1 < 2**18):
        raise ArithmeticError('2*65536+1 < 2**18')


def check(U, L, bound, digits, j0=6000, T=64, mass=F('.16')):
    D0 = F('.0852') * (L + 2) + F('8.125')
    G = L - D0 - 4
    a = L - w * (D0 + 4) - T
    K = D0 - e * L + 4 + (lam - b / A) * (D0 + 6)
    s0, s1 = floor((G - 18 - 6) / A) + 1, ceil(U / Amin)
    if not (20 < s0 and G - 18 > 60 and 2 * 3**21 < 2**60):
        raise ArithmeticError('20 < s0 and G-18 > 60 and 2*3**21 < 2**60')
    if not (L + 2 < 319 and T % 32 == 0):
        raise ArithmeticError('L+2 < 319 and T % 32 == 0')
    if j0 in (6000, 20000):
        if not (a - 18 * w >= 6):
            raise ArithmeticError('a-18*w >= 6')
    else:
        if not (j0 + (U - a + 18 * w) / beta <= 25000):
            raise ArithmeticError('j0 + (U-a+18*w)/beta <= 25000')

    reserved = (
        F(L + 40, j0) / F('.484')
        + F('1.8') / 2 ** (T // 32)
        + F(1, 2**6)
        + F(s1, 2**19)
    )
    total = F('.712') * sum(F(1, s) for s in range(s0, s1 + 1))
    cap = F(ceil(100 * total / ((1 - mass) - reserved)), 100)
    bad = reserved + total / cap
    if not (bad < (1 - mass)):
        raise ArithmeticError('bad < (1-mass)')

    def eliminate(n, delta, q):
        m, p, t, S = F(1), delta, F(0), F(0)
        if not (0 <= delta < 1 / w):
            raise ArithmeticError('0 <= delta < 1/w')
        for i in range(n - 1, 0, -1):
            x = (m * b + p * beta) / A
            f = max(245, floor(U * F('.83') * F('1.29') ** (1 + i - n)))
            t += m * lam * (logup(m * f / Amin) - F('1.442')) + loss * A * x
            x -= m * lam * F('1.443') / f
            S += m
            slope, start, rate = (1, G, 0) if i <= q else (w, a, 1)
            y = m * lam - slope * x
            if not (x >= m * lam * e and m >= 0 and p >= 0):
                raise ArithmeticError('x >= m*lam*e and m >= 0 and p >= 0')
            if y <= 0:
                t -= y * 18 + x * start
                p += rate * x
            else:
                t += (y * e / (1 - e * slope) - x) * start
                p += rate * (x - y * e / (1 - e * slope))
                m += y / (1 - e * slope)
        if S:
            t += S * lam * logup(cap / S)
        if not (p >= 0 and m >= 0):
            raise ArithmeticError('p >= 0 and m >= 0')
        return (m * K + t + delta * (E * U - a)) / (1 - w * delta) + F(33, 8)

    n, z = 1, F(0)
    costs = []
    while z + a - w * 18 <= U:
        costs.append(
            min(eliminate(n, F(d, 10**6), q) for d in digits for q in (1, 2, 3))
        )
        z += beta * (max(z + a - w * 18, G - 18) / A - loss)
        n += 1
    print(
        f'U={U}, L={L}, s={s0}..{s1}, cap={float(cap)}, '
        f'retained > {float(floor((1 - bad) * 10**6) / 10**6):.6f}, '
        f'blocks <= {len(costs)}, cost < {float(ceil(max(costs) * 10**6) / 10**6):.6f}'
    )
    if not (max(costs) < bound):
        raise ArithmeticError('max(costs) < bound')


if __name__ == '__main__':
    check_constants()
    check(
        12006, 270, F('61.403'), (0, 2078, 3949, 5133, 3879, 5222, 8731, 17874, 99997)
    )
    check(9006, 271, F('59.995'), (0, 2979, 5273, 6729, 6839, 11176, 36252, 99997))

    check(
        18632,
        270,
        F('62.011'),
        (0, 834, 1732, 2078, 3949, 5133, 3879, 5222, 8731, 17874, 99997),
        j0=20000,
        mass=F('.19'),
    )
