"""Exact native-cycle fixtures and elementary arithmetic."""

from fractions import Fraction as F

from .checks import require


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1


def odd_step(x, m, c):
    s = m * x + c
    a = v2(s.numerator)
    return (s / (1 << a), a)


def cycle_data(xs, m, c):
    xs = [F(x) for x in xs]
    aa = []
    for i, x in enumerate(xs):
        y, a = odd_step(x, m, c)
        require(y == xs[(i + 1) % len(xs)], "fixtures: y == xs[(i + 1) % len(xs)]")
        aa.append(a)
    return (xs, aa)


def order2(d):
    d = abs(d)
    if d == 1:
        return 1
    b, p = (1, 2 % d)
    while p != 1:
        p = 2 * p % d
        b += 1
    return b


CONTROLS = [
    ("rat_19/5", [F(19, 5), F(31, 5), F(49, 5)], 3, 1, F(1, 5)),
    ("rat_23/5", [F(23, 5), F(37, 5), F(29, 5)], 3, 1, F(1, 5)),
    ("rat_5/7", [F(5, 7), F(11, 7)], 3, 1, None),
    ("p5_13", [13, 33, 83], 5, 1, F(1)),
    ("p5_17", [17, 43, 27], 5, 1, F(1)),
    ("m3_5", [5, 7], 3, -1, F(1)),
    ("m3_17", [17, 25, 37, 55, 41, 61, 91], 3, -1, F(1)),
    ("term_x2", [1, 1], 3, 1, F(1)),
    ("term_x3", [1, 1, 1], 3, 1, F(1)),
    ("term_x4", [1, 1, 1, 1], 3, 1, F(1)),
    ("term_x5", [1] * 5, 3, 1, F(1)),
    ("term_x6", [1] * 6, 3, 1, F(1)),
    ("term_x7", [1] * 7, 3, 1, F(1)),
]
