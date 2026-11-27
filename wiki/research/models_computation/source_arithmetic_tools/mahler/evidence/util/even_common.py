"""Exact full-source polynomial operations for the even-block replays."""

from __future__ import annotations

import math
from fractions import Fraction as F
from pathlib import Path

from flint import fmpq_mat, fmpq_poly, fmpz_mat, nmod_mat

from . import recurrent_sources as pc
from .checks import require as demand
from .separated_replay import det as det, fq, pol

BASE = Path(__file__).resolve().parents[1] / 'assets'
X = fmpq_poly([0, 1])
PRIME = 1000000007


def coeff(p):
    return [F(str(v)) for v in p.coeffs()]


def primitive(p):
    if not p:
        return p
    cs = coeff(p)
    ell = math.lcm(*(v.denominator for v in cs))
    g = math.gcd(*(int(v * ell) for v in cs))
    return p * fq(F(ell, g))


def order(p):
    return next((i for i, v in enumerate(p.coeffs()) if v), 10**9)


def normalize(row):
    g = pol(0)
    for p in row:
        g = g.gcd(p)
    row = [p // g for p in row]
    cs = [v for p in row for v in coeff(p)]
    ell = math.lcm(*(v.denominator for v in cs))
    gg = math.gcd(*(int(v * ell) for v in cs))
    return [p * fq(F(ell, gg)) for p in row], g * fq(F(gg, ell))


def summary(p):
    p = primitive(p)
    cs = [int(v) for v in p.coeffs()]
    return dict(
        degree=p.degree(),
        order=order(p),
        terms=sum(bool(v) for v in cs),
        bits=max(abs(v).bit_length() for v in cs),
        coefficients=[str(v) for v in cs],
    )


def eliminate(A, rows, cols, pivrows, pivcols):
    R = [rows.index(i) for i in pivrows]
    C = [cols.index(i) for i in pivcols]
    a, b = A[R[0]][C[0]], A[R[0]][C[1]]
    c, d = A[R[1]][C[0]], A[R[1]][C[1]]
    delta = a * d - b * c
    rr = [i for i in range(len(rows)) if i not in R]
    cc = [j for j in range(len(cols)) if j not in C]
    N0 = [-d * A[R[0]][j] + b * A[R[1]][j] for j in cc]
    N1 = [c * A[R[0]][j] - a * A[R[1]][j] for j in cc]
    S = []
    divisors = []
    for i in rr:
        row = [
            delta * A[i][j] + A[i][C[0]] * N0[k] + A[i][C[1]] * N1[k]
            for k, j in enumerate(cc)
        ]
        row, div = normalize(row)
        S.append(row)
        divisors.append(div)
    g = delta
    for i in rr:
        g = g.gcd(a * A[i][C[1]] - b * A[i][C[0]])
        g = g.gcd(c * A[i][C[1]] - d * A[i][C[0]])
    return (
        S,
        [rows[i] for i in rr],
        [cols[j] for j in cc],
        dict(delta=delta, N=[N0, N1], gcd=g, divisors=divisors, B=[[a, b], [c, d]]),
    )


def matrix(n, d, J):
    return [
        [
            pol(pc.h(J + t + j, 'actual') / pc.z ** (J + t + j)) * X ** (t * j)
            for j in range(d + 1)
        ]
        for t in range(n)
    ]


def coeffeqs(S, D):
    eq = []
    for sr in S:
        for e in range(D + max(p.degree() for p in sr) + 1):
            vals = [
                F(str(p[e - ell])) if 0 <= e - ell <= p.degree() else F(0)
                for p in sr
                for ell in range(D + 1)
            ]
            if not any(vals):
                continue
            den = math.lcm(*(v.denominator for v in vals))
            ints = [int(v * den) for v in vals]
            g = math.gcd(*ints)
            eq.append([v // g for v in ints])
    return fmpz_mat(eq)


def lift(values, cols, b):
    out = []
    for NN in b['N']:
        z = sum((p * y for p, y in zip(NN, values)), pol(0))
        quot, rem = divmod(z, b['delta'])
        demand(not rem, 'automatic polynomial lift')
        out.append(quot)
    return out


def pairprice(P, n, J):
    d = len(P) - 1
    vals = [F(str(p(fq(pc.q)))) for p in P]
    if not any(vals):
        return dict(zero_specialization=True)
    lam = [v * pc.z ** (-j) for j, v in enumerate(vals)]
    heads = [F(0)]
    for k in range(J + d):
        heads.append(heads[-1] + pc.q ** pc.C(k) * pc.h(k, 'actual'))
    mu = [lam[j] * pc.q ** (-pc.C(j) - J * j) for j in range(d + 1)]
    U = sum(mu)
    V = sum(mu[j] * heads[J + j] for j in range(d + 1))
    raw = [27 * U, 35 * U + pc.c * V]
    den = math.lcm(*(v.denominator for v in raw))
    ints = [int(v * den) for v in raw]
    g = math.gcd(*ints)
    if g == 0:
        return dict(zero_specialization=False, zero_pair=True)
    a, b = [x // g for x in ints]
    H = max(abs(a), abs(b)).bit_length()
    precision = H + 200
    rr = (a * pc.residue(precision, 'actual') + b) % (1 << precision)
    demand(bool(rr), 'resolved valuation')
    K = pc.v2(rr)
    keys = {
        m: pc.v2(vals[m]) + pc.tape(J + m, 'actual') for m in range(n, d + 1) if vals[m]
    }
    low = min(keys.values())
    arg = [m for m, x in keys.items() if x == low]
    return dict(
        zero_specialization=False,
        zero_pair=False,
        pair=[str(a), str(b)],
        denominator=str(den),
        content=str(g),
        K=K,
        H=H,
        margin=K - H,
        minimum=arg,
        useful=len(arg) % 2 == 1,
    )


def modrank(A):
    return nmod_mat([[int(x) % PRIME for x in row] for row in A.tolist()], PRIME).rank()


def saturate(B):
    H = B.transpose().hnf()
    rows = [i for i in range(H.nrows()) if any(H[i, j] for j in range(H.ncols()))]
    demand(len(rows) == B.nrows(), 'full rank for thin saturation')
    T = fmpz_mat([[int(H[i, j]) for j in range(H.ncols())] for i in rows])
    C = fmpq_mat(T.transpose()).inv() * fmpq_mat(B)
    demand(
        all(x.denominator == 1 for row in C.tolist() for x in row),
        'thin saturation integral',
    )
    C = fmpz_mat([[int(x) for x in row] for row in C.tolist()])
    S = C.snf()
    demand(all(S[i, i] == 1 for i in range(C.nrows())), 'thin saturation complete')
    return C


def flag_levels(values):
    s = min(pc.v2(v) for row in values for v in row if v)
    Y = [[v // 2**s for v in row] for row in values]
    index = 0
    for unused in range(256):
        if any(sum(row) % 2 for row in Y):
            return s, index
        for j in range(len(Y[0])):
            pivot = next((i for i, row in enumerate(Y) if row[j] % 2), None)
            if pivot is None:
                continue
            for i in range(len(Y)):
                if i != pivot and Y[i][j] % 2:
                    Y[i] = [x - y for x, y in zip(Y[i], Y[pivot])]
            Y[pivot] = [2 * x for x in Y[pivot]]
            index += 1
        demand(
            all(v % 2 == 0 for row in Y for v in row), 'entire next binary intersection'
        )
        Y = [[v // 2 for v in row] for row in Y]
        s += 1
    raise ArithmeticError('useful binary flag unresolved')
