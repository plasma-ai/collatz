"""Actual aligned annihilators, including unclean columns, with full images."""

from __future__ import annotations

import math
from fractions import Fraction as Q

from .common import need
from .return_data import data, int_kernel, normalize
from .return_pairs import normalized_pair, report
from .source_events import row_test
from .source_orbits import orbit, pd_times


def run(tag, seed, length, begin, q):
    D = data(tag, seed, length)
    L = normalize(D)
    cstar = Q(D['E'][-1], D['P'][-1])
    C = 1 + cstar
    R = (D['vals'][0] + cstar) / C
    eta = cstar - Q(D['E'][begin], D['P'][begin])
    eps = eta / C
    need(eps <= Q(1, 4), 'source_kernels: eps <= Q(1, 4)')
    starts = list(range(begin, min(begin + 2 * q + 2, length - q)))
    if tag == 'collatz':
        pd = pd_times(orbit(seed))
        starts = [t for t in range(begin, length - q) if t in pd][: 2 * q + 2]
    rows = []
    for s in range(q):
        dd = [L['O'][t + s] - L['O'][t] for t in starts]
        MM = max(dd)
        rows.append([3 ** (MM - d) * L['u'][t + s] for t, d in zip(starts, dd)])
    kernel = int_kernel(rows, len(starts))
    aa = [Q(3) ** L['O'][t] / 2**t for t in starts]
    phi = {t: Q(L['u'][t]) * 2**t / 3 ** L['O'][t] / C for t in range(begin, length)}
    means = [sum(phi[t + s] for s in range(q)) / q for t in starts]
    boundary_count = sum(
        row_test(D, L, t, cstar, eta)['value_event']
        for t in sorted({t + s for t in starts for s in range(q)})
    )
    J = 1 + math.floor(3 * R)
    err = 3 * J * eps + (8 * J + 36 * R + 6) / q
    images = []
    for gamma in kernel:
        S = sum((g * a for g, a in zip(gamma, aa)))
        W = sum((abs(g) * a for g, a in zip(gamma, aa)))
        need(abs(S) <= 2 * err / R * W, 'source_kernels: abs(S) <= 2 * err / R * W')
        need(
            abs(S) <= W * (max(means) - min(means)) / min(means),
            'source_kernels: abs(S) <= W * (max(means) - min(means)) / min(means)',
        )
        if not S:
            continue
        first = None
        for s in range(q, length - max(starts) + 1):
            dd = [L['O'][t + s] - L['O'][t] for t in starts]
            MM = max(dd)
            gg = [g * 3 ** (MM - d) for g, d in zip(gamma, dd)]
            F = normalized_pair(D, L, [t + s for t in starts], gg)
            if F[2]:
                first = dict(shift=s, image=report(*F, D['vals'][0], max(starts) + s))
                break
        images.append(
            dict(
                coefficients=list(map(str, gamma)),
                l1=str(sum(map(abs, gamma))),
                source=str(S),
                weighted_l1=str(W),
                first=first,
            )
        )
        if len(images) == 2:
            break
    return dict(
        map=tag,
        seed=seed,
        q=q,
        starts=starts,
        kernel_rank=len(kernel),
        actual_boundary_errors=boundary_count,
        eps=str(eps),
        actual_mean_oscillation=str(max(means) - min(means)),
        images=images,
    )
