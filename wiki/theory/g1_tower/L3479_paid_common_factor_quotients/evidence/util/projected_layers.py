"""Exact projected evaluation layers; with exact Gram and Gauss certificates."""

from __future__ import annotations
import importlib.util
import json
import math
import sys
import time
from pathlib import Path
from flint import fmpq, fmpq_mat, fmpz_mat
from . import short_lifts as short

lib = short.lib


def log2(x):
    x = fmpq(x)
    if not x:
        return None
    return math.log2(abs(int(x.p))) - math.log2(int(x.q))


def dot(x, y, G):
    return sum((x[i] * G[i, j] * y[j] for i in range(2) for j in range(2)), fmpq(0))


def gauss(G):
    """Gauss-reduce a positive rational Gram matrix, all comparisons exact."""
    a, b = ([1, 0], [0, 1])
    den = math.lcm(*(int(G[i, j].q) for i in range(2) for j in range(2)))
    entries = [int(G[0, 0] * den), int(G[1, 1] * den), int(G[0, 1] * den)]
    common = math.gcd(*entries)
    aa, bb, ab = [v // common for v in entries]
    scalar = fmpq(common, den)
    steps = 0
    while True:
        if bb < aa:
            a, b = (b, a)
            aa, bb = (bb, aa)
        k = (2 * ab + aa) // (2 * aa)
        if k == 0:
            break
        b = [y - k * x for x, y in zip(a, b)]
        bb, ab = (bb - 2 * k * ab + k * k * aa, ab - k * aa)
        steps += 1
        if steps > 100000:
            raise RuntimeError('Gauss cap')
    lib.ck(
        abs(a[0] * b[1] - a[1] * b[0]) == 1,
        'exact certificate: abs(a[0] * b[1] - a[1] * b[0]) == 1',
    )
    lib.ck(
        aa <= bb and 2 * abs(ab) <= aa,
        'exact certificate: aa <= bb and 2 * abs(ab) <= aa',
    )
    lib.ck(
        dot(a, a, G) == scalar * aa, 'exact certificate: dot(a, a, G) == scalar * aa'
    )
    lib.ck(
        dot(b, b, G) == scalar * bb, 'exact certificate: dot(b, b, G) == scalar * bb'
    )
    lib.ck(
        dot(a, b, G) == scalar * ab, 'exact certificate: dot(a, b, G) == scalar * ab'
    )
    return (a, b, scalar * aa, scalar * bb, scalar * ab, steps)


def content(n, t, tape):
    bits = [
        int(tape == 'prefix' and k >= n // 2)
        or int(tape == 'central' and k >= 3 * n)
        or int(tape == 'alternating' and k % 2)
        for k in range(6 * n + 10)
    ]
    D = [0]
    for bit in bits:
        D.append(D[-1] + bit)
    b = lambda k: 29 * k * (k - 1) // 2 + 32 * k + 2 * D[k + 1] + 2
    c = lambda j: (
        36 * (4 * n * j + (j - 1) ** 2 // 4 - j * (j + 1) // 2) + 19 * j + 21 * (j // 2)
    )
    return 2 ** c(t) * 3 ** (b(2 * n + t - 1) - b(2 * n - 1))


def layer(n, t, tape, support=None):
    tick = time.monotonic()
    a, h, W, E = short.source(n, tape, t)
    S = list(range(len(W))) if support is None else list(support)
    rows = short.matrix(h, W, range(4 * n - t, 5 * n), S)
    Bsmall = lib.reduce_paid(lib.kernel(rows), [W[j] for j in S])
    B = []
    for v in Bsmall:
        row = [0] * len(W)
        for j, x in zip(S, v):
            row[j] = x
        B.append(row)
    qp = [short.pair(n, t, h, W, u) for u in B]
    Q = fmpz_mat([q for q, p, r in qp])
    V = fmpz_mat([[sum(q), sum(p)] for q, p, r in qp])
    s = n // 5
    scale = (
        content(n, t, tape) // content(n, s, tape)
        if t >= s
        else fmpq(content(n, t, tape), content(n, s, tape))
    )
    out = dict(
        n=n,
        t=t,
        tape=tape,
        rank=len(B),
        E=E,
        scale_bits=log2(scale),
        support=S if support is not None else 'all',
        basis_full_bits=[r['full_norm_bits'] for q, p, r in qp],
        basis_zero=[r['Q_zero'] and r['P_zero'] for q, p, r in qp],
    )
    if len(B) == 1:
        Es = short.source(n, tape, s)[3]
        lib.ck(
            (Q * Q.transpose())[0, 0] * scale**2 > fmpq(2) ** (2 * Es),
            'terminal layer exceeds the starting precision',
        )
        out.update(
            terminal_logQ=log2((Q * Q.transpose())[0, 0]) / 2,
            terminal_gain=E - qp[0][2]['full_norm_bits'],
            terminal_v2=qp[0][2]['tail_v2'][0],
            seconds=time.monotonic() - tick,
        )
        return out
    G = fmpq_mat(Q * Q.transpose())
    N = fmpq_mat(V.transpose()) * G.inv() * fmpq_mat(V)
    lib.ck(N.det() > 0, 'exact certificate: N.det() > 0')
    H, T = V.hnf(transform=True)
    lib.ck(
        T * V == H and abs(T.det()) == 1,
        'exact certificate: T * V == H and abs(T.det()) == 1',
    )
    HV = fmpz_mat([[H[i, 0], H[i, 1]] for i in range(H.nrows()) if H[i, 0] or H[i, 1]])
    lib.ck(HV.nrows() == 2, 'exact certificate: HV.nrows() == 2')
    index = abs(int(HV.det()))
    M = N.inv()
    PG = fmpq_mat(HV) * M * fmpq_mat(HV.transpose())
    u, v, aa, bb, ab, steps = gauss(PG)
    if n == 10 and t == 2 and (support is not None) and (len(S) == 14):
        lib.ck(
            aa > fmpq(2) ** (2 * E),
            'every fourteen-column vector exceeds common precision',
        )
    lib.ck(
        aa * bb - ab * ab == PG.det(),
        'exact certificate: aa * bb - ab * ab == PG.det()',
    )
    image1 = [sum((u[i] * HV[i, j] for i in range(2))) for j in range(2)]
    image2 = [sum((v[i] * HV[i, j] for i in range(2))) for j in range(2)]
    NQ2 = N[0, 0]
    center = N[0, 1] / NQ2
    tau2 = N[1, 1] - N[0, 1] ** 2 / NQ2
    lib.ck(NQ2 * tau2 == N.det(), 'exact certificate: NQ2 * tau2 == N.det()')
    real_partial = sum(h, fmpq(0))
    tail_upper = h[-1] / 99
    alpha0 = real_partial - center
    lib.ck(
        alpha0 > 0 or alpha0 + tail_upper < 0 or abs(alpha0) < tail_upper,
        'exact certificate: alpha0 > 0 or alpha0 + tail_upper < 0 or abs(alpha0) < tail_upper',
    )
    shear_upper = (abs(alpha0) + tail_upper) ** 2 * NQ2 / tau2
    shear_lower = max(fmpq(0), abs(alpha0) - tail_upper) ** 2 * NQ2 / tau2
    mins = [log2(aa) / 2, log2(bb) / 2]
    lib.ck(
        PG.det() == fmpq(index**2) / N.det(),
        'exact certificate: PG.det() == fmpq(index ** 2) / N.det()',
    )
    Es = short.source(n, tape, s)[3]
    out.update(
        log_index=log2(index),
        log_covol=log2(PG.det()) / 2,
        log_mu1=mins[0],
        log_mu2=mins[1],
        log_ratio=mins[1] - mins[0],
        level_s_mu2=mins[1] + log2(scale),
        E_s=Es,
        log_NQ=log2(NQ2) / 2,
        log_tau=log2(tau2) / 2,
        log_abs_real_center=log2(abs(alpha0)),
        log_shear_lower=log2(shear_lower) / 2 if shear_lower else None,
        log_shear_upper=log2(shear_upper) / 2,
        gauss_steps=steps,
        mu1_q_bits=log2(abs(image1[0])),
        mu1_p_bits=log2(abs(image1[1])),
        seconds=time.monotonic() - tick,
    )
    return out
