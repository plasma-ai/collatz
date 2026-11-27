"""Finite coupled-kernel search witnesses; never optimality claims."""

from __future__ import annotations

import math
from fractions import Fraction

from .common import need, weighted_lll
from .return_data import data, int_kernel, integer_row, normalize
from .return_pairs import normalized_pair, pair, report
from .return_shadow import pd_indices


def run(tag, seed, m):
    D = data(tag, seed, 1600)
    L = normalize(D)
    if tag == 'collatz':
        need(D['vals'][-1] in (2, 3), 'global pd tests include the terminal cycle')
    n = 2 * m + 6
    pd = [
        t
        for t in pd_indices(D['vals'])
        if t <= 350 and (D['vals'][t] & -D['vals'][t]).bit_length() - 1 <= 3
    ]
    starts = pd[:n]
    need(len(starts) == n, 'enough original shallow finite-pd cuts')
    p, z0, T = D['p'], D['vals'][0], max(starts)
    rows = [[1] * n, [D['vals'][t] for t in starts]]
    transport = []
    for s in range(m + 2):
        C = [D['O'][t + s] - D['O'][t] for t in starts]
        Cp = [L['O'][t + s] - L['O'][t] for t in starts]
        O, Op = max(C), max(Cp)
        lam = [p ** (O - count) for count in C]
        corr = [
            Fraction(L['r'][t]) - Fraction(p) ** (Op - count) * L['r'][t + s]
            for t, count in zip(starts, C)
        ]
        transport.append((O, Op, lam, corr))
        if 0 < s <= m:
            rows.append([l * D['vals'][t + s] for l, t in zip(lam, starts)])
        if s > 0:
            rows.append(integer_row(corr))
    K = int_kernel(rows, n)
    if not K:
        return dict(map=tag, seed=seed, m=m, starts=starts, kernel_rank=0)
    weights = [p ** L['a'][t] for t in starts]
    B = weighted_lll(K, weights)
    found = []
    s = m + 1
    O, Op, lam, corr = transport[s]
    for c in B:
        F0 = pair(D, starts, c)
        if F0[0] == 0:
            continue
        raw = pair(D, [t + s for t in starts], [ci * l for ci, l in zip(c, lam)])
        if not raw[2]:
            continue
        mu = sum(ci * L['r'][t] for ci, t in zip(c, starts))
        gamma = [ci * p ** L['a'][t] for ci, t in zip(c, starts)]
        lamp = [p ** (Op - (L['O'][t + s] - L['O'][t])) for t in starts]
        norm = normalized_pair(
            D, L, [t + s for t in starts], [gi * l for gi, l in zip(gamma, lamp)], mu
        )
        factor = Fraction(p) ** (Op - O)
        need(
            all(Fraction(a) == factor * b for a, b in zip(norm, raw)),
            'zero residue correction gives exact scalar equality of full forms',
        )
        R = report(*raw, z0, T + s)
        N = report(*norm, z0, T + s)
        need(
            R['primitive'] == N['primitive'],
            'coupled forms have identical primitive images',
        )
        R['coefficients'] = [str(x) for x in c]
        R['normalized_weighted_l1_bits'] = math.log2(
            sum(abs(g) for g in gamma) + abs(mu)
        )
        found.append(R)
    best = max(found, key=lambda r: r['surplus']) if found else None
    return dict(
        map=tag,
        seed=seed,
        m=m,
        starts=starts,
        kernel_rank=len(K),
        nonzero_firings=len(found),
        best=best,
        pd_scope='global through terminal cycle'
        if tag == 'collatz'
        else 'finite horizon only',
    )
