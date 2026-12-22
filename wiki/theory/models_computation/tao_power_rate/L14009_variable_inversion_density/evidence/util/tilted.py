"""Verify short-window and terminal-profile coefficients with exact fractions."""

from __future__ import annotations

import sys
from fractions import Fraction as F
from itertools import accumulate
from math import comb, isqrt
from pathlib import Path

root = Path(__file__).resolve().parent.parent / 'assets'


def interior(m, k, r, coef):
    # Verify J_r(s) <= coef * (F(s)-s), using the smaller-end
    # denominator on each piece and a quadratic vertex check.
    prob = (
        [F(0)]
        + list(accumulate(F(comb(m, i), 1 << m) for i in range(m + 1)))
        + [F(1)] * k
    )
    for j in range(m + 1):
        x, X = prob[j], prob[j + 1]
        y, Y = (prob[j + k] if j else 0), prob[j + k + 1]
        slope = (Y - y) / (X - x) - 1
        stack = [(x, X, 0)]
        while stack:
            a, b, steps = stack.pop()
            if r <= 1:
                coeff = F(1, 1 + r * a)
            else:
                t = F(isqrt((a.numerator << 60) // a.denominator), 1 << 30)
                coeff = F(1 + r, r * (1 + t) ** 2)
            h = coef / coeff
            v = min(b, max(a, (1 - h * slope) / 2))
            if v * (1 - v) <= h * (y - x + slope * (v - x)):
                continue
            if not steps < 30:
                raise ArithmeticError((m, k, r, coef, a, b, v))
            stack.extend([(a, (a + b) / 2, steps + 1), ((a + b) / 2, b, steps + 1)])


def terminal(points, r, cap, bump):
    cut = F(9, 10)
    if not (r < bump and cap < cut):
        raise ArithmeticError('r < bump and cap < cut')
    if not (1 + bump) * (1 + r * cap) >= (1 + r) * (1 + bump * cap / cut):
        raise ArithmeticError(
            '(1 + bump) * (1 + r * cap) >= (1 + r) * (1 + bump * cap / cut)'
        )
    for (a, g), (b, h) in zip(points, points[1:]):
        B = (h - g) / (b - a)
        A = g - B * a
        if a >= cut:
            continue
        if not A + B >= 0:
            raise ArithmeticError('A + B >= 0')
        if a == 0:
            if not B > 0:
                raise ArithmeticError('B > 0')
            continue
        t = min(a, cap)
        lb = a * (A + B) / ((1 - a) * g) if A >= 0 else (A + B) / B
        if not lb >= bump * t / (a + bump * t):
            raise ArithmeticError('lb >= bump * t / (a + bump * t)')


def main():
    data = {}
    for line in (root / 'headers.txt').read_text().splitlines():
        q, *row = map(int, line.split())
        data[q] = [None] + row
    for q in range(1, 13):
        if not data[q][q] <= 23 + q:
            raise ArithmeticError('data[q][q] <= 23 + q')
    for h, q, k, c in [(26, 5, 2, 10000), (51, 8, 4, 300000), (146, 22, 14, 300000)]:
        if not data[q][q - k] + k <= h:
            raise ArithmeticError('data[q][q - k] + k <= h')
        if not (2 + F((1 << k) * (3**q - 1), 6)) * c <= 1 << h - 5:
            raise ArithmeticError(
                '(2 + F((1 << k) * (3 ** q - 1), 6)) * c <= 1 << h - 5'
            )
    for r, (u, v) in enumerate([(1107, 1099), (601, 588), (457, 445), (406, 396)]):
        interior(25, 2, r, F(u, 1000))
        interior(95, 4, r, F(v, 1000))
    rows = {}
    T = 1 << 36
    for line in (Path(sys.argv[1])).read_text().splitlines():
        m, x, y = map(int, line.split())
        rows.setdefault(m, [(F(0), F(0))]).append((F(T - x, T), F(x - y, T)))
    for m in range(1152, 2305, 64):
        pts = rows[m] + [(F(1), F(0))]
        terminal(pts, 1, F(1, 8), F(107, 100))
        if m >= 1408:
            terminal(pts, 2, F(1, 100), F(205, 100))
        if m >= 1664:
            terminal(pts, 3, F(1, 1000), F(305, 100))


if __name__ == '__main__':
    main()
