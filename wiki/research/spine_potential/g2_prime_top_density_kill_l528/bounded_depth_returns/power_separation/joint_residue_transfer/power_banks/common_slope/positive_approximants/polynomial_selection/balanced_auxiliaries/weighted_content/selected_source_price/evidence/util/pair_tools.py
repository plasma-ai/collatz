"""Exact pair images, full source prices and finite realizers."""

from checks import require
import json
import random
import sys
from fractions import Fraction as F
from math import gcd
from arithmetic import Case, orbit, kernel_lattice
from flint import fmpz_mat


def qp(beta, e, h, a, b):
    q = sum((z * a ** (h - i) * b**i for i, z in enumerate(beta)))
    A = [sum((beta[i] * e[k - i] for i in range(k + 1))) for k in range(h + 1)]
    p = sum((Ak * a ** (h - k) * b**k for k, Ak in enumerate(A)))
    return (q, p)


def Qcost(beta):
    return max(sum((z for z in beta if z > 0)), -sum((z for z in beta if z < 0)))


def price(beta, q, Xi, a, b, M, h, K):
    return Xi * a * abs(q) / F(b) ** (h + K + 1) + F(M * Qcost(beta), (a - b) * a**K)


def candidates(rows):
    out = list(rows)
    n = len(rows)
    for i in range(min(n, 12)):
        for j in range(i + 1, min(n, 12)):
            for s in (1, -1):
                out.append([u + s * v for u, v in zip(rows[i], rows[j])])
    return out


def realizer(w, a, b, M):
    ell = len(w)
    mod = b**ell
    ia = pow(a, -1, mod)
    xm = b * ia % mod
    s, t = (0, 1)
    for v in w:
        s = (s + v * t) % mod
        t = t * xm % mod
    rho = -M * ia * s % mod
    y = rho if rho else mod
    ys, es = orbit(y, a, b, M, ell)
    require('realizer follows window', es == list(w))
    return (y, ys)
