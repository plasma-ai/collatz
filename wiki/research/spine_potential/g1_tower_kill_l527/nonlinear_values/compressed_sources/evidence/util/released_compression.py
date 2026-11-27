"""Release a cell coefficient and reduce actual source rows, not image pairs."""

from __future__ import annotations

import json
import sys
import time
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'output'
from .heterogeneous_compression import P, cell_data, det, divexact, dp, mono
from .joint_compression import polynomial_content
from .probe import ck, image, profile


def primitive(row):
    g = polynomial_content(row)
    ck(bool(g), 'nonzero source row')
    return [divexact(p, g) for p in row]


def kernel(mat):
    ncols = len(mat[0])
    rowf = [polynomial_content(row) for row in mat]
    mat = [[divexact(p, g) for p in row] for row, g in zip(mat, rowf)]
    colf = [polynomial_content([row[j] for row in mat]) for j in range(ncols)]
    mat = [[divexact(p, colf[j]) for j, p in enumerate(row)] for row in mat]
    cof = [
        (-1) ** j * det([[row[k] for k in range(ncols) if k != j] for row in mat])
        for j in range(ncols)
    ]
    ck(any(cof), 'full rank on the selected source submatrix')
    common = P([1])
    for g in colf:
        common = divexact(common * g, common.gcd(g))
    return primitive([p * divexact(common, g) for p, g in zip(cof, colf)])


def reduce_rows(rows, weights):
    def lp(row):
        return max((p.degree() + weights[j], j) for j, p in enumerate(row) if p)

    changes = 0
    while True:
        a, b = lp(rows[0]), lp(rows[1])
        if a[1] != b[1]:
            break
        i, j = (0, 1) if a[0] >= b[0] else (1, 0)
        pos = a[1]
        u = rows[i][pos]
        v = rows[j][pos]
        e = u.degree() - v.degree()
        lc = int(u[u.degree()])
        mc = int(v[v.degree()])
        g = gcd(lc, mc)
        old = lp(rows[i])
        rows[i] = primitive(
            [(mc // g) * p - (lc // g) * mono(e) * q for p, q in zip(rows[i], rows[j])]
        )
        ck(lp(rows[i]) < old, 'weighted source reduction strictly descends')
        changes += 1
        ck(changes < 10000, 'bounded row-reduction first test')
    return rows, changes


def attempt(label, r, m):
    start = time.monotonic()
    C, Ds, hs, bl = cell_data(label, 2 * r + 2 * m + 12)
    cols = 2 * m + 2
    mat = []
    for n in range(r + 1, r + m + 1):
        for phase in (0, 1):
            mat.append(
                [
                    mono(C[n - j][0] + phase * Ds[n - j], 2 ** C[n - j][1])
                    for j in range(cols)
                ]
            )
    left = kernel([row[:-1] for row in mat]) + [P([])]
    right = [P([])] + kernel([row[1:] for row in mat])
    weights = [C[r - j][0] + Ds[r - j] if r >= j else 0 for j in range(cols)]
    reduced, changes = reduce_rows([left, right], weights)
    candidates = [
        ('old-left', left),
        ('old-right', right),
        ('reduced-left', reduced[0]),
        ('reduced-right', reduced[1]),
    ]
    for a in (-2, -1, 1, 2):
        for b in (-2, -1, 1, 2):
            if gcd(a, b) != 1:
                continue
            candidates.append(
                (str((a, b)), primitive([a * u + b * v for u, v in zip(*reduced)]))
            )
    output = []
    for name, aa in candidates:
        for row in mat:
            ck(
                not sum((a * b for a, b in zip(aa, row)), P([])),
                'released row satisfies every original equation',
            )
        A = sum(aa, P([]))
        B = P([1, -1]) * A
        for j, aj in enumerate(aa):
            for n in range(r - j + 1):
                e, g = C[n]
                B += aj * (mono(e + Ds[n], 2**g) - mono(e + 1, 2**g))
        A = P([1, -2]) * A
        common = A.gcd(B)
        A = divexact(A, common)
        B = divexact(B, common)
        prof, gain = profile(dp(A), dp(B), bl)
        rootfree = image(dp(A), prof['L']) * image(dp(B), prof['L']) > 0
        output.append(
            dict(
                name=name,
                profile=prof,
                rootfree=rootfree,
                coefficient_degrees=[z.degree() for z in aa],
                source=[dp(A), dp(B)],
            )
        )

    def gain_key(z):
        p = z['profile']
        return Q(2 ** p['primitive_order'] * p['content'], p['U'])

    best = max((z for z in output if z['rootfree']), key=gain_key)
    out = dict(
        label=label,
        r=r,
        m=m,
        changes=changes,
        candidates=output,
        seconds=round(time.monotonic() - start, 3),
    )
    (HERE / ('released_' + label + '_' + str(r) + '_' + str(m) + '.json')).write_text(
        json.dumps(out, indent=2)
    )
    print(
        json.dumps(
            dict(
                label=label,
                r=r,
                m=m,
                changes=changes,
                old_gain=output[0]['profile']['gain_bits'],
                best_name=best['name'],
                best_profile={k: v for k, v in best['profile'].items() if k != 'U'},
                rootfree_count=sum(z['rootfree'] for z in output),
                seconds=out['seconds'],
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        label, r, m = arg.split(',')
        attempt(label, int(r), int(m))
