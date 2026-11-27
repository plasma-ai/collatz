"""Exact constrained head ideals and retained integral affine lifts."""

from __future__ import annotations

import contextlib
import io
import json
import math
import time
from fractions import Fraction

from model import (
    P,
    Pricer,
    fmpz_mat,
    l1,
    phi_bits,
    poly_kernel_ok,
    window_ok,
    word_bits,
    credit,
)
from core import require, words
from coefficients import system
from flint import ctx, fmpq_mat
import eliminate as el

ctx.threads = 1


def bits_for(n, name):
    if name.startswith("mask"):
        mask = int(name[4:])
        bits = [0] * (9 * n + 2)
        bits[6 * n + 1 : 9 * n] = [(mask >> i) & 1 for i in range(3 * n - 1)]
        return bits
    if name == "struct":
        return word_bits(n)
    if name == "edgeR":
        return [int(j == 9 * n - 1) for j in range(9 * n + 2)]
    if name == "edgeRR":
        return [int(j in (9 * n - 2, 9 * n - 1)) for j in range(9 * n + 2)]
    if name == "expensive":
        require(n == 10, "expensive fixture order")
        bits = [0] * (9 * n + 2)
        bits[6 * n + 1 : 9 * n] = list(map(int, "11000001000111111111111110011"))
        return bits
    return words(n, name, seed=1)


def constrained(n, t, bits, h, delta=0):
    old = el.system
    oh = n * n - h * h // 4 + delta

    def sy(n, ph, t):
        coords, eq = old(n, ph, t)
        for j, (k, e) in enumerate(coords):
            if k < h or (k == h and e != oh):
                eq[("head", k, e)] = 1 << j
        return coords, eq

    try:
        el.system = sy
        with contextlib.redirect_stdout(io.StringIO()):
            info, rows = el.eliminate(n, bits, t)
    finally:
        el.system = old
    return info, rows


def nearest(x):
    return (2 * int(x.numerator) + int(x.denominator)) // (2 * int(x.denominator))


def reduce_affine(r, Z):
    """An exact coset lift, not a closest-vector or negative-minimum certificate."""
    if not Z.nrows():
        return r
    Z = Z.lll()
    G = Z * Z.transpose()
    # First project simultaneously, then exact coordinate descent in the LLL basis.
    coeff = fmpq_mat(G).solve(fmpq_mat(Z * r.transpose()))
    r = r - fmpz_mat([[nearest(coeff[i, 0]) for i in range(coeff.nrows())]]) * Z
    for _ in range(20):
        change = False
        for i in reversed(range(Z.nrows())):
            dot = sum(int(r[0, j]) * int(Z[i, j]) for j in range(Z.ncols()))
            norm = int(G[i, i])
            a = (2 * dot + norm) // (2 * norm)
            if a:
                r = r - fmpz_mat([[a * int(Z[i, j]) for j in range(Z.ncols())]])
                change = True
        if not change:
            break
    return r


def from_vector(v, coords, n):
    polys = [[] for _ in range(2 * n + 1)]
    for j, (k, e) in enumerate(coords):
        if len(polys[k]) <= e:
            polys[k] += [0] * (e + 1 - len(polys[k]))
        polys[k][e] = int(v[0, j])
    return list(map(P, polys))


def run(n, t, name, h, delta=0):
    start = time.monotonic()
    bits = bits_for(n, name)
    info, rows = constrained(n, t, bits, h, delta)
    oh = n * n - h * h // 4 + delta
    a = [int(R[h][oh]) for R in rows]
    g = math.gcd(*a)
    out = dict(n=n, t=t, name=name, h=h, head_excess=delta, dim=len(rows), head_ideal=g)
    if not g:
        print(json.dumps(out), flush=True)
        return out
    coords, _ = system(n, phi_bits(n, bits), t)
    L = fmpz_mat([[int(R[k][e]) for k, e in coords] for R in rows])
    HM, U = fmpz_mat([[x] for x in a]).hnf(transform=True)
    require(U * fmpz_mat([[x] for x in a]) == HM, "head HNF identity")
    require(abs(int(U.det())) == 1, "unimodular integral head transformation")
    nz = [i for i in range(HM.nrows()) if HM[i, 0]]
    require(len(nz) == 1 and abs(int(HM[nz[0], 0])) == g, "exact head gcd ideal")
    new = U * L
    gi = nz[0]
    r = fmpz_mat([[new[gi, j] for j in range(new.ncols())]])
    zz = [i for i in range(new.nrows()) if i != gi]
    Z = (
        fmpz_mat([[new[i, j] for j in range(new.ncols())] for i in zz])
        if zz
        else fmpz_mat(0, new.ncols())
    )
    r = reduce_affine(r, Z)
    Rg = from_vector(r, coords, n)
    candidates = [R for R in rows if R[h]] + [Rg]
    Rbest = min(candidates, key=lambda R: Fraction(l1(R), abs(int(R[h][oh]))))
    pr = Pricer(n, t, bits)
    out["lifts"] = []
    for label, R in [("gcd", Rg), ("ratio", Rbest)]:
        c = int(R[h][oh])
        require(
            all(not p for p in R[:h]) and R[h] == P([0] * oh + [c]),
            "minimal monomial head",
        )
        require(
            window_ok(n, t, R) and poly_kernel_ok(n, phi_bits(n, bits), R),
            "all equations and windows",
        )
        H = l1(R)
        rv = pr.rv(R, 3, max(p.degree() for p in R))
        tau = Fraction(2 ** (24 * n + 7), 3 ** (16 * n + 5))
        cone = sum(abs(r) * tau ** (k - h) for k, r in enumerate(rv) if k > h) / abs(
            rv[h]
        )
        A, B = pr.profile_pair(R)
        data = dict(
            label=label,
            c=c,
            H=H,
            log2H=math.log2(H),
            log2ratio=math.log2(H / abs(c)),
            cone=float(cone),
            head_dominates=cone < Fraction(1, 2),
            ratio_test=H <= abs(c) * 2**n,
            surplus_bound=credit(n, t) - math.log2(H),
            strict3=pr.native(R, 3)[2],
            strict5=pr.native(R, 5)[2],
            Q_nonzero=bool(B),
            absP_lt6absQ=bool(B) and abs(A) < 6 * abs(B),
        )
        if cone < Fraction(1, 2):
            require(B and abs(A) < 6 * abs(B), "head cone original nonvanishing")
        out["lifts"].append(data)
        data["head_excess"] = delta
        data["slope_ok"] = all(
            next(e for e in range(p.degree() + 1) if p[e]) >= oh - n * (k - h)
            for k, p in enumerate(R)
            if k > h and p
        )
    out["seconds"] = round(time.monotonic() - start, 2)
    print(json.dumps(out), flush=True)
    return out
