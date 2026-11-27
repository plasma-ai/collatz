"""Complete tails for the SAME sources n<4096; no larger initial census.

Ternary paths stop at actual repetition. Quinary paths may stop at a declared
height; their entire remaining pair potential is bounded, never discarded.
"""

from __future__ import annotations

from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F

from .exit_partitions import require
from .exit_returns import lift
from .pair_resolvent import MU, SCALES, T, energy, exits, test

CEILING = 2**22


def trajectories(q, c):
    records = {}
    complete = {}
    repeated = Counter()
    largest = 0
    for n in range(1, 4096):
        x, path, seen, highs = (n, [], {}, [])
        for _ in range(100000):
            if x in seen:
                complete[n] = True
                repeated[min(path[seen[x] :])] += 1
                break
            if not highs or x > highs[-1]:
                highs.append(x)
            largest = max(largest, x)
            if q == 5 and x >= CEILING:
                complete[n] = False
                break
            seen[x] = len(path)
            path.append(x)
            x = x // 2 if x % 2 == 0 else (q * x + c) // 2
        else:
            raise AssertionError(('unresolved time limit', q, c, n))
        records[n] = highs
    return (records, complete, repeated, largest)


def at_height(records, complete, B, start, end):
    ctr = Counter()
    for n in range(start, end):
        path = records[n]
        p = bisect_left(path, B)
        if p == len(path):
            require(complete[n], ('unresolved first exit', n, B))
        else:
            ctr[path[p]] += 1
    return ctr


def solve(q, c):
    records, done, cycles, peak = trajectories(q, c)
    for A in SCALES:
        labels, _, _ = exits(q, c, A)
        for n in range(1, A):
            p = bisect_left(records[n], A)
            value = records[n][p] if p < len(records[n]) else 0
            require(value == labels[n], ('independent partition', q, c, A, n))
    top = CEILING if q == 5 else 1 << peak.bit_length()
    info = {
        'q': q,
        'c': c,
        'source_cutoff': 4096,
        'largest_seen': peak,
        'complete': sum(done.values()),
        'unresolved': sum(not x for x in done.values()),
        'cycles': dict(cycles),
        'highest_evaluated_boundary': top,
        'rows': [],
    }
    prior = test(q, c)
    potentials = {}
    all_counts = {}
    for A in SCALES:
        B, j, value = (A, 0, F(0))
        counts = []
        while top >= B:
            ctr = at_height(records, done, B, 1, A)
            counts.append(ctr)
            value += T**j * energy(ctr)
            B *= 2
            j += 1
        tail = T**j / (1 - T) * sum(counts[-1].values()) ** 2
        potentials[A] = (value, tail)
        all_counts[A] = counts
    for A in SCALES:
        value, tail = potentials[A]
        E = energy(all_counts[A][0])
        row = {
            'A': A,
            'E': E,
            'Q_lo': value,
            'Q_hi': value + tail,
            'Q_ratio_lo': value / E,
            'Q_ratio_hi': (value + tail) / E,
        }
        if 2 * A <= 4096:
            B, j, births = (2 * A, 0, F(0))
            direct_future = []
            direct_sources = set()
            for n in range(A, 2 * A):
                z = n
                while A <= z < 2 * A:
                    z = z // 2 if z % 2 == 0 else (q * z + c) // 2
                if z >= 2 * A:
                    direct_sources.add(n)
            while top >= B:
                old = at_height(records, done, B, 1, A)
                new = at_height(records, done, B, A, 2 * A)
                births += T**j * (
                    2 * sum((v * new[e] for e, v in old.items())) + energy(new)
                )
                direct, rest = (Counter(), Counter())
                for n in range(1, 2 * A):
                    p = bisect_left(records[n], B)
                    if p < len(records[n]):
                        (direct if n in direct_sources else rest)[records[n][p]] += 1
                direct_cost = 2 * sum(
                    (v * rest[e] for e, v in direct.items())
                ) + energy(direct)
                direct_future.append({'B': B, 'direct_pair_cost': direct_cost})
                B *= 2
                j += 1
            btail = (
                T**j
                / (1 - T)
                * (2 * sum(old.values()) * sum(new.values()) + sum(new.values()) ** 2)
            )
            require(
                potentials[2 * A][0] == MU * (value - E) + births,
                'exact pair potential check',
            )
            row.update(
                {
                    'B_lo': births,
                    'B_hi': births + btail,
                    'drift_lo': (births - MU * E) / A,
                    'drift_hi': (births + btail - MU * E) / A,
                    'direct_future': direct_future,
                    'direct_resolvent_lo': sum(
                        (
                            T**k * r['direct_pair_cost']
                            for k, r in enumerate(direct_future)
                        )
                    ),
                }
            )
            scale = lift(q, c, A)
            hnext_lo = potentials[2 * A][0] / energy(all_counts[2 * A][0])
            hnext_hi = sum(potentials[2 * A]) / energy(all_counts[2 * A][0])
            row['return_drift_lo'] = (
                hnext_lo * scale['heavy_energy'] - MU * (value + tail)
            ) / A
            row['return_drift_hi'] = (hnext_hi * scale['heavy_energy'] - MU * value) / A
            row['heavy_energy'] = scale['heavy_energy']
            panel = next(p for p in prior['rows'] if p['A'] == A)
            require(
                panel['Q_lo'] <= value <= value + tail <= panel['Q_hi'],
                'exact pair potential check',
            )
            require(
                panel['B_lo'] <= births <= births + btail <= panel['B_hi'],
                'exact pair potential check',
            )
            if q == 3:
                require(tail == 0 and btail == 0, 'exact pair potential check')
                require(
                    value / E <= panel['Q_ratio_hi_absorption'],
                    'exact pair potential check',
                )
                require(
                    (births - MU * E) / A <= panel['drift_hi_absorption'],
                    'exact pair potential check',
                )
        info['rows'].append(row)
    finite_K = {(3, 1): 150, (3, -1): 9, (5, 1): 22}[q, c]
    for row in info['rows']:
        require(
            1 <= row['Q_ratio_lo'] <= row['Q_ratio_hi'] < 4,
            'exact pair potential check',
        )
        if 'drift_hi' in row:
            require(row['drift_hi'] < finite_K, 'exact pair potential check')
        if (q, c) == (3, 1) and 'return_drift_hi' in row:
            require(row['return_drift_hi'] < 144, 'exact pair potential check')
    info['certified_finite_QP_K'] = finite_K
    return info
