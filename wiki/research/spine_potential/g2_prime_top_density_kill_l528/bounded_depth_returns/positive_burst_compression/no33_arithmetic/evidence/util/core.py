"""Rational Gaussian forms and a reference linear solver."""
from fractions import Fraction as F
from math import gcd, lcm
from checks import require

def v2(x):
    if not x:
        return None
    if isinstance(x, F):
        return v2(x.numerator) - v2(x.denominator)
    x = abs(x)
    return (x & -x).bit_length() - 1


def binomial_q(n, k, q):
    out = F(1)
    for j in range(1, k + 1):
        out *= (1 - q ** (n - j + 1)) / (1 - q ** j)
    return out


def solve_reference(matrix, rhs):
    a = [[F(x) for x in row] + [F(y)] for row, y in zip(matrix, rhs)]
    n = len(a)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return None
        a[j], a[pivot] = (a[pivot], a[j])
        p = a[j][j]
        a[j] = [x / p for x in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                p = a[i][j]
                a[i] = [x - p * y for x, y in zip(a[i], a[j])]
    return [row[-1] for row in a]


def convolution(q, coeff, ell):
    return sum((q[k] * coeff[ell - k] for k in range(min(ell, len(q) - 1) + 1)))


def evaluate(poly, z):
    out = F(0)
    for c in reversed(poly):
        out = out * z + c
    return out


def primitive_pair(P, Q, z):
    p, q = (evaluate(P, z), evaluate(Q, z))
    clear = lcm(p.denominator, q.denominator)
    A, B = (int(p * clear), int(q * clear))
    common = gcd(A, B)
    require(common, 'common')
    return (A // common, B // common, F(clear, common))


def first_remainder_value(A, B, coeff, z):
    total = sum((c * z ** j for j, c in enumerate(coeff)))
    residual = B * total - A
    value = v2(residual)
    tail_lower = v2(B) + v2(coeff[-1] * z ** (len(coeff) - 1))
    require(value is not None and value < tail_lower, 'value is not None and value < tail_lower')
    return value


def periodic_split():
    r = F(8, 9)
    checked = 0
    for period in (1, 2, 3, 5, 9, 10):
        bits = [int(j % 3 == 1) for j in range(period)]
        C = [0]
        for bit in bits:
            C.append(C[-1] + bit)
        for a, b in ((1, 1), (2, 3)):
            z = F(16, 27) * r ** b
            for j in range(6 * period):
                h, t = divmod(j, period)
                lhs = z ** j * r ** (a * j * (j - 1) // 2 + h * C[-1] + C[t])
                weight = z ** t * r ** (a * t * (t - 1) // 2 + C[t])
                point = z ** period * r ** (a * (period * (period - 1) // 2 + period * t) + C[-1])
                base = r ** (a * period * period)
                rhs = weight * base ** (h * (h - 1) // 2) * point ** h
                require(lhs == rhs, 'lhs == rhs')
                checked += 1
    require(3 ** 41 < 2 ** 65, '3 ** 41 < 2 ** 65')
    require(325 * 65 ** 2 < 1172 ** 2, '325 * 65 ** 2 < 1172 ** 2')
    require(3 ** 12 > 2 ** 19, '3 ** 12 > 2 ** 19')
    require(401 * 19 ** 2 > 379 ** 2, '401 * 19 ** 2 > 379 ** 2')
    return {'coefficient_identities': checked, 'periods_tested': [1, 2, 3, 5, 9, 10], 'published_window_certified_through': 9, 'published_window_fails_at': 10}
