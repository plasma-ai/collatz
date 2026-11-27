"""Field operations and exact converted-window formulas."""

from __future__ import annotations

import math

from flint import fmpq

from util.asymmetric_windows import (
    coords as coords,
    forms as forms,
    primitive as primitive,
    vp_int as vp_int,
)
from util.core import bank as bank
from util.field_descent import ONE, ZERO, inv, monomial, mul, power, project as project


def theta_part(r, z, lo, hi):
    out = ZERO
    for n in range(lo, hi):
        out += mul(power(r, n * (n - 1) // 2), power(z, n))
    return out


def shifted(h, m, delta, j, a=3, eta=1):
    r = monomial(26, a)
    z = [monomial(295, a**11), monomial(275, a**10)]
    ms = [m - delta, m + delta]
    hs = [h + delta, h - delta]
    H = [ONE]
    for s in range(2):
        for K in range(ms[s] + 1, ms[s] + hs[s] + 1):
            node = mul(power(r, -K), inv(z[s]))
            nxt = [ZERO for _ in range(len(H) + 1)]
            for i, cf in enumerate(H):
                nxt[i] -= mul(node, cf)
                nxt[i + 1] += cf
            H = nxt
    qj = power(r, j)
    av = [
        mul(mul(cf, power(r, -i * (i + 1) // 2)), power(qj, i))
        for i, cf in enumerate(H)
    ]
    A = sum(av, ZERO)
    Bs = []
    for s in range(2):
        zs = mul(qj, z[s])
        part = [ZERO]
        for l in range(ms[s] + 1):
            part.append(part[-1] + mul(power(r, l * (l - 1) // 2), power(zs, l)))
        Bs.append(sum((mul(cf, part[ms[s] - i + 1]) for i, cf in enumerate(av)), ZERO))
    conv = []
    for s in range(2):
        c = mul(power(r, j * (j - 1) // 2), power(z[s], j))
        if j >= 0:
            P = theta_part(r, z[s], 0, j)
        else:
            P = ZERO - theta_part(r, z[s], j, 0)
        conv.append((c, P))
    c0, P0 = conv[0]
    c1, P1 = conv[1]
    A2 = mul(A, inv(c0))
    B0 = Bs[0] + mul(mul(A, P0), inv(c0))
    bj = fmpq(a, 2) ** j
    B1 = (Bs[1] + mul(mul(A, P1), inv(c1))) * bj
    b = fmpq(a, 2) ** 10
    C = (B0 - b * B1 + b * A2) * fmpq(eta, a**10)
    return (A2, C)


def log2q(x):
    x = fmpq(x)
    return math.log2(abs(int(x.p))) - math.log2(int(x.q)) if x.p else float('-inf')


def bigl2(n):
    n = abs(int(n))
    bl = n.bit_length()
    sh = max(bl - 60, 0)
    return math.log2(n >> sh) + sh
