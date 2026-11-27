"""Replay complete determinant, saturation and prefix-factor witnesses."""
from __future__ import annotations

import json
import math
from fractions import Fraction as Q

from flint import fmpz_mat
from util import arithmetic as ft, arithmetic as scan
from util.arithmetic import ASSETS, degree, determinant, mul, need, plus, source


def check_form(P, c, C, m):
    N = 2 * m - 2
    need(all(isinstance(x, int) for p in P for x in p), 'integer coefficients')
    need(degree(P) <= m - 1, 'all native degree caps')
    need(
        not any(ft.contact_series(P, {1: c, 2: ft.conv(c, c, N)}, N)),
        'all contact rows',
    )
    need(math.gcd(*(x for p in P for x in p)) == 1, 'full primitive content')
    if C is not None:
        I = ft.I_value(P, C, m)
        need(
            isinstance(I, int) and I % 2**N == 0, 'original integer consumer precision'
        )
        if I:
            need(
                Q(2**N) <= 3 ** (m - 1) * max(1, C * C) * ft.wnorm(P),
                'full source-size floor',
            )


def replay_basis():
    raw = json.loads((ASSETS / 'basis.json').read_text())
    saturated = json.loads((ASSETS / 'saturation.json').read_text())
    need(
        {(r['source'], r['m']) for r in raw}
        == {
            (s, m)
            for s in (
                'half_clock',
                'unit327',
                'x27',
                'nonliteral3',
                'native_cycle',
                'signed_cycle',
            )
            for m in (33, 43)
        },
        'complete determinant input domain',
    )
    need(len(saturated) == 36, 'complete saturated witness domain')
    for row in raw:
        c, C = source(row['source'])
        m = row['m']
        N = 2 * m - 2
        need(c[:N] == row['c'], 'same complete source prefix')
        P = [r['form'] for r in row['rows']]
        det = determinant(P)
        need(
            det == [0] * N + [int(row['determinant_coefficient'])],
            'nonzero monomial determinant',
        )
        for r in row['rows']:
            need(degree(r['form']) == r['degree'], 'exact shifted degree')
            need(
                not any(ft.contact_series(r['form'], {1: c, 2: ft.conv(c, c, N)}, N)),
                'raw contact even when a native cap fails',
            )
            need(
                math.gcd(*(x for p in r['form'] for x in p)) == 1,
                'complete primitive raw row',
            )
            need(ft.wnorm(r['form']) == Q(r['primitive_norm']), 'full primitive norm')
            if r['native']:
                check_form(r['output'], c, C, m)
                need(ft.wnorm(r['output']) == Q(r['norm']), 'full shifted norm')
    for row in saturated:
        c, C = source(row['source'])
        m = row['m']
        N = 2 * m - 2
        cols, contact_rows, _ = ft.capped_rows(c, row['D'], N)
        need(
            len(cols) - fmpz_mat(contact_rows).rank() == row['rank'],
            'entire capped lattice rank',
        )
        for P, w, im in zip(row['forms'], row['norms'], row['images']):
            check_form(P, c, C, m)
            need(ft.wnorm(P) == Q(w), 'saturated output exact price')
            need(scan.image(P, m) == tuple(im), 'complete point image')
            if row['source'] == 'half_clock' and row['D'] >= (28 if m == 33 else 37):
                need(
                    ft.wnorm(P) < Q(4, 3) ** (m - 1),
                    'affordable complete half-clock triple',
                )
        need(scan.rank3(row['images']) == row['image_rank'], 'point image independence')
        if row['image_rank'] == 3:
            det = determinant(row['forms'])
            need(
                det == row['determinant'] and not any(det[:N]),
                'full saturated determinant',
            )
            need(
                sum(x * ft.RHO**a for a, x in enumerate(det)) != 0,
                'point determinant nonzero',
            )
        if row['selected']:
            check_form(row['selected'], c, C, m)
            need(ft.I_value(row['selected'], C, m) != 0, 'same fixed-source escape')
    for rec in json.loads((ASSETS / 'indices.json').read_text()):
        r = next(v for v in raw if v['source'] == rec['source'] and v['m'] == 33)
        s = next(
            v
            for v in saturated
            if v['source'] == rec['source'] and v['m'] == 33 and v['D'] == 22
        )
        T = rec['transition']
        need(
            all(isinstance(x, int) for row in T for x in row),
            'integral module inclusion',
        )
        for i, p in enumerate(r['rows']):
            for j in range(3):
                for a in range(33):
                    x = p['output'][j][a] if a < len(p['output'][j]) else 0
                    y = sum(
                        T[i][k]
                        * (s['forms'][k][j][a] if a < len(s['forms'][k][j]) else 0)
                        for k in range(3)
                    )
                    need(x == y, 'complete saturation inclusion, not only point values')
        idx = abs(int(fmpz_mat(T).det()))
        need(
            idx == int(rec['index'])
            and idx == 2 ** rec['v2_index'] * int(rec['odd_part']),
            'full integral index and odd part',
        )
        c, _ = source(rec['source'])
        cols, contact_rows, fs = ft.capped_rows(c, 22, 64)
        complete = []
        for v in ft.integer_kernel(contact_rows, len(cols)):
            P = [[0] * 23 for _ in range(3)]
            for x, (j, a) in zip(v, cols):
                P[j][a] = x
            P[0] = [
                -sum(P[j][a] * fs[j][ell - a] for j, a in cols if a <= ell)
                for ell in range(23)
            ]
            complete.append([0] * 10 + P[0] + [0] * 10 + P[1] + [0] * 10 + P[2])
        retained = [[x for p in P for x in p + [0] * (33 - len(p))] for P in s['forms']]
        need(
            fmpz_mat(complete).hnf() == fmpz_mat(retained).hnf(),
            'entire capped integral lattice for the index comparison',
        )


def replay_products():
    for row in json.loads((ASSETS / 'products.json').read_text()):
        c, m = row['c'], row['m']
        d = m - 1
        N = 2 * d
        need(c == ft.half_clock(len(c)), 'literal half-clock')
        support = [a for a, x in enumerate(c) if x]
        admissible = 0
        for i, h in enumerate(support[:-1]):
            for j, k in enumerate(support[:-1]):
                delta = max(h + k, max(h, k) + 1, 1)
                if delta <= d and support[i + 1] + support[j + 1] + d - delta >= N:
                    admissible += 1
        need(
            admissible == 0 and not row['products'], 'no direct two-truncation product'
        )
        for r in row['fibers']:
            h, b = r['h'], r['b']
            qmax, rmax = (d - 1, d - 1) if h == 0 else (d - h, d - h - 1)
            cols = [(0, a) for a in range(qmax + 1)] + [(1, a) for a in range(rmax + 1)]
            mat = [
                [
                    int(ell == a) if j == 0 else (c[ell - a] if ell >= a else 0)
                    for j, a in cols
                ]
                for ell in range(N - b)
            ]
            need(
                len(cols) - fmpz_mat(mat).rank() == r['rank'],
                'entire factor-fiber rational rank',
            )
            if not r['rank']:
                continue
            forms = r['full_basis']
            complete = []
            H = c[: h + 1]
            for v in ft.integer_kernel(mat, len(cols)):
                q, rr = [0] * (qmax + 1), [0] * (rmax + 1)
                for x, (j, a) in zip(v, cols):
                    (q if j == 0 else rr)[a] = x
                P = [[-x for x in mul(H, q)], plus(q, mul(H, rr), b=-1), rr]
                complete.append([x for p in P for x in p + [0] * (m - len(p))])
            retained = [[x for p in P for x in p] for P in forms]
            need(
                fmpz_mat(complete).hnf() == fmpz_mat(retained).hnf(),
                'entire integral factor fiber, including odd index',
            )
            for P in forms:
                check_form(P, c, None, m)
                H = c[: h + 1]
                need(
                    not plus(plus(P[0], mul(P[1], H)), mul(P[2], mul(H, H))),
                    'exact source-polynomial factor',
                )
            gram = [
                [
                    sum(
                        x * y * ft.RHO ** (2 * a)
                        for p, q in zip(P, R)
                        for a, (x, y) in enumerate(zip(p, q))
                    )
                    for R in forms
                ]
                for P in forms
            ]
            need([[str(x) for x in G] for G in gram] == r['gram'], 'exact Gram matrix')
            lower = (gram[0][0] * gram[1][1] - gram[0][1] ** 2) / max(
                gram[0][0], gram[1][1]
            )
            need(
                lower == Q(r['lower_squared']) and lower > Q(4, 3) ** (2 * d),
                'entire nonzero factor-fiber lower bound',
            )
    positive = json.loads((ASSETS / 'positive_weights.json').read_text())
    for r in positive:
        m = r['summary']['m']
        c, C = source(r['summary']['source'])
        P = r['witness']['form']
        check_form(P, c, C, m)
        a, b, cc = scan.image(P, m)
        need(a > 0 and b < 0 and cc > 0, 'retained direct positive-C sign guard')
        need(
            ft.wnorm(P) == Q(r['witness']['norm']),
            'complete retained positive guard price',
        )
