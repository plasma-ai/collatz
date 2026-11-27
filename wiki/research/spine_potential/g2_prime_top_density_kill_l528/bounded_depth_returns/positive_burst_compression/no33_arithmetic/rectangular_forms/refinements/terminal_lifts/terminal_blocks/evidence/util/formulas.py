"""Explicit Gaussian formulas, independent of lattice reduction."""

from fractions import Fraction as F
import math
from core import require, primitive, exponents


def polynomial_roots(n):
    q = F(8, 9)
    P = [F(1)]
    for i in range(1, n + 1):
        a = q ** (-i)
        out = [F(0)] * (len(P) + 1)
        for k, x in enumerate(P):
            out[k] -= a * x
            out[k + 1] += x
        P = out
    return P


def gaussian(n):
    q = F(8, 9)
    P = polynomial_roots(n)
    r = [F(0)] * (2 * n + 1)
    for j, a in enumerate(P):
        k = n + j
        r[k] = a * q ** (-k * (k + 1) // 2)
    return primitive(r)


def corner(n):
    require(n >= 3 and n % 3 == 0, 'Corner formula order')
    b, M = (n + 1) // 2, 18 * n
    c = n - b + 1
    q = F(8, 9)
    S = n * (n - 1) // 2
    P = polynomial_roots(n - 1)
    A = math.prod(1 - q**j for j in range(1, n))
    B = -(q**n) * (A + (-1) ** (n - 1) * (q - 1) * q**S)
    poly = [F(0)] * (n + 1)
    for j, x in enumerate(P):
        poly[j] += A * x
        poly[j + 1] += B * x
    r = [F(0)] * (2 * n + 1)
    for j, x in enumerate(poly):
        k = c + j
        r[k] = x * q ** (-k * (k + 1) // 2)
    eps = [0] * (20 * n + 4)
    eps[M + b - 2] = 1
    _, u = exponents(n, eps)
    return primitive(r), u
