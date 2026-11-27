"""Fixed-seed tests of source amplification and exact fork ratios.

This tests no uniform Collatz height claim. Every complete pair retains the
actual seed and entire content, including the positive full-digit controls.
"""

from __future__ import annotations

import math
from collections import defaultdict
from fractions import Fraction as Q

from .common import need
from .return_data import data, normalize, v2
from .return_pairs import normalized_pair, pair, report
from .source_orbits import orbit, pd_times, prefix


def amplifier(D, L, m, begin, end):
    groups = defaultdict(list)
    p = D['p']
    for t in range(begin, end - m):
        key = (tuple(L['u'][t : t + m + 1]), tuple(L['e'][t : t + m]))
        groups[key].append(t)
    choices = [ts for ts in groups.values() if len(ts) >= 4]
    if not choices:
        return None
    alpha = lambda t: Q(p ** L['O'][t], 2**t)
    ts = max(choices, key=lambda ts: max(map(alpha, ts)) - min(map(alpha, ts)))
    ts = sorted(ts, key=alpha)
    ii = [0, len(ts) // 3, 2 * len(ts) // 3, len(ts) - 1]
    ss = [ts[ii[j]] for j in (1, 0, 3, 2)]
    d1, d2 = (alpha(ss[0]) - alpha(ss[1]), alpha(ss[2]) - alpha(ss[3]))
    mult = max(1, math.ceil((1 - d2) / (d1 + d2)))
    gamma = [mult, -mult, mult + 1, -mult - 1]
    S = sum((g * alpha(t) for g, t in zip(gamma, ss)))
    need(
        S >= 1 and math.gcd(*gamma) == 1,
        'source_controls: S >= 1 and math.gcd(*gamma) == 1',
    )
    F0 = normalized_pair(D, L, ss, gamma)
    need(
        F0[2] == 0 and Q(F0[0], 2 ** max(ss)) == S,
        'source_controls: F0[2] == 0 and Q(F0[0], 2 ** max(ss)) == S',
    )
    first = odd = None
    for s in range(len(D['vals']) - max(ss)):
        cs = [L['O'][t + s] - L['O'][t] for t in ss]
        Om = max(cs)
        lam = [p ** (Om - c) for c in cs]
        F = normalized_pair(
            D, L, [t + s for t in ss], [g * l for g, l in zip(gamma, lam)]
        )
        need(F[0] == p**Om * F0[0], 'source_controls: F[0] == p ** Om * F0[0]')
        if s <= m:
            need(F[2] == 0, 'source_controls: F[2] == 0')
        if F[2] and first is None:
            C1 = normalized_pair(D, L, [ss[0] + s, ss[1] + s], [lam[0], -lam[1]])
            C2 = normalized_pair(D, L, [ss[2] + s, ss[3] + s], [lam[2], -lam[3]])
            det = C1[0] * 2 ** max(ss[2:]) * C2[2] - C2[0] * 2 ** max(ss[:2]) * C1[2]
            first = dict(
                shift=s,
                image=report(*F, D['vals'][0], max(ss) + s),
                constituents_independent=bool(det),
            )
        if F[2] % 2 and odd is None:
            odd = dict(shift=s, image=report(*F, D['vals'][0], max(ss) + s))
        if first and odd:
            break
    return dict(
        map=D['tag'],
        seed=str(D['seed']),
        m=m,
        starts=ss,
        coefficients=list(map(str, gamma)),
        l1=str(sum(map(abs, gamma))),
        source=str(S),
        first=first,
        first_odd=odd,
    )


def ratio_correction():
    D = data('collatz', 27, 6)
    A, B, V = pair(D, [0, 1, 2, 3], [2, 1, 1, -5])
    need((A, B, V) == (1, -20, 1), 'source_controls: (A, B, V) == (1, -20, 1)')
    need(
        Q(abs(V) * 8, abs(A) + abs(B)) == Q(8, 21),
        'source_controls: Q(abs(V) * 8, abs(A) + abs(B)) == Q(8, 21)',
    )
    return dict(
        seed=27,
        starts=[0, 1, 2, 3],
        coefficients=[2, 1, 1, -5],
        pair=[A, B],
        value=V,
        real_ratio='8/21',
    )


def fork_secants():
    rows = []
    for seed in [27, 77671, 837799]:
        xs = orbit(seed)
        P, E = prefix(xs)
        z = [x + 1 for x in xs]
        pd = pd_times(xs)
        for d in range(0, 5):
            starts = [
                t
                for t in sorted(pd)
                if t + 1 in pd
                and v2(z[t]) == d + 1
                and (v2(z[t + 1]) == d)
                and (t + d + 3 < len(z) - 6)
            ]
            count = 0
            for i, a in enumerate(starts):
                if count >= 30:
                    break
                for j, b in enumerate(starts[i + 1 :], i + 1):
                    if count >= 30:
                        break
                    de = z[a + d] - z[b + d]
                    r = v2(de)
                    for c in starts[j + 1 :]:
                        do = 3 * (z[b + d] - z[c + d]) // 2
                        s = v2(z[b + d] - z[c + d])
                        if s < r + 2:
                            continue
                        g = math.gcd(de, do)
                        gamma = [do // g, -do // g, -de // g, de // g]
                        ts = [t + d + 1 for t in [a, b, b + 1, c + 1]]
                        T = max(ts)
                        AA = sum((gi * P[t] * 2 ** (T - t) for gi, t in zip(gamma, ts)))
                        BB = sum((gi * E[t] * 2 ** (T - t) for gi, t in zip(gamma, ts)))
                        VV = sum((gi * z[t] for gi, t in zip(gamma, ts)))
                        al = lambda t: Q(P[t], 2**t)
                        q_ab = (al(a + d) - al(b + d)) / de
                        q_bc = (al(b + d) - al(c + d)) / (z[b + d] - z[c + d])
                        q = (3 * q_ab - q_bc) / 2
                        need(
                            q == Q(AA, 2**T * VV),
                            'source_controls: q == Q(AA, 2 ** T * VV)',
                        )
                        R = Q(abs(VV) * 2**T, abs(AA) + abs(BB))
                        need(
                            1 / (abs(q) + abs(1 - z[0] * q)) == R,
                            'source_controls: R == 1 / (abs(q) + abs(1 - z[0] * q))',
                        )
                        rows.append(
                            dict(
                                seed=seed,
                                d=d,
                                cuts=[a, b, b + 1, c + 1],
                                ratio=str(R),
                                below_one=R < 1,
                            )
                        )
                        count += 1
                        if count >= 30:
                            break
    need(rows, 'source_controls: rows')
    return dict(
        cases=len(rows),
        below_one=sum(r['below_one'] for r in rows),
        witness=next((r for r in rows if r['below_one']), None),
    )


def run():
    out = dict(ratio_correction=ratio_correction(), fork_secants=fork_secants())
    out['amplifiers'] = []
    for tag, seed, steps, begin, end, orders in [
        ('V', 1, 1400, 80, 1000, [4, 8, 16, 32, 64, 128]),
        ('collatz', 27, 300, 0, 100, [2, 4, 8]),
        ('signed', 17, 200, 0, 100, [2, 4, 8]),
        ('quinary', 7, 600, 20, 400, [2, 4, 8, 16]),
    ]:
        D = data(tag, seed, steps)
        L = normalize(D)
        for m in orders:
            rec = amplifier(D, L, m, begin, end)
            out['amplifiers'].append(rec or dict(map=tag, m=m, no_matching_bank=True))
    return out
