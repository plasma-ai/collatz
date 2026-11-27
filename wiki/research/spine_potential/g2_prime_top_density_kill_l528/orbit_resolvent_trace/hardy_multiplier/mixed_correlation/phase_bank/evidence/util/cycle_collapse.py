"""Exact finite obligations; called by the adjacent evidence entry point."""

from bank_paths import ROOT
from phase_guard import require
from pathlib import Path
import json
import sys
from flint import fmpq, fmpq_mat, ctx
from phase_orbits import orbit
from phase_filters import autocor

ctx.threads = 1


def ac(N, h, d):
    if h < 0:
        return ac(N, -h, -d)
    if h >= N:
        return 0
    if h % 2 == 0:
        return N - h if d == 0 else 0
    return (N - h + 1) // 2 if d == 1 else (N - h) // 2 if d == -1 else 0


def coords(N, r):
    H = min(N - 1, max(N.bit_length(), 1 << r))
    positive = [(h, h % 2) for h in range(1, min(H, N - 3) + 1)]
    return sorted([(0, 0)] + positive + [(-h, -d) for h, d in positive])


def gram(N, ds, lam):
    return fmpq_mat(
        [
            [
                int(i == j) + lam * ac(N, a[0] - b[0], a[1] - b[1])
                for j, b in enumerate(ds)
            ]
            for i, a in enumerate(ds)
        ]
    )


def row(k, r):
    N = 1 << k
    sa = coords(4, r)
    sb = coords(N, r)
    born = [v for v in sb if v not in sa]
    lam = fmpq(1, 4**r)
    A = gram(N, sa, lam)
    target = fmpq_mat([[int(v == (0, 0))] for v in sa])
    qo = A.solve(target)
    bold = 1 - qo[sa.index((0, 0)), 0]
    K = fmpq_mat([[lam * ac(N, a[0] - b[0], a[1] - b[1]) for b in born] for a in sa])
    D = gram(N, born, lam)
    Sigma = D - K.transpose() * A.solve(K)
    z = K.transpose() * qo
    zz = (z.transpose() * z)[0, 0]
    g = zz * zz / (z.transpose() * Sigma * z)[0, 0] if zz else fmpq(0)
    w = fmpq_mat([[int(v in [(2, 0), (-2, 0)])] for v in born])
    z0 = (w.transpose() * z)[0, 0]
    sig0 = (w.transpose() * Sigma * w)[0, 0]
    g0 = z0 * z0 / sig0
    require(g0 > 0, "g0 > 0")
    out = dict(
        k=k,
        N=str(N),
        r=r,
        H=min(N - 1, max(N.bit_length(), 1 << r)),
        dimension=len(sb),
        collapsed_gain=str(g),
        zero_spatial_pair_gain=str(g0),
        ratio_to_pair=str(g / g0),
        approx=dict(
            collapsed_gain=float(g),
            pair_gain=float(g0),
            ratio=float(g / g0),
            collapsed_loss=float(bold - g),
            pair_loss=float(bold - g0),
        ),
    )
    if k <= 12:
        G = gram(N, sb, lam)
        target_b = fmpq_mat([[int(v == (0, 0))] for v in sb])
        bfull = 1 - G.solve(target_b)[sb.index((0, 0)), 0]
        require(
            bold - g >= bfull and bold - g0 >= bfull,
            "bold - g >= bfull and bold - g0 >= bfull",
        )
        out["full_gain"] = str(bold - bfull)
    return out


def run():
    for N in [4, 8, 16, 32]:
        direct = autocor(orbit(1, N))
        for h in range(-N, N + 1):
            for d in range(-3, 4):
                require(ac(N, h, d) == direct[h, d], "ac(N, h, d) == direct[h, d]")
    rows = []
    for r in [0, 2, 4]:
        for k in [4, 8, 16, 32, 64, 128, 256]:
            result = row(k, r)
            rows.append(result)
    return rows
