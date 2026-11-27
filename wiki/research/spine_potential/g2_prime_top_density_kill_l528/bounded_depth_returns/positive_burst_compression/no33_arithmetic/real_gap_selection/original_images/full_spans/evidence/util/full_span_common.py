"""Complete profile imports and exact shared operations for finite dual checks."""

from fractions import Fraction as Q
from pathlib import Path
from math import gcd, lcm, log2, comb
import json
import sys
from functools import reduce

LOCAL = Path(__file__).resolve().parent
ASSETS = LOCAL.parent / "assets"
OUTPUT = LOCAL.parent / "output"
OUTPUT.mkdir(exist_ok=True)
PROFILE_UTIL = LOCAL.parents[2] / "profile_sections" / "evidence" / "util"
sys.path.insert(0, str(PROFILE_UTIL))
from common import bits_for, require
from weighted_points import point_matrix
from flint import fmpz_mat, fmpq_mat, fmpq, ctx

ctx.threads = 1


def primitive(row):
    den = lcm(*(x.denominator for x in row))
    zz = [int(x * den) for x in row]
    g = reduce(gcd, zz)
    return [x // abs(g) for x in zz]


def logq(x):
    return log2(x.numerator) - log2(x.denominator)


def norm(row, o, s):
    return max((Q(abs(x), 9 ** (s[k] - o[k])) for k, x in enumerate(row)))


def zero_rows(n):
    A, o, s = point_matrix(n, bits_for(n, "mask0"))
    f = [1]
    for i in range(1, n + 1):
        nxt = [0] * (len(f) + 1)
        for k, c in enumerate(f):
            nxt[k] -= 9**i * c
            nxt[k + 1] += 8**i * c
        f = nxt
    rows = []
    for j in range(n + 1):
        raw = [
            Q(f[k - j] * 9 ** (s[k] + k * (k + 1) // 2), 8 ** (o[k] + k * (k + 1) // 2))
            if j <= k <= j + n
            else Q(0)
            for k in range(2 * n + 1)
        ]
        rows.append(primitive(raw))
    K = fmpz_mat(rows)
    require(
        K.rank() == n + 1 and A * K.transpose() == fmpz_mat(n, n + 1),
        "Exact obligation: K.rank() == n + 1 and A * K.transpose() == fmpz_mat(n, n + 1)",
    )
    return (rows, o, s)
