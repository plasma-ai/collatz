"""Selected-zero matchings, mixed-grid paths and literal controls."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from . import cylinders as arithmetic
from .cylinders import require


def zero_matching(bands, m):
    N = K2 = K3 = 0
    for F, P in bands:
        fs = Counter((a % m for a in F))
        ps = Counter((p % m for p in P))
        for u, f in fs.items():
            p = ps.get(u, 0)
            n = f * p
            N += n
            K2 -= n * (f + p - 1)
            K3 += 2 * n * (f * f + p * p + 3 * f * p - 3 * f - 3 * p + 2)
    nu = N**3 + 3 * N * K2 + K3
    require(nu >= 0 and nu % 6 == 0, "nu >= 0 and nu % 6 == 0")
    return nu


def test(B, bands):
    bound = 2 ** ((9 * B + 9) // 10)

    @lru_cache(None)
    def nu(k, ell):
        if k > 2 and nu(k - 1, ell) == 0:
            return 0
        if ell and nu(k, ell - 1) == 0:
            return 0
        return zero_matching(bands, 2**k * 3**ell)

    @lru_cache(None)
    def path(k, ell):
        now = nu(k, ell)
        if now == 0 or 2**k * 3**ell >= bound:
            return (Fraction(0), [])
        choices = []
        for p, child in ((2, (k + 1, ell)), (3, (k, ell + 1))):
            nxt = nu(*child)
            toll = max(Fraction(0), Fraction(p * p * nxt - now, p * p * B * B))
            future, route = path(*child)
            choices.append(
                (
                    max(toll, future),
                    [
                        {
                            "m": 2**k * 3**ell,
                            "nu": now,
                            "p": p,
                            "next": nxt,
                            "toll_over_B2": str(toll),
                        }
                    ]
                    + route,
                )
            )
        return min(choices, key=lambda item: (item[0], len(item[1])))

    toll, route = path(2, 0)
    cells = []
    for k in range(2, (9 * B + 9) // 10):
        ell = 0
        while 2**k * 3**ell < bound:
            now = nu(k, ell)
            if now:
                t2 = max(Fraction(0), Fraction(4 * nu(k + 1, ell) - now, 4 * B * B))
                t3 = max(Fraction(0), Fraction(9 * nu(k, ell + 1) - now, 9 * B * B))
                cells.append(
                    {
                        "m": 2**k * 3**ell,
                        "k": k,
                        "ell": ell,
                        "nu": now,
                        "two": str(t2),
                        "three": str(t3),
                        "best": str(min(t2, t3)),
                    }
                )
            ell += 1
    row = {
        "B": B,
        "initial": nu(2, 0),
        "path_toll": str(toll),
        "route": route,
        "worst": max(cells, key=lambda a: Fraction(a["best"]), default={}),
        "cells": cells,
    }
    return row


def controls():
    bands = [([1, 2, 5], [0, 2, 4]), ([8, 9], [8, 11])]
    edges = [(b, a, p) for b, (F, P) in enumerate(bands) for a in F for p in P]
    triples = [
        tt
        for tt in permutations(edges, 3)
        if len({a for _, a, _ in tt}) == len({p for _, _, p in tt}) == 3
    ]
    rows = []
    for m in (1, 2, 3, 4, 6, 8, 9, 12):
        coarse = [tt for tt in triples if all(((a - p) % m == 0 for _, a, p in tt))]
        require(
            zero_matching(bands, m) == len(coarse),
            "zero_matching(bands, m) == len(coarse)",
        )
        U, V = ([0] * 3, [0] * 3)
        for tt in coarse:
            q = [(a - p) // m for _, a, p in tt]
            s = [(-1) ** (z % 2) for z in q]
            c = [3 * int(z % 3 == 0) - 1 for z in q]
            for arr, out in ((s, U), (c, V)):
                out[0] += arr[0]
                out[1] += arr[0] * arr[1]
                out[2] += arr[0] * arr[1] * arr[2]
        require(
            8 * zero_matching(bands, 2 * m) == len(coarse) + 3 * U[0] + 3 * U[1] + U[2],
            "8 * zero_matching(bands, 2 * m) == len(coarse) + 3 * U[0] + 3 * U[1] + U[2]",
        )
        require(
            27 * zero_matching(bands, 3 * m)
            == len(coarse) + 3 * V[0] + 3 * V[1] + V[2],
            "27 * zero_matching(bands, 3 * m) == len(coarse) + 3 * V[0] + 3 * V[1] + V[2]",
        )
        rows.append({"m": m, "nu": len(coarse), "U": U, "V": V})
    toy = [([100 * i + (0 if i < 3 else 4)], [100 * i]) for i in range(6)]
    require(zero_matching(toy, 4) == 120, "zero_matching(toy, 4) == 120")
    require(zero_matching(toy, 8) == 6, "zero_matching(toy, 8) == 6")
    zero = [([100 * i], [100 * i]) for i in range(12)]
    nonzero = [([100 * i + 1], [100 * i]) for i in range(12)]
    require(zero_matching(zero, 4) == 1320, "zero_matching(zero, 4) == 1320")
    require(zero_matching(nonzero, 4) == 0, "zero_matching(nonzero, 4) == 0")
    for size in (16, 32, 64):
        base = 3
        while 2 ** (base + 1) <= 96 * size:
            base += 1
        generic = []
        for j in range(1, size + 1):
            b = base + j
            p = 2**b + 4
            a = p + 96 * j
            require(2**b <= p < a < 2 ** (b + 1), "2 ** b <= p < a < 2 ** (b + 1)")
            require(
                arithmetic.valuation(a) == arithmetic.valuation(p) == 2,
                "arithmetic.valuation(a) == arithmetic.valuation(p) == 2",
            )
            generic.append(([a // 4], [p // 4]))
        expected = size * (size - 1) * (size - 2)
        require(
            all((zero_matching(generic, m) == expected for m in (4, 8, 12))),
            "all((zero_matching(generic, m) == expected for m in (4, 8, 12)))",
        )
    return rows
