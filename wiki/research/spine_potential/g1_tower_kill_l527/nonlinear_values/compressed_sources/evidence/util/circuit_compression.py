"""Full circuit-source repair for one released compressed coefficient.

Every maximal cofactor circuit is retained before polynomial row reduction.
No assertion of saturation or optimality is inferred from the resulting rows.
"""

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
from .probe import bits, ck, image, norm, poly, w
from .released_compression import primitive


def reduce_rows(rows, weights):
    def lp(row):
        return max((p.degree() + weights[j], j) for j, p in enumerate(row) if p)

    rows = [r[:] for r in rows]
    changes = 0
    while True:
        leading = {}
        collision = None
        for i, row in enumerate(rows):
            lead = lp(row)
            if lead[1] in leading:
                collision = (i, leading[lead[1]])
                break
            leading[lead[1]] = i
        if collision is None:
            break
        i, j = collision
        if lp(rows[i]) < lp(rows[j]):
            i, j = j, i
        pos = lp(rows[i])[1]
        u = rows[i][pos]
        v = rows[j][pos]
        e = u.degree() - v.degree()
        lc = int(u[u.degree()])
        mc = int(v[v.degree()])
        g = gcd(lc, mc)
        old = lp(rows[i])
        new = [
            (mc // g) * p - (lc // g) * mono(e) * q for p, q in zip(rows[i], rows[j])
        ]
        if any(new):
            rows[i] = primitive(new)
            ck(lp(rows[i]) < old, 'source reduction strictly descends')
        else:
            rows.pop(i)
        changes += 1
        ck(changes < 20000, 'bounded finite circuit reduction')
    return rows, changes


def attempt(label, r, m):
    started = time.monotonic()
    C, Ds, hs, bl = cell_data(label, 2 * r + 2 * m + 12)
    cols = 2 * m + 2
    original = []
    for n in range(r + 1, r + m + 1):
        for phase in (0, 1):
            original.append(
                [
                    mono(C[n - j][0] + phase * Ds[n - j], 2 ** C[n - j][1])
                    for j in range(cols)
                ]
            )
    rowg = [polynomial_content(row) for row in original]
    mat = [[divexact(p, g) for p in row] for row, g in zip(original, rowg)]
    colg = [polynomial_content([row[j] for row in mat]) for j in range(cols)]
    mat = [[divexact(p, colg[j]) for j, p in enumerate(row)] for row in mat]
    common = P([1])
    for g in colg:
        common = divexact(common * g, common.gcd(g))
    restore = [divexact(common, g) for g in colg]
    minors = {}
    for i in range(cols):
        for j in range(i + 1, cols):
            minors[i, j] = det(
                [[row[k] for k in range(cols) if k not in (i, j)] for row in mat]
            )
    circuits = []
    for omitted in range(cols):
        row = [P([]) for _ in range(cols)]
        for pos, j in enumerate(k for k in range(cols) if k != omitted):
            row[j] = (-1) ** pos * minors[min(j, omitted), max(j, omitted)] * restore[j]
        circuits.append(primitive(row))
    weights = [C[r - j][0] + Ds[r - j] if r >= j else 0 for j in range(cols)]
    reduced, changes = reduce_rows(circuits, weights)
    ck(
        len(reduced) == 2,
        'two independent reduced rows in the released rational kernel',
    )
    candidates = [('circuit-' + str(i), z) for i, z in enumerate(circuits)]
    candidates += [('reduced-' + str(i), z) for i, z in enumerate(reduced)]
    for a in (-2, -1, 1, 2):
        for b in (-2, -1, 1, 2):
            if gcd(a, b) == 1:
                candidates.append(
                    (str((a, b)), primitive([a * u + b * v for u, v in zip(*reduced)]))
                )
    terms, G = w.series_terms(bl)
    precision = terms[-1][1] + G[-1]
    mod = 2**precision
    fmod = w.two_adic_value_mod(poly(bl), precision)
    output = []
    for name, aa in candidates:
        for row in original:
            ck(
                not sum((a * b for a, b in zip(aa, row)), P([])),
                'every reduced row retains all original coefficient equations',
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
        Ad, Bd = dp(A), dp(B)
        L = max(A.degree(), B.degree())
        ai, bi = image(Ad, L), image(Bd, L)
        residual = (ai * fmod - bi) % mod
        ck(bool(residual), 'tail certifies exact residual')
        T = w.v2(residual)
        g = gcd(ai, bi)
        U = norm(Ad, L) + norm(Bd, L)
        gain = Q(2 ** (T - w.v2(g)) * g, U)
        row = dict(
            name=name,
            L=L,
            T=T,
            content=g,
            U=U,
            primitive_order=T - w.v2(g),
            gain_bits=bits(gain),
            rootfree=ai * bi > 0,
            source=[Ad, Bd],
            coefficient_degrees=[z.degree() for z in aa],
        )
        output.append(row)

    def key(z):
        return Q(2 ** z['primitive_order'] * z['content'], z['U'])

    best = max((z for z in output if z['rootfree']), key=key)
    out = dict(
        label=label,
        r=r,
        m=m,
        changes=changes,
        rows=output,
        seconds=round(time.monotonic() - started, 3),
    )
    (HERE / ('circuit_' + label + '_' + str(r) + '_' + str(m) + '.json')).write_text(
        json.dumps(out, indent=2)
    )
    print(
        json.dumps(
            dict(
                label=label,
                r=r,
                m=m,
                changes=changes,
                rows=len(output),
                best={k: v for k, v in best.items() if k not in ('source', 'U')},
                seconds=out['seconds'],
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        label, r, m = arg.split(',')
        attempt(label, int(r), int(m))
