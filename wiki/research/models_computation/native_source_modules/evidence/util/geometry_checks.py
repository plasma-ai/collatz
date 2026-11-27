"""Separate arithmetic checks of retained envelopes and content-priced selection."""

import math
from fractions import Fraction as F
from util.projective_envelope import ck, basis, ev
from util.anchor_selection import rows, egcd, projected_minimum
from util.wide_contact import integer_bill
from util.exact_offset import native_data


def run(r, w, b, f):
    ck(
        len(r) == 72
        and len(w) == 70
        and (len(b['fixed']) == 366)
        and (sum((x['pairs_tested'] for x in b['adaptive'])) == 1196),
        'exact retained scopes',
    )
    ck(len(b['adaptive']) == 8, 'all eight eligible adaptive horizons')
    expected = {
        3: (F(553, 184), F(1849, 616)),
        5: (F(16937, 7424), F(644201, 275264)),
        6: (F(361, 136), None),
    }
    for order, (original, lifted) in expected.items():
        record = next(
            x
            for x in r
            if x['source'] == 27 and x['d'] == order and x.get('map') == [3, 1]
        )
        ck(F(record['rho']) == original, 'quoted literal source envelope')
        if lifted is not None:
            ck(
                F(record['moving_lifts'][1]['ratio']) == lifted,
                'quoted same-word ordinary lift has its own exact price',
            )
    q = next((x for x in w if x['source'] == 63728127 and x['d'] == 40))
    data = native_data(63728127, 3, 1, 80)
    ck(len(set(data['x'])) == len(data['x']), 'chosen native prefix is distinct')
    ck(
        data['x'][80] == 82764296434 and q['primitive']['value_odd'] == '41382148217',
        'unchanged full endpoint and primitive odd factor',
    )
    ck(
        F(q['near_floor']) == 1
        and 286 < F(q['projected_ratio']) < 287
        and (15 < F(q['balanced_min']) < 16),
        'exact full-value and projected comparisons',
    )
    ck(sum((x['sum_coeff'] == 0 for x in b['fixed'])) == 119, 'complete shifted cases')
    short = next(x for x in b['fixed'] if x['source'] == 27 and x['m'] == 6)
    ck(
        short['anchors'] == [1, 3]
        and short['g'] == 15
        and short['primitive']['K'] == 4,
        'explicit complete conductor refund fixture',
    )
    ck(
        len(f) == 111 and sum(('control' in x for x in f)) == 6,
        'terminal-width and control scope',
    )
    for width, lo, hi, plo, phi in [
        (4, F(103, 100), F(104, 100), 154, 155),
        (16, F(127, 100), F(128, 100), 81, 82),
    ]:
        row = next(
            (
                x
                for x in f
                if x['source'] == 63728127 and x['m'] == 96 and (x['b'] == width)
            )
        )
        ck(
            lo < F(row['ratio']) < hi and plo < F(row['projected_ratio']) < phi,
            'exact wide and projected price intervals',
        )
    trials = 0
    for n, d in [(27, 3), (27, 5), (27, 6), (871, 4), (5, 2), (17, 3)]:
        a, bb = (3, -1) if n in (5, 17) else (3, 1)
        data = native_data(n, a, bb, 2 * d)
        if not data['e'][-1]:
            continue
        Q = basis(data, d)
        m = 2 * d
        inds = [i for i in range(1, m - 1) if data['e'][i]]
        for i, j in zip(inds, inds[1:]):
            if data['x'][i + 1] == data['x'][j + 1]:
                continue
            R, S = (rows(data, m, i), rows(data, m, j))
            z1, z2 = (data['x'][m] - data['x'][i + 1], data['x'][m] - data['x'][j + 1])
            g, c1, c2 = egcd(z1, z2)
            alpha0 = int(c1 * ev(R[: m - 1]) + c2 * ev(S[: m - 1]))
            step = int(z2 // g * ev(R[: m - 1]) - z1 // g * ev(S[: m - 1]))
            exact, k, _ = projected_minimum(Q, alpha0, step, g, n, m)
            lo, hi = (min(-25, k - 25), max(25, k + 25))
            vals = []
            for t in range(lo, hi + 1):
                row = [(alpha0 + t * step) * x + g * y for x, y in zip(*Q)]
                full = integer_bill(n, row[: d + 1], row[d + 1 :])
                vals.append(F(full['paid_to_divisor']))
            ck(
                min(vals) == F(exact['paid_to_divisor']),
                'independent explicit-content interval minimum',
            )
            trials += 1
    ck(trials == 19, 'complete separate explicit-content comparison domain')
