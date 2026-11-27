"""Literal cofactor lift of a mod-three source character, with all costs paid."""

from checks import require
import argparse
import json
from math import gcd
from pathlib import Path
from flint import fmpz_mat
from source import check, pair_record, reset_source
from character import modrank


def pivots_mod3(rows, order):
    a = [[int(x) % 3 for x in r] for r in rows]
    rank = 0
    cols = []
    for j in order:
        pivot = next((i for i in range(rank, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = (a[pivot], a[rank])
        inv = pow(a[rank][j], -1, 3)
        a[rank] = [x * inv % 3 for x in a[rank]]
        for i in range(rank + 1, len(a)):
            mult = a[i][j]
            if mult:
                a[i] = [(x - mult * y) % 3 for x, y in zip(a[i], a[rank])]
        rank += 1
        cols.append(j)
        if rank == len(a):
            break
    return cols


def run(D):
    L = 19 * D // 10 + 1
    c = reset_source('ramp', 4, 1, L + 2 * D + 100)
    rows = [[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)]
    char = [c[D - j] for j in range(D + 1)]
    R = len(rows)
    check(
        modrank(rows) == R and modrank(rows + [char]) == R + 1,
        'source cut has a prime-three character',
    )
    result = dict(D=D, L=L, lifts=[])
    for direction in ('left', 'right'):
        order = list(range(D + 1)) if direction == 'left' else list(range(D, -1, -1))
        cols = pivots_mod3(rows, order)
        C = fmpz_mat([[r[j] for j in cols] for r in rows])
        det = int(C.det())
        check(det % 3 != 0, 'unit minor')
        adj = C.inv() * det
        check(all((x.denominator == 1 for x in adj)), 'integer adjugate')
        recs = []
        for free in range(D + 1):
            if free in cols:
                continue
            solved = adj * fmpz_mat([[r[free]] for r in rows])
            B = [0] * (D + 1)
            B[free] = det
            for j, a in zip(cols, solved):
                B[j] = -int(a)
            g = gcd(*B)
            B = [x // g for x in B]
            if sum((x * y for x, y in zip(B, char))) % 3 == 0:
                continue
            rec = pair_record(B, c, D, L, 1)
            rec.update(
                free_column=free,
                coefficient_gcd=str(g),
                max_coefficient_bits=max((abs(x).bit_length() for x in B)),
            )
            recs.append(rec)
        check(recs, 'some free direction lifts the character')
        best = max(recs, key=lambda r: r['paid_margin'])
        result['lifts'].append(
            dict(
                direction=direction,
                minor_bits=abs(det).bit_length(),
                count=len(recs),
                best=best,
                pivot_columns=cols,
            )
        )
    return result
