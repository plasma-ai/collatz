"""Complete capped-moment transport and residue-cell first tests.

Computes exact source masses and rational enclosures for powers 1/2 and 1/4.
No cutoff on path duration; each path stops at an upper exit or cycle minimum.
"""

import math
from collections import Counter, defaultdict

from .climbers import Reach, require, step

PRECISION = 40
SCALE = 1 << PRECISION


def root_floor(n, d):
    value = n << (d * PRECISION)
    if d == 2:
        return math.isqrt(value)
    if d == 4:
        return math.isqrt(math.isqrt(value))
    raise ValueError(d)


def potential(mass, escaped, H, d):
    lo = sum(m * root_floor(v, d) for v, m in mass.items())
    lo += escaped * root_floor(H, d)
    return lo, lo + sum(mass.values()) + escaped


def cell_profile(mass, B):
    high = {v: m for v, m in mass.items() if v > B}
    totals = {d: sum(m * root_floor(v, d) for v, m in high.items()) for d in (2, 4)}
    singles = {
        d: sum(root_floor(v, d) for v, m in high.items() if m == 1) for d in (2, 4)
    }
    rows = []
    for M in (1, 3, 9, 27, 81, 243):
        for L in (2, 4, 8, 16):
            groups = defaultdict(list)
            for v, m in high.items():
                residue = v % M
                a = residue + ((v - residue) // (M * L)) * M * L
                groups[a].append((v, m))
            covered = {2: 0, 4: 0}
            uniform_sources = 0
            for a, group in groups.items():
                if len(group) != L or a <= B:
                    continue
                base = min(m for _, m in group)
                uniform_sources += base * L
                for d in (2, 4):
                    covered[d] += base * sum(root_floor(v, d) for v, _ in group)
            rows.append(
                dict(
                    M=M,
                    L=L,
                    uniform_sources=uniform_sources,
                    sqrt_units=covered[2],
                    quarter_units=covered[4],
                    sqrt_fraction=covered[2] / totals[2] if totals[2] else 0,
                    quarter_fraction=covered[4] / totals[4] if totals[4] else 0,
                )
            )
    return dict(
        high_mass=sum(high.values()),
        high_states=len(high),
        high_sqrt_units=totals[2],
        high_quarter_units=totals[4],
        singleton_sqrt_fraction=singles[2] / totals[2] if totals[2] else 0,
        singleton_quarter_fraction=singles[4] / totals[4] if totals[4] else 0,
        cells=rows,
    )


def run(k, q, c, height_power, profile=False):
    R, H = 1 << k, 1 << (height_power * k)
    B = 1 << (k // 4)
    graph = Reach(H, q, c)
    for n in range(1, R):
        graph.label(n)
    mass = Counter({n: 1 for n in range(1, R)})
    escaped, killed, j = 0, 0, 0
    initial = {d: potential(mass, 0, H, d) for d in (2, 4)}
    previous = initial.copy()
    budgets = {d: [0, 0] for d in (2, 4)}
    low_positive = {d: [0, 0] for d in (2, 4)}
    low_absolute = {d: [0, 0] for d in (2, 4)}
    high_budgets = {d: [0, 0] for d in (2, 4)}
    visits = Counter()
    rows = []
    while mass:
        new = Counter()
        high_delta = {d: [0, 0] for d in (2, 4)}
        for v, m in mass.items():
            length = k if j == 0 else max(1, v.bit_length() - 1)
            x, _, peak, _, kind = graph.block(v, length)
            terminal = x
            if kind == 'exit':
                escaped += m
                terminal = H
            elif kind == 'cycle':
                killed += m
                terminal = 0
            else:
                new[x] += m
            if j:
                visits[v] += m
                require(
                    visits[v] <= R - 1, 'each original source visits a block state once'
                )
                for d in (2, 4):
                    delta = m * (root_floor(terminal, d) - root_floor(v, d))
                    lower, upper = delta - m, delta + m
                    if v <= B:
                        low_positive[d][0] += max(0, lower)
                        low_positive[d][1] += max(0, upper)
                        low_absolute[d][0] += max(0, lower, -upper)
                        low_absolute[d][1] += max(abs(lower), abs(upper))
                        require(
                            peak
                            <= (q**length * (v + 1) + (1 << length) - 1)
                            // (1 << length),
                            'low block maximum envelope',
                        )
                    else:
                        high_delta[d][0] += lower
                        high_delta[d][1] += upper
        mass = new
        require(
            sum(mass.values()) + escaped + killed == R - 1,
            'original source conservation',
        )
        current = {d: potential(mass, escaped, H, d) for d in (2, 4)}
        for d in (2, 4):
            budgets[d][0] += max(0, current[d][0] - previous[d][1])
            budgets[d][1] += max(0, current[d][1] - previous[d][0])
            high_budgets[d][0] += max(0, high_delta[d][0])
            high_budgets[d][1] += max(0, high_delta[d][1])
        row = dict(
            block=j + 1,
            live_sources=sum(mass.values()),
            live_states=len(mass),
            escaped=escaped,
            killed=killed,
            capped_sqrt_ratio=current[2][1] / initial[2][0],
            capped_quarter_ratio=current[4][1] / initial[4][0],
        )
        if profile and j < 6:
            row['profile'] = cell_profile(mass, B)
        rows.append(row)
        previous = current
        j += 1
        require(j <= H, 'finite complete absorption')
    low_bound = {}
    for d in (2, 4):
        exact_maxima = [
            (
                q ** max(1, v.bit_length() - 1) * (v + 1)
                + (1 << max(1, v.bit_length() - 1))
                - 1
            )
            // (1 << max(1, v.bit_length() - 1))
            for v in range(1, B + 1)
        ]
        upper = (R - 1) * sum(root_floor(n, d) + 1 for n in exact_maxima)
        require(low_positive[d][1] <= upper, 'complete-time low-endpoint payment')
        low_bound[d] = upper
    return dict(
        map=[q, c],
        k=k,
        R=R,
        H=H,
        B=B,
        height_power=height_power,
        all_labels_resolved=len(graph.memo),
        initial=initial,
        blocks=rows,
        total_exit=escaped,
        total_cycle=killed,
        budget_over_initial={
            d: [x / initial[d][0] for x in budgets[d]] for d in (2, 4)
        },
        low_positive_over_initial={
            d: [x / initial[d][0] for x in low_positive[d]] for d in (2, 4)
        },
        high_budget_over_initial={
            d: [x / initial[d][0] for x in high_budgets[d]] for d in (2, 4)
        },
        low_absolute=low_absolute,
        low_upper_bound=low_bound,
        exact_budget=budgets,
        exact_high_budget=high_budgets,
        scale=SCALE,
    )
