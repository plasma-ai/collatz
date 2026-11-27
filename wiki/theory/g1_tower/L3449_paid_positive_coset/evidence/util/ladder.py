"""Exact rational Gaussian products and coupled Pade systems."""

import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

sys.set_int_max_str_digits(0)
from fractions import Fraction as Fr
from flint import fmpq

x = Fr(2, 3)

CHECKER = None


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def v2(a):
    a = Fr(a)
    if a == 0:
        return math.inf
    n, d = (a.numerator, a.denominator)
    return (n & -n).bit_length() - 1 - ((d & -d).bit_length() - 1)


def v3(n):
    n = abs(n)
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def ladder(kind, nterms):
    if kind == 'affine':
        r, a = (x**4, 2 * x**9)
        return [r ** (l * (l - 1) // 2) * a**l for l in range(nterms)]
    if kind == 'alternating':
        r, a, b, rho = (x**16, 4 * x**23, 2 * x**10, x**8)
        return [
            r ** (l * (l - 1) // 2) * a**l * (1 + b * rho**l) for l in range(nterms)
        ]
    raise ValueError(kind)


def solve_pade(Fc, m, N):
    rows = []
    rhs = []
    for l in range(m, m + N):
        rows.append([Fc[l - j] if l - j >= 0 else Fr(0) for j in range(1, N + 1)])
        rhs.append([-Fc[l]])
    A = fmpq_mat(N, N, [fmpq(v.numerator, v.denominator) for row in rows for v in row])
    b = fmpq_mat(N, 1, [fmpq(v[0].numerator, v[0].denominator) for v in rhs])
    s = A.solve(b)
    q = [Fr(1)] + [Fr(int(s[i, 0].p), int(s[i, 0].q)) for i in range(N)]
    return q


def product_q(kind, m, n):
    """L3448-type product: kill each ladder separately (degree p*n)."""
    if kind == 'affine':
        r, alphas = (x**4, [2 * x**9])
    else:
        r, alphas = (x**16, [4 * x**23, 4 * x**23 * x**8])
    S = [Fr(1)]
    for al in alphas:
        for k in range(m, m + n):
            f = al * r**k
            S = [
                (S[i] if i < len(S) else 0) - (f * S[i - 1] if i >= 1 else 0)
                for i in range(len(S) + 1)
            ]
    return [S[j] * r ** (-(j * (j + 1) // 2)) for j in range(len(S))]
