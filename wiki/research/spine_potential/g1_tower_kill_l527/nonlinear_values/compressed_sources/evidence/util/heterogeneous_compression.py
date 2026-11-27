"""Rebuild the two-phase auxiliary on actual nonuniform shallow bursts.

This deliberately does not transport an unchanged Gaussian polynomial.
Every coefficient is solved from the actual two phase equations over Z[x].
All polynomial and evaluated content, source cost, and signs are retained.
"""

from __future__ import annotations

import json
import sys
import time
from math import isqrt
from pathlib import Path

import flint

HERE = Path(__file__).resolve().parents[1] / 'output'
from .probe import ck, image, profile

flint.ctx.threads = 1
P = flint.fmpz_poly


def mono(e, c=1):
    return P([0] * e + [c])


def dp(p):
    return {i: int(c) for i, c in enumerate(p) if c}


def divexact(p, q):
    a, b = divmod(p, q)
    ck(not b, 'exact polynomial division')
    return a


def det(mat):
    n = len(mat)
    rows = [r[:] for r in mat]
    sign = 1
    previous = P([1])
    for k in range(n - 1):
        if not rows[k][k]:
            swap = next((j for j in range(k + 1, n) if rows[j][k]), None)
            if swap is None:
                return P([])
            rows[k], rows[swap] = rows[swap], rows[k]
            sign = -sign
        pivot = rows[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                rows[i][j] = divexact(
                    pivot * rows[i][j] - rows[i][k] * rows[k][j], previous
                )
            rows[i][k] = P([])
        previous = pivot
    return rows[-1][-1] * sign


def cell_data(label, size):
    C = []
    Ds = []
    hs = []
    U = G = 0
    bl = []
    for n in range(size):
        s = n + 1
        D = 4 * s
        if label == 'linear':
            h = 2 * s
        elif label == 'TM':
            h = 2 * s + (n.bit_count() % 2)
        elif label == 'sqrt':
            h = 2 * s + isqrt(s)
        elif label == 'critical':
            h = 3 * s - isqrt(s) - (isqrt(s) ** 2 < s)
        else:
            raise ValueError(label)
        C.append((U, G))
        Ds.append(D)
        hs.append(h)
        bl.append((D, 1))
        bl.extend([(1, 1)] * h)
        U += D + h
        G += h + 1
    return C, Ds, hs, bl


def attempt(label, r, m):
    start = time.monotonic()
    C, Ds, hs, bl = cell_data(label, 2 * r + 2 * m + 10)
    width = 2 * m
    mat = []
    for n in range(r + 1, r + m + 1):
        for phase in (0, 1):
            mat.append(
                [
                    (C[n - j][0] + phase * Ds[n - j], C[n - j][1])
                    for j in range(width + 1)
                ]
            )
    original = mat
    # Remove common 2/x monomials from each row, then each column.
    rowmins = [(min(t[0] for t in row), min(t[1] for t in row)) for row in mat]
    mat = [[(u - e, v - g) for u, v in row] for row, (e, g) in zip(mat, rowmins)]
    colmins = [
        (min(row[j][0] for row in mat), min(row[j][1] for row in mat))
        for j in range(width + 1)
    ]
    mat = [
        [
            mono(u - colmins[j][0], 2 ** (v - colmins[j][1]))
            for j, (u, v) in enumerate(row)
        ]
        for row in mat
    ]
    cof = []
    for j in range(width + 1):
        cof.append(
            (-1) ** j
            * det([[row[k] for k in range(width + 1) if k != j] for row in mat])
        )
    ck(any(cof), 'full row rank in the first-test window')
    maxe = max(z[0] for z in colmins)
    maxg = max(z[1] for z in colmins)
    cof = [z * mono(maxe - e, 2 ** (maxg - g)) for z, (e, g) in zip(cof, colmins)]
    common = cof[0]
    for z in cof[1:]:
        common = common.gcd(z)
    aa = [divexact(z, common) for z in cof]
    for row in original:
        ck(
            not sum((aj * mono(e, 2**g) for aj, (e, g) in zip(aa, row)), P([])),
            'substitution into every original phase equation',
        )
    A = sum(aa, P([]))
    B = (P([1, -1])) * A
    for j, aj in enumerate(aa):
        for n in range(r - j + 1):
            e, g = C[n]
            B += aj * (mono(e + Ds[n], 2**g) - mono(e + 1, 2**g))
    A = P([1, -2]) * A
    common_eval_poly = A.gcd(B)
    A = divexact(A, common_eval_poly)
    B = divexact(B, common_eval_poly)
    prof, gain = profile(dp(A), dp(B), bl)
    L = prof['L']
    ai, bi = image(dp(A), L), image(dp(B), L)
    out = dict(
        label=label,
        r=r,
        m=m,
        profile=prof,
        rootfree=ai * bi > 0,
        coefficient_degrees=[z.degree() for z in aa],
        specialized_common_degree=common_eval_poly.degree(),
        input_fillers=hs[: r + m + 2],
        seconds=round(time.monotonic() - start, 3),
    )
    (HERE / ('hetero_' + label + '_' + str(r) + '_' + str(m) + '.json')).write_text(
        json.dumps(
            out | {'A': dp(A), 'B': dp(B), 'cell_coefficients': [dp(z) for z in aa]},
            indent=2,
        )
    )
    print(
        json.dumps(out | {'profile': {k: v for k, v in prof.items() if k != 'U'}}),
        flush=True,
    )
    return out


def main():
    # Command-line cases allow a bounded sequential first pass.
    rows = []
    for arg in sys.argv[1:]:
        label, r, m = arg.split(',')
        rows.append(attempt(label, int(r), int(m)))
    (HERE / 'heterogeneous_compression.json').write_text(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
