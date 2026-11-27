"""Literal profiles, complete original evaluators and exact integral helpers."""

from __future__ import annotations
import json
import math
import sys
from pathlib import Path
from fractions import Fraction

LOCAL = Path(__file__).resolve().parent
ASSETS = LOCAL.parent / "assets"
OUTPUT = LOCAL.parent / "output"
sys.set_int_max_str_digits(0)
sys.path.insert(0, str(LOCAL.parents[2] / "evidence/util"))
from model import (
    P,
    Pricer,
    fmpz_mat,
    l1,
    phi_bits,
    poly_kernel_ok,
    window_ok,
    credit,
    word_bits,
)
from core import require, words
from coefficients import system
from flint import ctx, fmpq_mat, nmod_mat
from periodic import prefix_data
import polynomial_kernel as el

ctx.threads = 1
sys.path.insert(0, str(LOCAL))


def encode(row):
    return [[[i, int(c)] for i, c in enumerate(p.coeffs()) if c] for p in row]


def tail_cert(n, bits, R, rv):
    def valuation(x):
        x = abs(int(x))
        return (x & -x).bit_length() - 1 if x else math.inf

    C = prefix_data(bits)
    m = 9 * n + 1
    ex = {
        k: 8 * n * k + (m - k) * (m - k - 1) // 2 + C[m - k]
        for k, r in enumerate(rv)
        if r
    }
    if not ex:
        return None
    top = max(ex.values())
    num = sum(rv[k] * 8**e * 9 ** (top - e) for k, e in ex.items())
    first = valuation(num) + 7 * m
    later = min(
        valuation(rv[k])
        + 24 * n * k
        + 3 * ((m + 1 - k) * (m - k) // 2 + C[m + 1 - k])
        + 7 * (m + 1)
        for k in ex
    )
    bottom = min(valuation(rv[k]) + 3 * e + 7 * m for k, e in ex.items())
    return first, later, bottom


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
