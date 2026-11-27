"""Exact arithmetic helpers; every certificate obligation is checked under Python -O."""

from math import comb
from .exact import ppow, pmul


def whole_powers(c, k, n0, n1):
    P = c[:n0] + [0] * (n1 - n0)
    w = [0] * n0 + c[n0:n1]
    m = next((i for i in range(n0, n1) if c[i]), n1)
    Ps = ppow(P, k, n1)
    Ws = ppow(w, min(k, (n1 - 1) // m) if m else k, n1)
    out = []
    for j in range(k + 1):
        row = [0] * n1
        for h in range(min(j, len(Ws) - 1) + 1):
            t = pmul(Ps[j - h], Ws[h], n1)
            row = [a + comb(j, h) * b for a, b in zip(row, t)]
        out.append(row)
    return out


def shift(mod, low, row, s):
    pos = {c: i for i, c in enumerate(mod.cols)}
    out = [0] * len(mod.cols)
    for a, (j, h) in zip(row, low.cols):
        out[pos[j, h + s]] = a
    return out
