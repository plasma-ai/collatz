"""Sparse minor circuits, repeated windows and exact all-shift content.

Finite controls do not certify a divergent H2 orbit or an infinite firing.
"""

from __future__ import annotations

import math
from fractions import Fraction

from flint import fmpz_mat

from .common import need
from .return_data import data, full_digit, normalize, v2
from .return_pairs import normalized_pair, report
from .return_shadow import pd_indices


def clock_rows(L, p, q, starts, limit):
    C = [[L['O'][t + s] - L['O'][t] for s in range(limit + 1)] for t in starts]
    om = [max(c[s] for c in C) for s in range(limit + 1)]
    rows = [
        [p ** (om[s + 1] - C[i][s + 1]) * L['d'][t + s] for i, t in enumerate(starts)]
        for s in range(limit)
    ]
    return C, om, rows


def circuit(rows):
    n = len(rows[0])
    for k in range(1, n + 1):
        M = [r[:k] for r in rows]
        if fmpz_mat(M).rank() < k:
            break
    rank = k - 1
    chosen = []
    for row in M:
        if fmpz_mat(chosen + [row]).rank() > len(chosen):
            chosen.append(row)
        if len(chosen) == rank:
            break
    need(
        rank > 0 and len(chosen) == rank,
        'positive initial row gives a nontrivial circuit',
    )
    c = [
        (-1) ** j * int(fmpz_mat([row[:j] + row[j + 1 :] for row in chosen]).det())
        for j in range(k)
    ]
    g = math.gcd(*c)
    c = [x // g for x in c] + [0] * (n - k)
    need(
        all(sum(x * y for x, y in zip(c, row)) == 0 for row in rows),
        'exact minor circuit',
    )
    return c, rank


def failure(D, L, starts, gamma, limit):
    p, q = D['p'], D.get('q', 2)
    C, om, rows = clock_rows(L, p, q, starts, limit)
    F0 = normalized_pair(D, L, starts, gamma)
    need(F0[2] == 0 and F0[0] != 0, 'seed-zero, source-nonzero')
    T = max(starts)
    S = Fraction(F0[0], q**T)
    first = None
    first_odd = None
    all_nonzero = []
    for s in range(1, limit + 1):
        lam = [p ** (om[s] - c[s]) for c in C]
        N = sum(g * l * L['u'][t + s] for g, l, t in zip(gamma, lam, starts))
        if N:
            current = normalized_pair(
                D, L, [t + s for t in starts], [g * l for g, l in zip(gamma, lam)]
            )
            need(
                current[0] == p ** om[s] * F0[0],
                'source multiplier at every shifted image',
            )
            need(
                current[1] == -D['vals'][0] * current[0] + q ** (T + s) * N,
                'entire shifted pair',
            )
            all_nonzero.append((s, current))
            if first is None:
                first, R = s, current
            if N % 2 and first_odd is None:
                first_odd, oddR = s, current
    out = dict(
        source=str(S),
        source_numerator_bits=abs(S.numerator).bit_length(),
        initial_source_v2=v2(F0[0]),
        first_failure=first,
        first_odd_value=first_odd,
    )
    if first is None:
        return out
    rpt = report(*R, D['vals'][0], T + first, q)
    n = R[2]
    need(
        abs(n) % int(rpt['odd_content']) == 0,
        'odd content divides the full firing value',
    )
    source_at_failure = Fraction(R[0], q ** (T + first))
    need(abs(source_at_failure) < p * abs(S), 'canonical clock source bound')
    margin = p * D['vals'][0] * abs(S)
    if margin < 1:
        bound = -math.log2(1 - float(margin))
        need(
            2 ** rpt['precision'] * (1 - margin) <= int(rpt['height']),
            'exact small-source upper bound on actual primitive surplus',
        )
        rpt['small_source_upper_bound'] = bound
        for s, current in all_nonzero:
            now = report(*current, D['vals'][0], T + s, q)
            need(
                2 ** now['precision'] * (1 - margin) <= int(now['height']),
                'exact small-source bound holds at every nonzero shift',
            )
        out['all_shift_bound_checked'] = len(all_nonzero)
    if first_odd is not None:
        odd = report(*oddR, D['vals'][0], T + first_odd, q)
        need(oddR[2] % 2 == 1, 'selected shifted value is odd')
        need(
            odd['precision']
            == (T + first_odd) * int(math.log2(q)) - v2(int(odd['content'])),
            'same-index exact primitive precision at the odd shifted value',
        )
        aa, bb = map(int, odd['primitive'])
        index = T + first_odd
        vertical = D['P'][index] * bb - aa * D['E'][index]
        need(
            vertical % 2 ** odd['precision'] == 0,
            'odd prefix multiple reconstructs this same primitive congruence',
        )
        odd['ordinary_prefix_comparison'] = dict(
            index=index,
            width=odd['precision'],
            odd_multiplier=str(D['P'][index]),
            vertical_coefficient=str(vertical // 2 ** odd['precision']),
        )
        out['odd_image'] = odd
    out['image'] = rpt
    return out


def sparse(D, m, pd_only):
    L = normalize(D)
    p, q = D['p'], D.get('q', 2)
    H = max(3 * D['vals'][0], 27)
    B = H * 27**m * (m + 1) ** ((m + 2) // 2)
    stride = B.bit_length() + 1
    candidates = pd_indices(D['vals']) if pd_only else range(100, len(D['vals']) - 120)
    starts = []
    for t in candidates:
        if t < 150 or t + 110 >= len(D['vals']):
            continue
        if not starts or t - starts[-1] >= stride:
            starts.append(t)
        if len(starts) == m + 2:
            break
    need(len(starts) == m + 2, 'enough sparse starts')
    C, om, rows = clock_rows(L, p, q, starts, 100)
    need(
        max(abs(x) for row in rows[:m] for x in row) <= 27,
        'tested normalized row bound',
    )
    gamma, rank = circuit([[L['u'][t] for t in starts]] + rows[:m])
    need(max(abs(x) for x in gamma) <= B, 'Hadamard circuit bound')
    support = [(t, g) for t, g in zip(starts, gamma) if g]
    ts, gs = map(list, zip(*support))
    F0 = normalized_pair(D, L, ts, gs)
    need(
        v2(F0[0]) == v2(gs[-1]),
        'latest nonzero coefficient uniquely minimizes source valuation',
    )
    rec = failure(D, L, ts, gs, 100)
    need(
        rec['first_failure'] is None or rec['first_failure'] > m,
        'all prescribed zero shifts',
    )
    return dict(
        map=D['tag'],
        seed=D['seed'],
        m=m,
        starts=ts,
        coefficients=gs,
        rank=rank,
        bound=str(B),
        stride=stride,
        original_pd=pd_only,
        **rec,
    )


def repeated(D, m, pd_only=False):
    L = normalize(D)
    pool = (
        pd_indices(D['vals'])
        if pd_only
        else range(100, min(1000, len(D['vals']) - 200))
    )
    seen = {}
    pair = None
    for t in pool:
        if t < 30 or t + 200 >= len(D['vals']):
            continue
        key = (L['u'][t], tuple(L['e'][t : t + m]), tuple(L['d'][t : t + m]))
        if key in seen:
            pair = (seen[key], t)
            break
        seen[key] = t
    if pair is None:
        return dict(map=D['tag'], seed=D['seed'], m=m, found=False)
    rec = failure(D, L, list(pair), [1, -1], 180)
    need(
        rec['first_failure'] is None or rec['first_failure'] > m,
        'repeated window retains zero relation',
    )
    return dict(map=D['tag'], seed=D['seed'], m=m, starts=pair, found=True, **rec)


def raw_persistence_control():
    D = data('signed', 5, 80)
    starts = [0, 3]
    c = [1, -1]
    S = sum(Fraction(ci * D['P'][t], 2**t) for ci, t in zip(c, starts))
    M = sum(abs(ci) * D['P'][t] for ci, t in zip(c, starts))
    need(S != 0, 'signed cycle retains a nonzero source')
    for s in range(70):
        C = [D['O'][t + s] - D['O'][t] for t in starts]
        O = max(C)
        need(
            sum(
                ci * 3 ** (O - count) * D['vals'][t + s]
                for ci, t, count in zip(c, starts, C)
            )
            == 0,
            'signed periodic zero relation persists',
        )
        need(
            abs(D['vals'][s]) <= M / abs(S), 'persistent raw zero implies bounded value'
        )
    return dict(
        map='signed',
        seed=5,
        starts=starts,
        coefficients=c,
        source=str(S),
        bound=str(M / abs(S)),
        values=D['vals'][:10],
    )


def run():
    out = dict(sparse=[], repeated=[], raw_cycle=raw_persistence_control())
    for tag, seed, pd in [
        ('collatz', 27, True),
        ('V', 1, False),
        ('quinary', 7, False),
    ]:
        D = data(tag, seed, 1600)
        for m in (2, 4, 8):
            out['sparse'].append(sparse(D, m, pd))
    for D, pd in (
        (data('collatz', 27, 1600), True),
        (data('V', 1, 1600), False),
        (data('V', 27, 1600), False),
        (data('quinary', 7, 1600), False),
        (full_digit(1200), False),
    ):
        for m in (4, 16, 40, 80):
            out['repeated'].append(repeated(D, m, pd))
    need(
        [r['first_odd_value'] for r in out['sparse']]
        == [None, None, None, 51, 13, 51, 3, 5, 10],
        'finite odd-selector control indices',
    )
    need(
        out['raw_cycle']['source'] == '-1/8' and out['raw_cycle']['bound'] == '80',
        'signed persistent-zero control',
    )
    return out
