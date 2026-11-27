"""Exact scalar deformation and finite rank/contact tests."""

from __future__ import annotations

import math
from functools import cache

from flint import fmpq, fmpq_poly, nmod_mat

from util.polynomial_parameter import WEIGHTS, project, require, tshift


@cache
def source(h, a, delta):
    m = 18 * h // 5
    zs = [fmpq(2) ** 14 / a**11, fmpq(2) ** 13 / a**10]
    ms = [m - delta, m + delta]
    es = [fmpq_poly([1])]
    for s in range(2):
        for k in range(ms[s] + 1, m + h + 1):
            es.append(fmpq_poly([]))
            for i in range(len(es) - 1, 0, -1):
                es[i] += es[i - 1].left_shift(k) * zs[s]
    data = [[{} for _ in range(20)] for _ in range(3)]

    def add(out, e, k, c):
        carry, er = divmod(e + 26 * k, 20)
        out[er][k] = out[er].get(k, fmpq(0)) + c * fmpq(2) ** carry / a**k

    for i, ep in enumerate(es):
        av = ep.right_shift(i * (i + 1) // 2) * (-1) ** i
        for k, c in enumerate(av):
            if not c:
                continue
            add(data[0], 15 * i, k, c)
            for s in range(2):
                for j in range(ms[s] - i + 1):
                    add(data[s + 1], 15 * (i + j), k + j * (j - 1) // 2, c * zs[s] ** j)
    dense = lambda ds: fmpq_poly([ds.get(k, 0) for k in range(max(ds, default=-1) + 1)])
    A, B0, B1 = [[dense(ds) for ds in row] for row in data]
    b = fmpq(a, 2) ** 10
    C = [(B0[e] - b * B1[e] + b * A[e]) / a**10 for e in range(20)]
    return A, C


@cache
def columns(h, a):
    rows, outs = [], []
    for delta in range(-(h // 6), h // 6 + 2):
        A, C = source(h, a, delta)
        for e in range(20):
            AA, CC = tshift(A, e), tshift(C, e)
            pa = project(AA)
            rows.append(
                [project(tshift(AA, k)) - w * pa for k, w in list(WEIGHTS.items())[1:]]
            )
            outs.append([pa, project(CC)])
    return rows, outs


def modq(q, prime):
    return int(q.p) % prime * pow(int(q.q) % prime, -1, prime) % prime


def blocks(cols, d, prime):
    n, nb = len(cols), len(cols[0])
    degrees = [max(c[e].degree() for c in cols) for e in range(nb)]
    lengths = [L + d + 1 for L in degrees]
    offsets, total = [], 0
    for length in lengths:
        offsets.append(total)
        total += length
    mat = nmod_mat(total, n * (d + 1), prime)
    for j, col in enumerate(cols):
        for e, poly in enumerate(col):
            for k, v in enumerate(poly):
                if v:
                    c = modq(v, prime)
                    for s in range(d + 1):
                        mat[offsets[e] + k + s, j * (d + 1) + s] = c
    return mat, degrees


def rho_coeffs(a, upto):
    out = [fmpq(0) for _ in range(upto + 1)]
    b = fmpq(a, 2) ** 10
    n = 0
    while n * (n - 1) // 2 <= upto:
        k = n * (n - 1) // 2
        carry, e = divmod(26 * k + 295 * n, 20)
        require(e in WEIGHTS, 'formal bank support')
        c = (1 - b * fmpq(a, 2) ** n) * fmpq(2) ** carry / a ** (k + 11 * n + 10)
        out[k] += WEIGHTS[e] * c
        n += 1
    out[0] += b / a**10
    return out


def v2(q):
    if not q:
        return math.inf
    n, d = int(q.p), int(q.q)
    return (n & -n).bit_length() - (d & -d).bit_length()


def primitive_coeff_row(vals):
    den = math.lcm(*(int(c.q) for c in vals))
    ints = [int(c * den) for c in vals]
    g = math.gcd(*ints)
    return [x // g for x in ints] if g else ints
