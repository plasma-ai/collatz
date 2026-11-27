"""Replay full extra-contact witnesses, selected failures and fixed pools."""
from __future__ import annotations

import json
import math
from fractions import Fraction as Q

from flint import fmpq_mat, fmpz_mat
from util import arithmetic as ft, arithmetic as scan
from util.arithmetic import ASSETS, common_positive_sources, need, source


def form(row, c, C, m, s=0):
    P = row['form']
    N = 2 * m - 2 + s
    need(all(len(p) == m for p in P), 'complete native shape')
    need(P[1][-1] == P[2][-1] == 0, 'native caps')
    need(
        not any(ft.contact_series(P, {1: c, 2: ft.conv(c, c, len(c))}, N)),
        'every contact coefficient',
    )
    need(ft.wnorm(P) == Q(row['norm']), 'full exact price')
    need(tuple(row['image']) == scan.image(P, m), 'complete image')
    need(row['content'] == math.gcd(*(x for p in P for x in p)), 'complete content')
    if C is not None:
        I = ft.I_value(P, C, m)
        need(
            int(row['source_value']) == I and I % 2**N == 0,
            'one original integer source',
        )
        need((I == 0) == row['captured'], 'exact source-root predicate')
        if I:
            need(
                abs(I) <= 3 ** (m - 1) * max(1, C * C) * ft.wnorm(P),
                'source factors paid',
            )
    return P


def in_span(P, seed, m):
    images = [scan.image(S, m) for S in seed]
    coeff = fmpq_mat([scan.image(P, m)]) * fmpq_mat(images).inv()
    qq = [Q(str(coeff[0, k])) for k in range(3)]
    need(
        all(
            Q(P[j][a]) == sum(qq[k] * seed[k][j][a] for k in range(3))
            for j in range(3)
            for a in range(m)
        ),
        'full rational-span inclusion',
    )


def main():
    updates = json.loads((ASSETS / 'updates.json').read_text())
    need(
        len(updates) == 15
        and {(r['source'], r['m']) for r in updates}
        == {
            (s, m)
            for s in ('half_clock', 'unit327', 'x27', 'nonliteral3', 'native_cycle')
            for m in (33, 43, 56)
        },
        'complete declared update domain',
    )
    for r in updates:
        c, C = source(r['source'])
        m = r['m']
        N = 2 * m - 2
        for surplus, key in ((0, 'full_rank'), (1, 'one_jet_rank')):
            cols, rows, _ = ft.capped_rows(c, m - 1, N + surplus)
            need(
                len(cols) - fmpz_mat(rows).rank() == r[key],
                'entire normal and extra-contact ranks',
            )
        points = [form(p, c, C, m, 1) for p in r['full_kernel_point_rows']]
        need(
            scan.rank3([scan.image(P, m) for P in points]) == r['kernel_image_rank'],
            'full-kernel point-rank witnesses',
        )
        if r.get('full_kernel_escape'):
            form(r['full_kernel_escape'], c, C, m, 1)
        lifts = [form(p, c, C, m + 1) for p in r['head_lifts']]
        need(
            [[P[1][0], P[2][0]] for P in lifts] == [[1, 0], [0, 1]],
            'explicit integral unit-head lifts',
        )
        need(
            r['head_basis'] == [[1, 0], [0, 1]] and r['head_index'] == '1',
            'entire constant-head image is Z squared',
        )
        if 'cheap_input' in r:
            seed = [form(p, c, C, m) for p in r['cheap_input']]
            need(
                scan.rank3([scan.image(P, m) for P in seed]) == 3,
                'cheap input point independence',
            )
            jets = [
                ft.contact_series(P, {1: c, 2: ft.conv(c, c, len(c))}, N + 1)[N]
                for P in seed
            ]
            need(jets == r['cheap_jets'], 'exact new jet')
            new = [form(p, c, C, m, 1) for p in r['cheap_update']]
            need(len(new) == 3 - int(any(jets)), 'entire rational one-jet dimension')
            need(
                scan.rank3([scan.image(P, m) for P in new]) == len(new),
                'retained rows span the full rational one-jet kernel',
            )
            for P in new:
                in_span(P, seed, m)
            if r['cheap_update_plane']:
                n = r['cheap_update_plane']['normal']
                need(
                    all(
                        sum(x * y for x, y in zip(n, scan.image(P, m))) == 0
                        for P in new
                    ),
                    'exact point plane',
                )
                need(
                    str(n[1] * n[1] - n[0] * n[2])
                    == r['cheap_update_plane']['discriminant'],
                    'exact plane discriminant',
                )
                if r['source'] == 'half_clock':
                    need(
                        n[1] * n[1] - n[0] * n[2] != 0,
                        'half-clock pair has no common finite source',
                    )
    special = next(r for r in updates if r['source'] == 'x27' and r['m'] == 56)
    need(
        special['cheap_update_plane']['normal'] == [1, -28, 784],
        'actual-source captured tangent plane',
    )
    need(
        all(int(r['source_value']) == 0 for r in special['cheap_update']),
        'entire candidate update captured',
    )
    need(
        int(special['full_kernel_escape']['source_value']) != 0,
        'full-lattice repair escapes at unchanged C',
    )

    pools = json.loads((ASSETS / 'pools.json').read_text())
    need(len(pools) == 12, 'complete declared pool domain')
    for r in pools:
        c, C = source(r['source'])
        m0 = r['start_m']
        N0 = 2 * m0 - 2
        seed = [p['form'] for p in r['steps'][0]['forms']]
        residual = [
            ft.contact_series(P, {1: c, 2: ft.conv(c, c, len(c))}, len(c)) for P in seed
        ]
        for step in r['steps']:
            m = step['m']
            t = m - m0
            mat = (
                fmpz_mat([[a[k] for a in residual] for k in range(N0, N0 + t)])
                if t
                else None
            )
            dimension = 3 - (mat.rank() if t else 0)
            need(
                dimension == step['rank'], 'full rational contact-filtration dimension'
            )
            ps = [form(p, c, C, m) for p in step['forms']]
            need(
                scan.rank3([scan.image(P, m) for P in ps]) == dimension,
                'complete surviving rational pool spanned by retained rows',
            )
            for P in ps:
                need(all(not any(p[:t]) for p in P), 'common monomial shift retained')
                in_span([p[t:] for p in P], seed, m0)
            need(
                step['common_positive_sources']
                == common_positive_sources([scan.image(P, m) for P in ps]),
                'positive-source root guard',
            )
            if dimension == 1:
                need(
                    step['forms'][0]['content'] == 1,
                    'primitive line gives exact restricted minimum',
                )
                if r['source'] == 'half_clock':
                    need(
                        ft.wnorm(ps[0]) > Q(4, 3) ** (m - 1),
                        'entire surviving line above allowance',
                    )
        t = r['first_no_escape_order'] - m0
        if r['terminal'] == 'empty':
            need(
                fmpz_mat([[a[k] for a in residual] for k in range(N0, N0 + t)]).rank()
                == 3,
                'entire original pool exhausted',
            )
        else:
            need(
                C is not None
                and all(int(p['source_value']) == 0 for p in r['steps'][-1]['forms']),
                'entire surviving pool captured',
            )

    # A literal small odd-index control prevents extrapolating the fifteen
    # unit-head observations to a universal head-surjectivity theorem.
    c = [1, 0, 6, 8] + [0] * 8
    P = [[-3, 4, -18], [3, -4, 0], [0, 0, 0]]
    R = [[-2, 4, -18], [1, -4, 0], [1, 0, 0]]
    fs = {1: c, 2: ft.conv(c, c, len(c))}
    need(
        not any(ft.contact_series(P, fs, 4)) and not any(ft.contact_series(R, fs, 4)),
        'explicit index-three head lifts',
    )
    total = 1
    for x in c:
        total += x
        need(total & (total - 1) == 0, 'complete literal staircase')
    need(
        [P[1][0], P[2][0]] == [3, 0] and [R[1][0], R[2][0]] == [1, 1],
        'index-three spanning head values',
    )
    # The only remaining contact row is 8a+16b+6x+12y=0.
    need(
        math.gcd(6, 12) == 6 and 8 % 6 == 2 and 16 % 6 == 4,
        'necessary a+2b=0 modulo three',
    )
    head = json.loads((ASSETS / 'head_control.json').read_text())
    need(
        head['forms'] == [P, R] and head['c'] == c and head['head_index'] == 3,
        'retained literal odd-index witness',
    )
