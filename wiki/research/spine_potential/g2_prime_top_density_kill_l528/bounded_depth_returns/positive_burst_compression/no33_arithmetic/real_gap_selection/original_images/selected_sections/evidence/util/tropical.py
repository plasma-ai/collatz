"""Exact retained mathematical construction; finite tests do not assert a uniform bound."""

import math, itertools, random, json, time
from functools import reduce
from math import gcd
from fractions import Fraction as F
from selected_common import *


def extremum(cost, maximize=False):
    n = len(cost)
    N = len(cost[0])
    bad = -(10**30) if maximize else 10**30
    opt = max if maximize else min
    dp = [0] + [bad] * n
    for j in range(N):
        for i in range(min(j + 1, n), 0, -1):
            dp[i] = opt(dp[i], dp[i - 1] + cost[i - 1][j])
    return dp[n]


def values(n, local, brute=False):
    bits = [0] * (9 * n + 2)
    bits[6 * n + 1 : 9 * n] = local
    C = [0]
    for b in bits:
        C.append(C[-1] + b)
    ph = {
        h: h * (h - 1) // 2 + C[8 * n + h] - C[8 * n] for h in range(1 - 2 * n, n + 1)
    }
    o = [n * n - k * k // 4 for k in range(2 * n + 1)]
    s = [(4 * n * n + 4 * n * k - 3 * k * k) // 4 for k in range(2 * n + 1)]
    cols = range(1, 2 * n)
    ac = [[o[k] + ph[i - k] for k in cols] for i in range(1, n + 1)]
    bc = [[s[k] + ph[n + 1 - i - k] for k in cols] for i in range(1, n + 1)]
    alpha = sum((o[k] for k in cols)) - extremum(ac)
    beta = extremum(bc, True) - sum((s[k] for k in cols))
    sigma = sum((C[6 * n + 3 * i] - C[8 * n - i] for i in range(1, n + 1)))
    require(
        alpha + beta == sigma - bits[7 * n] - bits[9 * n - 1],
        "Exact construction obligation",
    )
    require(sigma <= (n + 2) ** 2 // 4, "Exact construction obligation")
    if brute:
        aa = []
        bb = []
        for J in itertools.combinations(cols, n):
            K = set(cols) - set(J)
            aa.append(
                sum((o[k] for k in K)) - sum((ph[i + 1 - J[i]] for i in range(n)))
            )
            bb.append(
                sum((ph[n - i - J[i]] for i in range(n))) - sum((s[k] for k in K))
            )
        require(alpha == max(aa) and beta == max(bb), "Exact construction obligation")
    return sigma - alpha - beta
