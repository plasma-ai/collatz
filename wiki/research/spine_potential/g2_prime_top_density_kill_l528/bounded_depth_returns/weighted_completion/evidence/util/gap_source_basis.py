"""Saturated bounded-gap source bases through the bounded defect row.

Each adjacent two-column vector annihilates the homogeneous source.
Its coefficient sum is p^a-2^g.  Integer elimination on this bounded
row, rather than primitive adjacent triples, preserves saturation.
"""

from __future__ import annotations

import random
from fractions import Fraction as F
from itertools import product
from math import gcd

from flint import fmpz_mat
from util.finite_shadows import complete, need, v2
from util.literal_banks import int_kernel
from util.source_circuits import circuit_data


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)))


def xgcd(a, b):
    aa, bb = (abs(a), abs(b))
    x0, x1, y0, y1 = (1, 0, 0, 1)
    while bb:
        q, rr = divmod(aa, bb)
        aa, bb = (bb, rr)
        x0, x1 = (x1, x0 - q * x1)
        y0, y1 = (y1, y0 - q * y1)
    return (aa, x0 * (1 if a >= 0 else -1), y0 * (1 if b >= 0 else -1))


def row_kernel(d):
    n = len(d)
    need(n >= 1 and all(d), 'nonzero bounded defect row')
    order = sorted(range(n), key=lambda j: abs(d[j]))
    v = [0] * n
    v[order[0]] = 1 if d[order[0]] > 0 else -1
    g = abs(d[order[0]])
    B = []
    drops = 0
    for i in order[1:]:
        if d[i] % g == 0:
            q = [-(d[i] // g) * a for a in v]
            q[i] += 1
            B.append(q)
        else:
            gg, x, y = xgcd(g, d[i])
            need(gg < g and x * g + y * d[i] == gg, 'strict gcd reduction')
            q = [-(d[i] // gg) * a for a in v]
            q[i] += g // gg
            B.append(q)
            v = [x * a for a in v]
            v[i] += y
            g = gg
            drops += 1
        need(dot(v, d) == g, 'bounded-row Bezout representative')
    need(all(dot(r, d) == 0 for r in B), 'bounded-row kernel')
    need(abs(int(fmpz_mat([v] + B).det())) == 1, 'complete unimodular defect reduction')
    D = max(map(abs, d))
    bound = (2 * D) ** D.bit_length()
    need(
        drops <= D.bit_length() - 1, 'strict gcd drops bounded independently of length'
    )
    need(all(sum(map(abs, r)) <= bound for r in B), 'uniform bounded-row basis cost')
    return (
        B,
        dict(
            defect_gcd=g,
            gcd_drops=drops,
            alpha_l1_bound=str(bound),
            alpha_max_l1=max([sum(map(abs, r)) for r in B], default=0),
        ),
    )


def make_basis(gaps, increments, p=3):
    n = len(gaps) + 1
    need(n >= 3 and len(increments) == n - 1, 'at least three columns')
    need(
        all((g >= 1 and 0 <= a <= g for g, a in zip(gaps, increments))),
        'legal clock gaps',
    )
    t, k = ([0], [0])
    for g, a in zip(gaps, increments):
        t.append(t[-1] + g)
        k.append(k[-1] + a)
    A = [p**ki * 2 ** (t[-1] - ti) for ti, ki in zip(t, k)]
    C = []
    for i, (g, a) in enumerate(zip(gaps, increments)):
        r = [0] * n
        r[i], r[i + 1] = (p**a, -(2**g))
        C.append(r)
    need(all(dot(c, A) == 0 for c in C), 'adjacent source kernel')
    H = fmpz_mat(C).hnf()
    K = fmpz_mat(int_kernel([A], n)).hnf()
    need(H == K, 'adjacent source kernel is saturated')
    d = [sum(c) for c in C]
    L, meta = row_kernel(d)
    B = [[sum((l * c[j] for l, c in zip(row, C))) for j in range(n)] for row in L]
    need(
        all(sum(b) == 0 and dot(b, A) == 0 for b in B),
        'complete sum and source equations',
    )
    need(
        fmpz_mat(B).hnf() == fmpz_mat(int_kernel([[1] * n, A], n)).hnf(),
        'bounded-gap sum-source basis is saturated',
    )
    bound = (p ** max(gaps) + 2 ** max(gaps)) * int(meta['alpha_l1_bound'])
    norms = [sum(map(abs, b)) for b in B]
    need(max(norms) <= bound, 'uniform full coefficient bound')
    meta.update(
        p=p,
        gap_bound=max(gaps),
        n=n,
        defects=d,
        maximum_l1=max(norms),
        coefficient_bound=str(bound),
        covering_bound=str(F(sum(norms), 2)),
    )
    return (B, C, L, A, meta)


def finite_tests():
    tested = 0
    types = [(g, a) for g in (1, 2) for a in range(g + 1)]
    maxima = {}
    for length in (2, 3, 4):
        for word in product(types, repeat=length):
            B, C, L, A, meta = make_basis([w[0] for w in word], [w[1] for w in word])
            maxima[length] = max(maxima.get(length, 0), meta['maximum_l1'])
            tested += 1
    rng = random.Random(77213)
    random_count = 0
    for G in (3, 4, 6):
        for length in (8, 16, 32):
            for _ in range(8):
                gaps = [rng.randrange(1, G + 1) for _ in range(length)]
                aa = [rng.randrange(g + 1) for g in gaps]
                make_basis(gaps, aa)
                random_count += 1
    B, C, L, A, quinary = make_basis([1, 1, 1], [0, 1, 0], 5)
    old = circuit_data(A, exact_index=True)
    need(old['index'] == 3, 'quinary primitive adjacent triples still have index three')
    quinary.update(old_adjacent_index=old['index'], new_basis=B)
    return dict(
        exhaustive_gap_two_words=tested,
        maxima=maxima,
        wider_random_banks=random_count,
        quinary=quinary,
    )


def original_pd_test(seed, lo, hi, h):
    ob = complete(seed)
    times = sorted(t for t in ob['pd'] if lo <= t <= hi)
    k = [o - a for o, a in zip(ob['O'], ob['ell'])]
    gaps = [b - a for a, b in zip(times, times[1:])]
    aa = [k[b] - k[a] for a, b in zip(times, times[1:])]
    B, C, L, A, meta = make_basis(gaps, aa)
    old = circuit_data(A, exact_index=True)
    if seed == 8**150 - 5:
        need(old['index'] == 5**8, 'retained original-pd triple index defect')
    m = 8
    interior = list(range(times[0], times[-1] + 1))
    need(
        all(
            0 <= ob['ell'][t + s] - h <= ob['O'][t + s]
            for t in interior
            for s in range(m + 2)
        ),
        'all interior residue levels available',
    )
    omega = [max(k[t + s] - k[t] for t in interior) for s in range(m + 2)]
    rows = []
    projections = []
    for s in range(m + 2):
        spread = omega[s] - min(k[t + s] - k[t] for t in interior)
        row = [
            3 ** (omega[s] - k[t + s] + k[t])
            * (ob['z'][t + s] // 3 ** (ob['ell'][t + s] - h))
            for t in times
        ]
        rows.append(row)
        local = [dot(c, row) for c in C]
        for value, g in zip(local, gaps):
            need(
                abs(value) <= 3 ** (spread + 1) * (3**g - 2**g),
                'exact bounded-gap carry cost',
            )
        lifted = [dot(b, row) for b in B]
        need(
            lifted == [dot(l, local) for l in L],
            'period row factors through bounded carries',
        )
        bound = (
            meta['alpha_max_l1'] * 3 ** (spread + 1) * (3 ** max(gaps) - 2 ** max(gaps))
        )
        need(max(map(abs, lifted)) <= bound, 'saturated basis retains carry bound')
        projections.append(
            dict(
                s=s,
                spread=spread,
                local_max=max(map(abs, local)),
                basis_max=max(map(abs, lifted)),
                bound=bound,
            )
        )
    T = times[-1]
    nonzero = 0
    for b in B:
        N = dot(b, rows[0])
        AA = BB = 0
        for gamma, t in zip(b, times):
            J = ob['ell'][t] - h
            residue = ob['z'][t] % 3**J
            AA += gamma * 3 ** (ob['O'][t] - J) * 2 ** (T - t)
            need(
                (ob['E'][t] - 2**t * residue) % 3**J == 0,
                'original full constant integer',
            )
            BB += gamma * ((ob['E'][t] - 2**t * residue) // 3**J) * 2 ** (T - t)
        need(AA == 0 and BB == 2**T * N, 'whole original pair on saturated pd basis')
        nonzero += int(N != 0)
    if seed == 1980976057694848447:
        need(
            nonzero > 0, 'nonvacuous complete constant image on the general pd fixture'
        )
    if seed == 8**150 - 5:
        for t in times:
            J = ob['ell'][t] - h
            residue = ob['z'][t] % 3**J
            source = 3 ** (ob['O'][t] - J)
            constant = (ob['E'][t] - 2**t * residue) // 3**J
            need(
                constant == 4 * source - 2**t,
                'one full primitive direction on this original bank',
            )
        period_divisor = gcd(*(u - rows[0][0] for u in rows[0][1:]))
        need(
            v2(period_divisor) == 450 - T == 201,
            'exact forced initial period valuation',
        )
        need(
            nonzero == 0,
            'the source-null basis kills the complete pair on this center bank',
        )
        meta['center_control'] = dict(
            primitive=[1, 4],
            primitive_precision=450,
            sum_zero_period_gcd=str(period_divisor),
            least_possible_period_v2=201,
            excluded_odd_next_orders=list(range(201)),
        )
    meta.update(
        seed=str(ob['z'][0] - 1),
        starts=times,
        old_adjacent_index=str(old['index']),
        new_index=1,
        basis=B,
        projections=projections,
        nonzero_constants=nonzero,
    )
    return meta


def run():
    out = dict(
        finite=finite_tests(),
        pd=original_pd_test(8**150 - 5, 150, 249, 0),
        pd_general=original_pd_test(1980976057694848447, 374, 383, 6),
    )
    return out
