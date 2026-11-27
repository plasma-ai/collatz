"""Exact retained mathematical construction; finite tests do not assert a uniform bound."""

import math, itertools, random, json, time
from functools import reduce
from math import gcd
from fractions import Fraction as F
from selected_common import *
from edge_replacement import gauss


def calc(n, h):
    gg = gauss(n, h)
    N = n * (n - 1) // 2
    DD = math.prod((h**i - 8**i for i in range(1, n)))
    beta = DD
    gamma = (-1) ** (n - 1) * (h - 8) * 8**N

    def baseline(j):
        row = [0] * (2 * n + 1)
        for l in range(n + 1):
            row[j + l] = (
                8**l
                * h ** (n - l)
                * (-1) ** (n - l)
                * (8 * h) ** ((l - j) ** 2 // 4)
                * gg[n][l]
            )
        return row

    j = n - 1
    W = baseline(j)
    V = [0] * (2 * n + 1)
    for l in range(n):
        V[j + l] = (
            (-1) ** (n - 1 - l)
            * (8 * h) ** ((l - j) ** 2 // 4)
            * 8 ** (2 * l)
            * h ** (n - 1 - l)
            * gg[n - 1][l]
        )
    row = [beta * a + gamma * b for a, b in zip(W, V)]
    div = reduce(gcd, row, 0)
    row = [a // div for a in row]
    bits = [0] * (9 * n + 2)
    bits[6 * n + 3 : 9 * n] = [1] * (3 * n - 3)
    A, o, s = point_matrix(n, bits, h)
    rows = [baseline(j) for j in range(1, n - 1)] + [row]
    ZZ = fmpz_mat(rows)
    require(
        A * ZZ.transpose() == fmpz_mat(n, n - 1) and ZZ.rank() == n - 1,
        "Exact construction obligation",
    )
    require(all((v[0] == v[-1] == 0 for v in rows)), "Exact construction obligation")
    w = [s[k] - o[k] for k in range(2 * n + 1)]
    F = max((Fr(abs(row[k]), h ** w[k]) for k in range(2 * n + 1)))
    bound = 2 ** (n + 2) * h ** (N + 1)
    require(F <= bound, "Exact construction obligation")
    H = 0
    for k in range(2 * n + 1):
        p = digits(row[k], w[k], h)
        require(
            sum((int(p[l]) * 8**l * h ** (w[k] - l) for l in range(w[k] + 1)))
            == row[k],
            "Exact construction obligation",
        )
        H = max(H, sum((abs(int(c)) for c in p.coeffs())))
    return {
        "n": n,
        "h": h,
        "F_bits": math.log2(F.numerator) - math.log2(F.denominator),
        "H_bits": math.log2(H),
        "bound_bits": math.log2(bound),
        "gcd_bits": math.log2(abs(div)),
        "prefix": bits,
        "replacement": list(map(str, row)),
    }
