"""Finite original-pd value fibers with matched modified clocks.

Finite checks do not assert an infinite integer realization or an H2 supplier.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q
from math import ceil, log2

from flint import fmpz_mat
from util.dyadic_filtration import need, run_bank
from util.literal_banks import bank, int_kernel, v2


def profile(ob, t, m):
    return tuple(
        ob.O[t + s] - ob.ell[t + s] - ob.O[t] + ob.ell[t] for s in range(m + 1)
    )


def matched_bank(ob, m, kappa, idx):
    old = bank(ob, m, kappa, idx)
    need(old is not None and 'failure' not in old, 'raw bank exists')
    raw_profiles = Counter(profile(ob, t, m) for t in old['starts'])
    pd = [t for t in ob.pd if v2(ob.z[t]) <= 2]
    b = pd[idx]
    a0 = ob.clean_residual(b, b + m + 1)
    span = max(1, ceil(kappa * log2(ob.z[b] // 3**a0)))
    classes = {}
    for t in pd:
        if not b <= t <= b + span:
            continue
        a = ob.clean_residual(t, t + m)
        if a is None:
            continue
        h = ob.ell[t] - a
        if h < 0 or any(
            not 0 <= ob.ell[t + s] - h <= ob.O[t + s] for s in range(m + 1)
        ):
            continue
        classes.setdefault(profile(ob, t, m), []).append((t, h))
    prof, cols = max(classes.items(), key=lambda kv: len(kv[1]))
    if len(cols) > 24:
        step = len(cols) / 24
        cols = [cols[int(i * step)] for i in range(24)]
    need(len(cols) >= m + 3, 'enough matched-clock columns')
    meta = dict(
        m=m,
        starts=[c[0] for c in cols],
        refinements=[c[1] for c in cols],
        modified_profile=list(prof),
        span=span,
        raw_bank_clock_classes=[
            dict(profile=list(p), count=k) for p, k in sorted(raw_profiles.items())
        ],
    )
    return meta


def check_bank(ob, meta):
    starts, hh, m = meta['starts'], meta['refinements'], meta['m']
    n = len(starts)
    rows = [[ob.column(t, h, s)[2] for t, h in zip(starts, hh)] for s in range(m + 1)]
    prof = meta['modified_profile']
    innovations = [
        [
            2 * rows[s + 1][i] - 3 ** (prof[s + 1] - prof[s]) * rows[s][i]
            for i in range(n)
        ]
        for s in range(m)
    ]
    need(all(-1 <= v <= 3 for r in innovations for v in r), 'exact carry bounds')
    R = [[1] * n] + rows[:-1]
    K = int_kernel(R, n)
    Rsmall = [[1] * n, rows[0]] + innovations[:-1]
    need(fmpz_mat(R).rank() == fmpz_mat(Rsmall).rank(), 'equivalent constraint rank')
    for g in K:
        need(
            all(sum(a * b for a, b in zip(g, r)) == 0 for r in Rsmall),
            'whole period and all earlier innovation rows',
        )
        N = sum(a * b for a, b in zip(g, rows[-1]))
        need(sum(a * b for a, b in zip(g, innovations[-1])) == 2 * N, 'terminal defect')
    width = max(innovations[-1]) - min(innovations[-1])
    need(width > 0, 'nonconstant last innovation')
    M = Q(width, 4)
    ans = run_bank(ob, meta)
    ans.update(meta)
    ans.update(
        innovation_rows=innovations,
        terminal_width=width,
        terminal_norm_bound=str(M),
        minimum_terminal_quotient=str(min(rows[-1])),
    )
    for rec in ans['cases']:
        for key in ('best_attained', 'least_coefficient_attained'):
            rep = rec[key]
            if rep is None:
                continue
            gamma = list(map(int, rep['gamma']))
            G = sum(map(abs, gamma))
            N = int(rep['value'])
            need(abs(N) <= M * G, 'nonzero value coset coefficient cost')
            need(
                2 ** rec['L'] <= M * G, 'precision forces exponential coefficient norm'
            )
            odd_h = int(rep['pair_odd_content'])
            need(odd_h * 2 ** v2(N) <= abs(N), 'all odd content charged')
            T = ans['T']
            triangle = 0
            for i, g in enumerate(gamma):
                unit = [int(j == i) for j in range(n)]
                A, B, u = ob.pair(starts, hh, unit, m, T)
                triangle += abs(g) * (abs(A) + abs(B))
            # 2^(T+v2(N))*h / triangle <= M*z0/min u.
            need(
                2 ** (T + v2(N)) * odd_h * min(rows[-1]) <= M * ob.z0 * triangle,
                'weighted triangle bound with complete odd content',
            )
    return ans
