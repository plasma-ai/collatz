"""Exact retained mathematical construction; finite tests do not assert a uniform bound."""

import math, itertools, random, json, time
from functools import reduce
from math import gcd
from fractions import Fraction as F
from selected_common import *


def run(n, bits, base=3):
    h = base * base
    q = Fr(8, h)
    z = Fr(128, base**5)
    M = 8 * n
    A, o, s = point_matrix(n, bits, h)
    H, U = A.transpose().hnf(transform=True)
    require(
        U * A.transpose() == H and abs(U.det()) == 1, "Exact construction obligation"
    )
    null = [i for i in range(H.nrows()) if not any((H[i, j] for j in range(n)))]
    K = fmpz_mat([[U[i, k] for k in range(2 * n + 1)] for i in null])
    HK, UK = fmpz_mat([[K[i, 0]] for i in range(n + 1)]).hnf(transform=True)
    require(abs(UK.det()) == 1, "Exact construction obligation")
    Z = UK * K
    g = int(HK[0, 0])
    require(g > 0 and Z[0, 0] == g, "Exact construction obligation")
    require(
        all((Z[i, 0] == 0 for i in range(1, n + 1))), "Exact construction obligation"
    )
    w = [s[k] - o[k] for k in range(2 * n + 1)]
    top = max(w)
    scale = [h ** (top - v) for v in w]
    part = fmpz_mat([[Z[0, k] * scale[k] for k in range(2 * n + 1)]])
    fibre = fmpz_mat(
        [[Z[i, k] * scale[k] for k in range(2 * n + 1)] for i in range(1, n + 1)]
    )
    small = reduce_affine(part, fibre)
    row = [int(small[0, k]) // scale[k] for k in range(2 * n + 1)]
    require(
        all((int(small[0, k]) == row[k] * scale[k] for k in range(2 * n + 1))),
        "Exact construction obligation",
    )
    require(
        row[0] == g and A * fmpz_mat([[v] for v in row]) == fmpz_mat(n, 1),
        "Exact construction obligation",
    )
    F = max((Fr(abs(row[k]), h ** w[k]) for k in range(2 * n + 1)))
    ratio = F / g
    t = q**M * z
    tail_ratio = sum(
        (
            Fr(abs(row[k]), g) * q ** (o[k] - o[0]) * Fr(h) ** (-w[k]) * t**k
            for k in range(1, 2 * n + 1)
        )
    )
    C = Fr(1, 1 - z)
    pin = 129
    dominance = (pin + C) * tail_ratio < pin - C
    HH = 0
    for k in range(2 * n + 1):
        pp = digits(row[k], w[k], h)
        HH = max(HH, sum((abs(int(c)) for c in pp.coeffs())))
    credit = (
        (118.5 - 66 * math.log2(base)) * n * n
        + (73.5 - 46 * math.log2(base)) * n
        + 7
        - math.log2(5)
    )
    logF = math.log2(F.numerator) - math.log2(F.denominator)
    return {
        "n": n,
        "base": base,
        "prefix": bits,
        "g0": str(g),
        "g0_bits": math.log2(g),
        "row": list(map(str, row)),
        "F": [str(F.numerator), str(F.denominator)],
        "F_bits": logF,
        "relative_bits": math.log2(ratio.numerator) - math.log2(ratio.denominator),
        "tail_ratio": [str(tail_ratio.numerator), str(tail_ratio.denominator)],
        "head_dominance": bool(dominance),
        "simple_relative_guard": bool(ratio <= 2**n),
        "direct_surplus": credit - logF,
        "lift_H_bits": math.log2(HH),
    }
