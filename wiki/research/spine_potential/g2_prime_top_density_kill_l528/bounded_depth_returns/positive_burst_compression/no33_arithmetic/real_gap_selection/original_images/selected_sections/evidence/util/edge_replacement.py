"""Exact retained mathematical construction; finite tests do not assert a uniform bound."""

import math, itertools, random, json, time
from functools import reduce
from math import gcd
from fractions import Fraction as F
from selected_common import *


def gauss(n, h):
    rows = [[1]]
    for a in range(1, n + 1):
        old = rows[-1]
        r = []
        for l in range(a + 1):
            r.append(
                (h**l * old[l] if l < a else 0)
                + (8 ** (a - l) * old[l - 1] if l else 0)
            )
        rows.append(r)
    return rows


def calc(n, h):
    g = gauss(n, h)
    N = n * (n - 1) // 2
    DD = math.prod((h**i - 8**i for i in range(1, n)))
    beta = h * DD + (-1) ** n * (h - 8) * 8**N
    eta = (-1) ** n * (h - 8) * 8**N

    def base(j):
        Z = [0] * (2 * n + 1)
        for l in range(n + 1):
            Z[j + l] = (-1) ** (n - l) * (8 * h) ** ((l - j) ** 2 // 4) * g[n][l]
        return Z

    b = base(1)
    v = [0] * (2 * n + 1)
    for l in range(n):
        v[1 + l] = (
            (-1) ** (n - 1 - l) * (8 * h) ** ((l - 1) ** 2 // 4) * h**l * g[n - 1][l]
        )
    z = [beta * x + eta * y for x, y in zip(b, v)]
    c = reduce(gcd, z, 0)
    z = [x // c for x in z]
    bits = [0] * (9 * n + 2)
    bits[9 * n - 2] = bits[9 * n - 1] = 1
    A, o, s = point_matrix(n, bits, h)
    rows = [z] + [base(j) for j in range(2, n)]
    ZZ = fmpz_mat(rows)
    require(A * ZZ.transpose() == fmpz_mat(n, n - 1), "Exact construction obligation")
    require(ZZ.rank() == n - 1, "Exact construction obligation")
    require(
        all((row[0] == row[-1] == 0 for row in rows)), "Exact construction obligation"
    )
    w = [s[k] - o[k] for k in range(2 * n + 1)]
    F = max((Fr(abs(z[k]), h ** w[k]) for k in range(2 * n + 1)))
    bound = 2 ** (n + 2) * h ** (N + 1 - (n - 1))
    require(F <= bound, "Exact construction obligation")
    maxH = 0
    for k in range(2 * n + 1):
        p = digits(z[k], w[k], h)
        require(
            sum((int(p[j]) * 8**j * h ** (w[k] - j) for j in range(w[k] + 1))) == z[k],
            "Exact construction obligation",
        )
        maxH = max(maxH, sum((abs(int(c)) for c in p.coeffs())))
    return {
        "n": n,
        "h": h,
        "F_bits": math.log2(F.numerator) - math.log2(F.denominator),
        "H_bits": math.log2(maxH),
        "bound_bits": math.log2(bound),
        "primitive_gcd_bits": math.log2(abs(c)),
        "prefix": bits,
        "replacement": list(map(str, z)),
    }
