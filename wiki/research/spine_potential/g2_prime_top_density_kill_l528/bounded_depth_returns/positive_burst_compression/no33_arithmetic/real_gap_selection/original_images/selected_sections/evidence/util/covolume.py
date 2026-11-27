"""Exact retained mathematical construction; finite tests do not assert a uniform bound."""

import math, itertools, random, json, time
from functools import reduce
from math import gcd
from fractions import Fraction as F
from selected_common import *


def Q(x):
    return fmpq(x.numerator, x.denominator)


def v(p, a):
    if not a:
        raise ValueError("zero")
    a = Fr(a)
    out = 0
    num = abs(a.numerator)
    den = a.denominator
    while num % p == 0:
        num //= p
        out += 1
    while den % p == 0:
        den //= p
        out -= 1
    return out


def run(n, mask):
    q = Fr(8, 9)
    bits = [0] * (9 * n + 2)
    bits[6 * n + 1 : 9 * n] = [mask >> j & 1 for j in range(3 * n - 1)]
    C = [0]
    for b in bits:
        C.append(C[-1] + b)
    ph = {
        h: h * (h - 1) // 2 + C[8 * n + h] - C[8 * n] for h in range(1 - 2 * n, n + 1)
    }
    A, o, s = point_matrix(n, bits, 9)
    cols = list(range(1, 2 * n))
    w = [s[k] - o[k] for k in cols]
    mi = [min((o[k] + ph[i - k] for k in cols)) for i in range(1, n + 1)]
    gi = [max((s[k] + ph[i - k] for k in cols)) for i in range(1, n + 1)]
    Ai = fmpz_mat(
        [
            [
                8 ** (o[k] + ph[i - k] - mi[i - 1])
                * 9 ** (gi[i - 1] - s[k] - ph[i - k])
                for k in cols
            ]
            for i in range(1, n + 1)
        ]
    )
    H, U = Ai.transpose().hnf(transform=True)
    zero = [i for i in range(2 * n - 1) if not any((H[i, j] for j in range(n)))]
    ix = [i for i in range(2 * n - 1) if i not in zero]
    index = abs(int(fmpz_mat([[H[i, j] for j in range(n)] for i in ix]).det()))
    K = fmpq_mat([[fmpq(U[i, j], 9 ** w[j]) for j in range(2 * n - 1)] for i in zero])
    delta2 = (K * K.transpose()).det()
    B = fmpq_mat(
        [
            [Q(q ** (o[k] + ph[i - k] - mi[i - 1])) for k in cols]
            for i in range(1, n + 1)
        ]
    )
    sig = sum(gi) - sum(mi) - sum(w)
    sigma = sum((C[6 * n + 3 * i] - C[8 * n - i] for i in range(1, n + 1)))
    require(
        sig == sigma - bits[7 * n] - bits[9 * n - 1], "Exact construction obligation"
    )
    predicted = Q(Fr(9) ** (2 * sig) / index**2) * (B * B.transpose()).det()
    require(delta2 == predicted, "Exact construction obligation")
    sq = Fr(0)
    g5 = 0
    e2 = None
    e3 = None
    logs = []
    for J in itertools.combinations(cols, n):
        d = fmpq_mat([[Q(q ** ph[i - k]) for k in J] for i in range(1, n + 1)]).det()
        if not d:
            continue
        dd = Fr(int(d.p), int(d.q))
        Kc = set(cols) - set(J)
        oK = sum((o[k] for k in Kc))
        sK = sum((s[k] for k in Kc))
        val = dd * q ** (-oK)
        sq += val * val
        x = -v(2, dd) + 3 * oK
        y = -v(3, dd) - 2 * sK
        e2 = x if e2 is None else max(e2, x)
        e3 = y if e3 is None else max(e3, y)
        a = abs(dd.numerator)
        while a % 2 == 0:
            a //= 2
        while a % 3 == 0:
            a //= 3
        g5 = math.gcd(g5, a)
        logs.append(math.log2(abs(val.numerator)) - math.log2(val.denominator))
    adelic = Q(sq * Fr(2) ** (2 * e2) * Fr(3) ** (2 * e3) / g5**2)
    require(adelic == delta2, "Exact construction obligation")
    m = max(logs)
    old = m + 0.5 * math.log2(sum((2 ** (x - m) for x in logs)))
    new = 0.5 * (math.log2(sq.numerator) - math.log2(sq.denominator))
    require(old >= new - 1e-08, "Exact construction obligation")
    return {
        "n": n,
        "mask": mask,
        "sigma_int": sig,
        "g5": str(g5),
        "exact_coarea_and_adelic": True,
        "old_norm_overestimate_bits": old - new,
    }
