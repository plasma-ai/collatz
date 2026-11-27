"""Extra-column minors: aligned integer coefficient lattice, exact root checks."""

from __future__ import annotations
from math import gcd
from flint import fmpz_mat, fmpz_poly
from .core import bank, det_poly, evalmod, vp


def value_order(poly, initial=256):
    prec = initial
    while True:
        value = evalmod(poly, bank(3, 1, 10, prec), 1 << prec)
        if value:
            return vp(value, 2)
        prec *= 2
        if not prec < 1 << 20:
            raise ValueError('Exact evidence obligation failed: prec < 1 << 20')


def one(n, stride):
    cols = [stride * j for j in range(n + 1)]
    vectors = []
    orders = []
    for omit in range(n + 1):
        p, _, _ = det_poly(list(range(n)), cols[:omit] + cols[omit + 1 :], 3, 1, 10)
        vectors.append(p)
        orders.append(value_order(p))
    K = max(orders)
    mat = fmpz_mat([[c << K - v for c in p] for p, v in zip(vectors, orders)])
    det = mat.det()
    if not det != 0:
        raise ValueError('Exact evidence obligation failed: det != 0')
    reduced, transform = mat.lll(transform=True)
    if not transform * mat == reduced:
        raise ValueError('Exact evidence obligation failed: transform * mat == reduced')
    polys, result = ([], [])
    for i in range(n + 1):
        p = [int(reduced[i, j]) for j in range(n + 1)]
        co = gcd(*p)
        p = [c // co for c in p]
        while p[-1] == 0:
            p.pop()
        polys.append(fmpz_poly(p))
        V = value_order(p, K + 64)
        H = sum((abs(c) for c in p)).bit_length()
        result.append(
            dict(
                V=V,
                H=H,
                margin=V - H,
                deg=len(p) - 1,
                content_bits=co.bit_length(),
                content_v2=vp(co, 2),
            )
        )
    common = polys[0]
    for p in polys[1:]:
        common = common.gcd(p)
    pair_gcds = [polys[0].gcd(p).degree() for p in polys[1:]]
    return dict(
        n=n,
        stride=stride,
        K=K,
        input_orders=orders,
        determinant_bits=abs(int(det)).bit_length(),
        basis=result,
        pair_gcds=pair_gcds,
        total_gcd_degree=common.degree(),
    )
