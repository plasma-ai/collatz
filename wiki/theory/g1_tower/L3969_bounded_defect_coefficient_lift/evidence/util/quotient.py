# ruff: noqa: E402
"""Full original quotient, source minima, and circuit geometry diagnostics."""

from __future__ import annotations

import math
from time import monotonic

from flint import fmpq_mat
from guards import require
from morphic import csk, fast_setup

Q = csk.Q
pc = csk.pc


def run(n):
    began = monotonic()
    f, _, s, bits = fast_setup(5 * n + 25)
    m, D = (4 * n, 2 * n)
    C, E, W = csk.mr.original_data(f, n, m)
    E = [[27 * x for x in E[0]], [19 * x + 16 * y for x, y in zip(*E)]]
    W = [sum(col) for col in zip(*E)]
    source = (16 * s - 19) * pow(27, -1, 1 << bits) % (1 << bits)
    metric = pc.norm_hull(C, E, W)
    require(metric['rank'] == 2, "metric['rank'] == 2")
    info = pc.image_data(C, E, source)
    H = info['value']
    require(
        info['slope'] == 0 and info['determinant'] == H,
        "info['slope'] == 0 and info['determinant'] == H",
    )
    rows, Z = pc.qh.jm.normalized_chart(metric['rows'], source % (1 << H), H)
    minima = pc.qh.jm.lib.minima.certified_minima(rows)
    hull = metric['hull']
    points = [v['point'] for v in hull]
    area = (
        sum(
            (
                pc.qh.det(points[i], points[(i + 1) % len(points)])
                for i in range(len(points))
            )
        )
        / 2
    )
    forms = []
    for v in minima['vectors']:
        pair = [sum((x * y for x, y in zip(row, v))) for row in Z]
        gcd = math.gcd(*(int(x) for x in pair))
        pair = [x / gcd for x in pair]
        for i in range(len(points)):
            p, q = (points[i], points[(i + 1) % len(points)])
            alpha = pc.qh.det(pair, q) / pc.qh.det(p, q)
            beta = pc.qh.det(p, pair) / pc.qh.det(p, q)
            if alpha < 0 or beta < 0:
                continue
            b = [
                alpha * x + beta * y
                for x, y in zip(hull[i]['lift'], hull[(i + 1) % len(points)]['lift'])
            ]
            require(
                all((not sum((x * y for x, y in zip(row, b))) for row in C)),
                'all((not sum((x * y for x, y in zip(row, b))) for row in C))',
            )
            record = csk.mr.paid_form(b, E, W, source, bits)
            charge = Q(record['charge'])
            require(charge == alpha + beta, 'charge == alpha + beta')
            record['exact_gain_positive'] = charge < 1 << record['H']
            record['source_cutoff'] = H
            record['primitive_norm_bits'] = math.log2(
                sum((abs(int(x)) for x in record['pair']))
            )
            record['coefficient_price_excess'] = (
                csk.mt.logq(charge) - record['primitive_norm_bits']
            )
            forms.append(record)
            break
    trailing = list(range(D - n - 1, D + 1))
    aug = [[row[j] for j in trailing] for row in C + E]
    sol = fmpq_mat(aug).solve(fmpq_mat([[0, 0]] * n + [[1, 0], [0, 1]]))
    dilation = max(
        (
            sum(
                (
                    W[j] * abs(sol[i, 0] * p[0] + sol[i, 1] * p[1])
                    for i, j in enumerate(trailing)
                )
            )
            for p in points
        )
    )
    supports = [tuple((i for i, x in enumerate(rec['lift']) if x)) for rec in hull]
    out = dict(
        n=n,
        H=H,
        vertices=len(hull),
        supports=supports,
        area_log2=csk.mt.logq(area),
        area_gain=(H + csk.mt.logq(area)) / 2,
        trailing_dilation_log2=csk.mt.logq(dilation),
        forms=forms,
        seconds=monotonic() - began,
    )
    return out
