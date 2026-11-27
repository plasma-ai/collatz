"""Structural: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from fractions import Fraction
from flint import fmpz_poly
from boundary import raw_kernel, conv


def twisted(k):
    return {(n, n * n): (-1) ** n.bit_count() for n in range(2**k)}


def apply_M(poly, a):
    return {(i + a, j + 2 * a * i + a * a): v for (i, j), v in poly.items()}


def operator_check(k):
    poly = {(0, 0): 1}
    for j in range(k):
        shift = apply_M(poly, 2**j)
        for key, val in shift.items():
            poly[key] = poly.get(key, 0) - val
        poly = {key: val for key, val in poly.items() if val}
    require(poly == twisted(k), 'structural: exact obligation 26')
    lhs = twisted(k + 1)
    rhs = {}
    for (i, j), v in twisted(k).items():
        rhs[2 * i, 4 * j] = v
        rhs[2 * i + 1, 4 * j + 4 * i + 1] = -v
    require(lhs == rhs, 'structural: exact obligation 31')
    mats = {(1, 0, 1)}
    for j in range(k):
        mats = {
            (2 * a, 2 * b + 4 * bit * d, 4 * d) for a, b, d in mats for bit in (0, 1)
        }
    expect = {(2**k, 2 ** (k + 1) * r, 4**k) for r in range(2**k)}
    require(mats == expect, 'structural: exact obligation 37')
    return dict(k=k, terms=len(poly), distinct_branch_matrices=len(mats))


def plateau_source(anchor, count):
    from math import isqrt

    c = [0] * count
    p = 0
    j = anchor
    G = 0
    while p < count:
        c[p] = 2**G
        G += 1
        j += 1
        p += 1 + isqrt(2 * j)
    return c


def plateau_check():
    c = plateau_source(8, 300)
    K = raw_kernel(c, 32, 56)
    rr = []
    for i in range(K.nrows()):
        B = [int(K[i, j]) for j in range(K.ncols())]
        A = conv(B, c, 33)
        ap, bp = (fmpz_poly(A), fmpz_poly(B))
        gg = ap.gcd(bp)
        ar, br = (ap // gg, bp // gg)
        rr.append((ar, br))
    a, b = rr[0]
    require(all((a * bb == aa * b for aa, bb in rr)), 'structural: exact obligation 61')
    res = conv(list(b), c, len(c))
    for i, x in enumerate(a):
        res[i] -= int(x)
    order = next((i for i, x in enumerate(res) if x))
    return dict(
        source_rank=K.nrows(),
        reduced_degree=max(a.degree(), b.degree()),
        reduced_order=order,
        A=list(map(int, a)),
        B=list(map(int, b)),
    )
