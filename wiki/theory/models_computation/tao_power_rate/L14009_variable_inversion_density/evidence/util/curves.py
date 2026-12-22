"""Lower chords of the shift profile and rational checks for the early windows."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import accumulate
from math import comb
from pathlib import Path

import gaussian as p

assets = Path(__file__).resolve().parents[1] / 'assets'
T = 1 << 36


def mills(x):
    # I_j = integral v^j exp(-xv-v^2/2) dv over v>=0.
    # I_j/I_{j-1} = j/(x + I_{j+1}/I_j) and I_0 = 1/(x + I_1/I_0).
    if not (x[0] > p.D):
        raise ArithmeticError('x[0] > p.D')
    t = 0, p.div(p.ratio(21), x)[1]
    for k in reversed(range(1, 21)):
        t = p.div(p.ratio(k), p.add(x, t))
    return p.div(p.ratio(1), p.add(x, t))


def cdf(t, sigma):
    u = p.div(t, sigma)
    w = p.mul(p.L, sigma)
    normal = p.normal(u)
    density = p.div(p.exp(p.neg(p.mul(p.mul(u, u), p.HALF))), p.ROOT)
    diff = p.add(mills(p.add(w, u)), p.neg(mills(p.add(w, p.neg(u)))))
    value = p.add(normal, p.mul(p.HALF, p.mul(density, diff)))
    if not (0 <= value[1] - value[0] < p.D // T):
        raise ArithmeticError('0 <= value[1]-value[0] < p.D//T')
    return value


def nodes(m):
    sigma = p.sqrt(p.V(m))
    prev = (T, T)
    # Input and output success fractions, both rescaled by T.
    for j in range(-156, 141):
        t = p.mul(sigma, p.ratio(j, 25))
        a = cdf(t, sigma)
        b = cdf(p.add(t, p.ratio(667, 50)), sigma)
        x = T - ((T * a[1] + p.D - 1) // p.D)
        y = T - (T * b[0] // p.D)
        if 0 < y < x < prev[0] and y <= prev[1]:
            yield m, x, y
            prev = x, y


def gamma(m, r, g):
    B = 1 << m
    P = [0] + list(accumulate(comb(m, k) for k in range(m + 1))) + [B] * r
    for j in range(m + 1):
        x, X = P[j], P[j + 1]
        y, Y = (P[j + r] if j else 0), P[j + r + 1]
        slope = F(Y - y, X - x)
        vertex = min(X, max(x, B * (1 + g - slope) / (2 * g)))
        if not (y + slope * (vertex - x) - vertex >= g * vertex * (1 - F(vertex, B))):
            raise ArithmeticError(
                'y+slope*(vertex-x)-vertex >= g*vertex*(1-F(vertex,B))'
            )


def check():
    gamma(31, 2, F(1000, 1177))
    gamma(93, 4, F(1000, 1100))
    table = {}
    for line in (assets / 'headers.txt').read_text().splitlines():
        q, *widths = map(int, line.split())
        table[q] = [None] + widths
    for h, q, r, cost in ((31, 5, 2, 21), (62, 8, 4, 2000), (155, 22, 14, 30000)):
        if not (table[q][q - r] + r <= h):
            raise ArithmeticError('table[q][q-r] + r <= h')
        if not ((2 + F((1 << r) * (3**q - 1), 6)) * 300000 <= 1 << (h - 5)):
            raise ArithmeticError('(2 + F((1<<r)*(3**q-1),6))*300000 <= 1<<(h-5)')
        for s in range(q - r, q + 1):
            w = table[q][s]
            if not (1 <= w <= min(h, 132)):
                raise ArithmeticError('1 <= w <= min(h,132)')
            high = (F(3, 2) ** s - 1) * (1 << w)
            if q == 5 and s == 3:
                high = 9175616
            low = (3**q - 1) // 2
            # An interval of integer carries including both endpoints.
            span = 2 + F(high + low, 3)
            if not (span * cost <= 1 << (h - 5)):
                raise ArithmeticError('span * cost <= 1<<(h-5)')
    if not (3**200 < 2**317):
        raise ArithmeticError('3**200 < 2**317')


def short_nodes(m):
    # The normal arguments here are small enough to use the direct CDF.
    v = p.V(m)
    sigma = p.sqrt(v)
    prev = T, T
    for j in range(-156, 141):
        t = p.mul(sigma, p.ratio(j, 25))
        a = p.cdf(t, v)
        b = p.cdf(p.add(t, p.ratio(667, 50)), v)
        if max(a[1] - a[0], b[1] - b[0]) >= p.D // T:
            continue
        x = T - ((T * a[1] + p.D - 1) // p.D)
        y = T - (T * b[0] // p.D)
        if 0 < y < x < prev[0] and y <= prev[1]:
            yield m, x, y
            prev = x, y


if __name__ == '__main__':
    check()
    for m in range(192, 2305, 64):
        for row in (short_nodes if m < 1024 else nodes)(m):
            print(*row)
