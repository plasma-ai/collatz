"""Exact integer and rational obligations; failures remain active under -O."""

from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json
import math

def tape(n, a, c, N):
    out = []
    for _ in range(N):
        out.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + c) // 2
    return out

def modes(xs, a=3, c=1, q=1):
    ys = [x // 2 if x % 2 == 0 else (a * x + c) // 2 for x in xs]
    Z, R = (Counter(), Counter())
    for t, x in enumerate(xs):
        for v, y in enumerate(xs):
            delta = ys[t] - ys[v]
            if delta % q:
                continue
            mode = (t - v, delta)
            if (x - y) % 2:
                R[mode] += 1
            else:
                Z[mode] += 1
    return (Z, R)

def product(A, B):
    C = Counter()
    for (h, d), v in A.items():
        for (hh, dd), w in B.items():
            C[h + hh, d + dd] += v * w
    return C

def moment(A, B):
    return sum((v * B[-h, -d] for (h, d), v in A.items()))

def reset_moments(xs, a=3, c=1, q=1, degree=4):
    Z, R = modes(xs, a, c, q)
    N = len(xs)
    V = Z.copy()
    V[0, 0] -= N
    V = +V
    power = Counter({(0, 0): 1})
    cs = []
    for k in range(degree + 1):
        cs.append(moment(R, power))
        if k < degree:
            power = product(power, V)
    return (cs, sum(V.values()), sum(R.values()), Z, R)

def cert_gamma(cs, B, Rmax, N, r):
    lam = Q(1, 4 ** r)
    d = 1 + lam * N
    tau = lam / d
    z = tau * B
    if not z < 1:
        raise ArithmeticError('Failed obligation: z < 1')
    M = len(cs) - 1
    partial = sum(((-1) ** m * (m + 1) * tau ** m * v for m, v in enumerate(cs)))
    tail = Rmax * z ** (M + 1) * (M + 2 - (M + 1) * z) / (1 - z) ** 2
    return (lam / d ** 2 * (partial - tail), lam / d ** 2 * (partial + tail))

def run():
    rows = []
    specs = [(3, 1, 26, 8), (3, 1, 27, 8), (3, 1, 3, 4), (3, 1, 27, 16), (3, -1, 5, 9), (3, -1, 17, 12), (5, 1, 7, 8), (5, 1, 13, 8)]
    for a, c, n, N in specs:
        xs = tape(n, a, c, N)
        cs, B, Rmax, Z, R = reset_moments(xs, a, c, degree=24 if (a, c, n, N) == (3, 1, 26, 8) else 4)
        certified = []
        for r in range(3, 12):
            if Q(B, 4 ** r + N) >= 1:
                continue
            lo, hi = cert_gamma(cs, B, Rmax, N, r)
            if lo > 0 or hi < 0:
                lam = Q(1, 4 ** r)
                R2 = moment(R, R)
                k_lower = lam ** 2 * R2 / ((1 + lam * (N + B)) ** 2 * (1 + lam * N * N))
                certified.append(dict(r=r, sign='positive' if lo > 0 else 'negative', lower=str(lo), upper=str(hi), dissipation_lower=str(k_lower), reset_upper=str(hi - k_lower)))
                break
        row = dict(a=a, c=c, n=n, N=N, xs=xs, moments=cs, B=B, Rmax=Rmax, certified=certified)
        if (a, c, n, N) == (3, 1, 26, 8):
            shifted = [sum((math.comb(m, j) * (-12) ** (m - j) * cs[j] for j in range(m + 1))) for m in range(len(cs))]
            lo, hi = cert_gamma(shifted, 20, 24, 20, 2)
            K_lower = Q(3, 1960)
            if not (lo > Q(13, 10000) and hi < Q(133, 100000)):
                raise ArithmeticError('Failed obligation: lo > Q(13, 10000) and hi < Q(133, 100000)')
            if not hi - K_lower < -Q(1, 5000):
                raise ArithmeticError('Failed obligation: hi - K_lower < -Q(1, 5000)')
            row['center20_r2'] = dict(center=20, shifted_moments=shifted, lower=str(lo), upper=str(hi), dissipation_lower=str(K_lower), reset_upper=str(hi - K_lower))
        rows.append(row)
    for name, xs in [('power2', tape(2 ** 12, 3, 1, 12)), ('odd_completion', tape((4 ** 8 - 1) // 3, 3, 1, 16)), ('quadratic', [4 * (t + 5) ** 2 + 1 for t in range(8)]), ('product', [202, 208, 206, 212]), ('formal_marking', [1, 1, 2, 1, 2, 1, 1, 2])]:
        cs, B, Rmax, _, _ = reset_moments(xs, degree=2)
        rows.append(dict(name=name, c=cs, B=B, Rmax=Rmax, forcing=all(((x // 2 if x % 2 == 0 else (3 * x + 1) // 2) == y for x, y in zip(xs, xs[1:])))))
    return rows
