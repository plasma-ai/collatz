"""Two independent phase jumps: fixed first value, tunable source, full gcd.

The exact fixed-seed tests use the positive V control.  This is a test of the
proposed repair, not an assertion that V is Collatz or that a finite test
proves any all-H2 supplier.
"""

from __future__ import annotations

import math
from collections import defaultdict
from fractions import Fraction as Q

from .common import need
from .return_data import data, normalize, v2
from .return_pairs import normalized_pair, report
from .source_phase import boundaries, phase, row


def nearest(q):
    return math.floor(q + Q(1, 2))


def ideal_tune(R, z0, m):
    C = Q(z0 - 1) / (R - 1)
    need(C >= 1, 'source_tuning: C >= 1')
    bs = boundaries(R, m)
    choices = []
    for j in range(1, len(bs) - 1):
        a, b, c = bs[j - 1 : j + 2]
        xx, yy = ((a + b) / 2, (b + c) / 2)
        delta = [row(R, yy, s) - row(R, xx, s) for s in range(m + 1)]
        if delta[:-1] == [0] * m and abs(delta[-1]) in (1, 3):
            choices.append((c - a, a, b, c, delta[-1]))
    need(choices, 'source_tuning: choices')
    _, a, b, c, J = max(choices)
    xs = [
        b + Q(3, 4) * (c - b),
        b - Q(3, 4) * (b - a),
        b + Q(1, 4) * (c - b),
        b - Q(1, 4) * (b - a),
    ]
    d1, d2 = ((xs[0] - xs[1]) / C, (xs[2] - xs[3]) / C)
    H, _ = phase(m)
    target = Q(J, z0) / H
    p = nearest((target - d2) / (d1 - d2))
    gs = [p, -p, 1 - p, p - 1]
    S = sum((g * x / C for g, x in zip(gs, xs)))
    vals = [sum((g * row(R, x, s) for g, x in zip(gs, xs))) for s in range(m + 1)]
    need(vals == [0] * m + [J], 'source_tuning: vals == [0] * m + [J]')
    need(math.gcd(*gs) == 1, 'source_tuning: math.gcd(*gs) == 1')
    final_source = H * S
    ratio = abs(J) / (abs(final_source) + abs(J - z0 * final_source))
    need(ratio <= z0, 'source_tuning: ratio <= z0')
    return dict(
        R=str(R),
        z0=z0,
        m=m,
        jump=J,
        phases=list(map(str, xs)),
        coefficients=gs,
        l1=sum(map(abs, gs)),
        source=str(S),
        real_ratio=str(ratio),
        relative_ratio=float(ratio / z0),
        final_source_error=str(final_source - Q(J, z0)),
    )


def actual_tune(D, L, m):
    Ks = [phase(s)[1] for s in range(m + 1)]
    groups = defaultdict(lambda: defaultdict(list))
    alpha = lambda t: Q(3 ** L['O'][t], 2**t)
    for t in range(80, 1000 - m):
        counts = [L['O'][t + s] - L['O'][t] for s in range(m + 1)]
        if any(Ks[s] - counts[s] not in (0, 1) for s in range(m + 1)):
            continue
        col = tuple(3 ** (Ks[s] - counts[s]) * L['u'][t + s] for s in range(m + 1))
        groups[col[:-1]][col[-1]].append(t)
    choices = []
    for byval in groups.values():
        vals = sorted(byval)
        for aa in range(len(vals)):
            for bb in range(aa + 1, len(vals)):
                J = vals[bb] - vals[aa]
                if J not in (1, 3):
                    continue
                left = sorted(byval[vals[aa]], key=alpha)
                right = sorted(byval[vals[bb]], key=alpha)
                if min(len(left), len(right)) < 2:
                    continue
                ss = [right[-1], left[0], right[0], left[-1]]
                d1, d2 = (alpha(ss[0]) - alpha(ss[1]), alpha(ss[2]) - alpha(ss[3]))
                if not d1 > d2:
                    continue
                H = Q(3 ** Ks[-1], 2**m)
                target = Q(J, D['vals'][0]) / H
                k = nearest((target - d2) / (d1 - d2))
                gs = [k, -k, 1 - k, k - 1]
                if k in (0, 1):
                    continue
                S = d2 + k * (d1 - d2)
                fs = H * S
                ratio = Q(J) / (abs(fs) + abs(J - D['vals'][0] * fs))
                choices.append((ratio, ss, gs, J, S))
    if not choices:
        return dict(seed=D['seed'], m=m, no_bank=True)
    ratio, ss, gs, J, S = max(choices, key=lambda c: c[0])
    F0 = normalized_pair(D, L, ss, gs)
    need(
        F0[2] == 0 and F0[0] != 0 and (Q(F0[0], 2 ** max(ss)) == S),
        'source_tuning: F0[2] == 0 and F0[0] != 0 and (Q(F0[0], 2 ** max(ss)) == S)',
    )
    for s in range(m + 1):
        lam = [3 ** (Ks[s] - (L['O'][t + s] - L['O'][t])) for t in ss]
        F = normalized_pair(D, L, [t + s for t in ss], [g * l for g, l in zip(gs, lam)])
        need(
            F[2] == (J if s == m else 0), 'source_tuning: F[2] == (J if s == m else 0)'
        )
        need(F[0] == 3 ** Ks[s] * F0[0], 'source_tuning: F[0] == 3 ** Ks[s] * F0[0]')
    G = math.gcd(F[0], F[1])
    h = G // 2 ** v2(G)
    need(h == J, 'source_tuning: h == J')
    image = report(*F, D['vals'][0], max(ss) + m)
    need(
        Q(2 ** image['precision'], int(image['height'])) == ratio,
        "source_tuning: Q(2 ** image['precision'], int(image['height'])) == ratio",
    )
    return dict(
        seed=D['seed'],
        m=m,
        starts=ss,
        coefficients=gs,
        l1=sum(map(abs, gs)),
        source=str(S),
        target=J,
        odd_content=h,
        kappa=1,
        relative_ratio=float(ratio / D['vals'][0]),
        image=image,
    )


def run():
    ideals = [ideal_tune(Q(6, 5), 28, m) for m in [4, 8, 16, 32, 64, 128, 256]]
    actual = []
    for seed in [1, 2, 27]:
        D = data('V', seed, 1400)
        L = normalize(D)
        actual.extend(actual_tune(D, L, m) for m in [4, 8, 16, 32, 64, 128])
    out = dict(ideal=ideals, actual=actual)
    return out
