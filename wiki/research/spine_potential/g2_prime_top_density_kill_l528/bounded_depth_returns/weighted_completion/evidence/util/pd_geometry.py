"""Exact tests of pd descents, phase packing, and restricted phase coverage."""

from .common import need
import math
from fractions import Fraction as Q
from flint import fmpz_mat
from .certificate_geometry import completed_orbit, v2
from .dense_banks import global_pd
from .phase_lattice import phase, full_cells


def descents():
    out = []
    for seed in [27, 77671, 837799, 2**181 - 1]:
        xs = completed_orbit(seed)
        pd = global_pd(xs)
        depths = [v2(xs[t] + 1) for t in pd]
        gaps = 0
        for i in range(len(pd) - 1):
            if pd[i + 1] > pd[i] + 1 and depths[i] >= 3:
                need(pd[i + 1] - pd[i] >= depths[i], 'pd[i + 1] - pd[i] >= depths[i]')
                need(
                    3 * depths[i + 1] >= 5 * depths[i] - 4,
                    '3 * depths[i + 1] >= 5 * depths[i] - 4',
                )
                gaps += 1
        ends = [i for i in range(1, len(pd)) if depths[i] <= 3]
        ends = sorted(
            set(
                (
                    ends[k * (len(ends) - 1) // min(12, len(ends) - 1)]
                    for k in range(min(12, len(ends) - 1) + 1)
                )
            )
        )
        checks = 0
        longest = 0
        for end in ends:
            T = pd[end]
            V = depths[end]
            for D in range(max(3, V + 1), max(depths[:end]) + 1):
                j = max((i for i in range(end) if depths[i] >= D))
                t = pd[j]
                need(depths[j] == D, 'depths[j] == D')
                lower = max(V, (3 * D + 1) // 5)
                length = D - lower + 1
                need(
                    pd[j : j + length] == list(range(t, t + length)),
                    'pd[j:j + length] == list(range(t, t + length))',
                )
                need(
                    depths[j : j + length] == list(range(D, lower - 1, -1)),
                    'depths[j:j + length] == list(range(D, lower - 1, -1))',
                )
                need(t + length - 1 <= T, 't + length - 1 <= T')
                checks += 1
                longest = max(longest, length)
        out.append(
            dict(
                seed=str(seed),
                nonadjacent_jumps=gaps,
                descent_checks=checks,
                longest_forced_pd_block=longest,
            )
        )
    return out


def phase_distance_ratio(a, b):
    x = a / b
    while x < 1:
        x *= 3
    while x >= 3:
        x /= 3
    return min(x, 3 / x)


def packing():
    out = []
    for R in map(Q, ['6/5', '3/2', '17/5']):
        boundary = [Q(1)] + [
            Q(k) / R for k in range(math.floor(R) + 1, math.ceil(3 * R))
        ]
        for L in [16, 64, 128]:
            delta = min((phase_distance_ratio(phase(d), Q(1)) for d in range(1, L + 1)))
            radius = 1 + (delta - 1) / 4
            need(radius**2 < delta, 'radius ** 2 < delta')
            indicators = [
                any((phase_distance_ratio(phase(t), b) <= radius for b in boundary))
                for t in range(1000 + L)
            ]
            largest = max((sum(indicators[t : t + L + 1]) for t in range(1000)))
            need(largest <= len(boundary), 'largest <= len(boundary)')
            out.append(
                dict(
                    R=str(R),
                    span=L,
                    boundaries=len(boundary),
                    largest_event_count=largest,
                    event_count=sum(indicators),
                    radius=str(radius),
                    status='shrinking-target geometry, not an orbit',
                )
            )
    return out


def restricted_columns():
    R = Q(6, 5)
    cuts, rows, _ = full_cells(R, 2)
    ids = [k for k in range(len(cuts) - 1) if cuts[k] < Q(8, 5)]
    selected = [[r[k] for k in ids] for r in rows]
    need(Q(8, 5) ** 5 > 9, 'Q(8, 5) ** 5 > 9')
    need(
        all((c == a + b for a, b, c in zip(*selected))),
        'all((c == a + b for a, b, c in zip(*selected)))',
    )
    need(fmpz_mat(selected).rank() == 2, 'fmpz_mat(selected).rank() == 2')
    need(fmpz_mat(rows).rank() == 3, 'fmpz_mat(rows).rank() == 3')
    return dict(
        R=str(R),
        m=2,
        arc=['1', '8/5'],
        columns=list(map(list, zip(*selected))),
        rank=2,
        full_phase_rank=3,
        obstruction='N_2=N_0+N_1 on a phase arc of measure greater than 2/5',
        status='refutes extraction from density alone; no pd realization asserted',
    )


def run():
    out = dict(descents=descents(), packing=packing(), restricted=restricted_columns())
    return out
