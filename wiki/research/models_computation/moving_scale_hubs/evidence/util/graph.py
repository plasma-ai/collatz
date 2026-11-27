"""Exact finite graph checks; no asymptotic inference."""

import math
from collections import Counter


def step(n, q, c):
    return (q * n + c) // 2 if n % 2 else n // 2


def boundary_graph(lo, hi, q, c):
    """Labels for lo <= n < hi; positive = first boundary, negative = cycle.

    Heights and low endpoints are positive. A negative label records the
    negative of the minimum of a detected cycle. Distance is -1 for a cycle
    basin and otherwise the exact number of steps to the first boundary.
    """
    labels = [0] * hi
    distance = [-1] * hi
    for n in range(lo, hi):
        if labels[n]:
            continue
        path, positions = ([], {})
        v = n
        while lo <= v < hi and (not labels[v]) and (v not in positions):
            positions[v] = len(path)
            path.append(v)
            v = step(v, q, c)
        if not lo <= v < hi:
            label, dist = (v, 0)
        elif labels[v]:
            label, dist = (labels[v], distance[v])
        else:
            label, dist = (-min(path[positions[v] :]), -1)
        for v in reversed(path):
            labels[v] = label
            if dist >= 0:
                dist += 1
            distance[v] = dist
    return (labels, distance)


def direct_label(n, lo, hi, q, c):
    seen = {}
    path = []
    while lo <= n < hi and n not in seen:
        seen[n] = len(path)
        path.append(n)
        n = step(n, q, c)
    if lo <= n < hi:
        return (-min(path[seen[n] :]), -1)
    return (n, len(path))


def check_small_graphs():
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        for hi in range(3, 90):
            for lo in {1, max(1, math.isqrt(hi)), hi // 2}:
                labels, times = boundary_graph(lo, hi, q, c)
                for n in range(lo, hi):
                    if not (labels[n], times[n]) == direct_label(n, lo, hi, q, c):
                        raise ValueError(
                            "(labels[n], times[n]) == direct_label(n, lo, hi, q, c)"
                        )


def analyse(A, q, c):
    labels, times = boundary_graph(1, A, q, c)
    exits = Counter(v for v in labels[1:] if v >= A)
    a, maximum = max(exits.items(), key=lambda item: (item[1], -item[0]))
    d = max(2, math.isqrt(A))
    first, _ = boundary_graph(d, A, q, c)
    low_flux = Counter(range(1, d))
    direct = Counter()
    for n in range(d, A):
        label = first[n]
        if label >= A:
            direct[label] += 1
        elif label > 0:
            low_flux[label] += 1
    composed = direct.copy()
    post = Counter()
    for m, weight in low_flux.items():
        if labels[m] >= A:
            composed[labels[m]] += weight
            post[labels[m]] += weight
    if not composed == exits:
        raise ValueError("composed == exits")
    if not all(times[n] < A for n in range(1, A) if labels[n] >= A):
        raise ValueError("all((times[n] < A for n in range(1, A) if labels[n] >= A))")
    if not all((d // 2 <= m < d for m, w in low_flux.items() if w > 1)):
        raise ValueError("all((d // 2 <= m < d for m, w in low_flux.items() if w > 1))")
    members = [n for n in range(1, A) if labels[n] == a]
    finite = {
        str(k): sum(times[n] <= k * (A.bit_length() - 1) for n in members)
        for k in (1, 2, 4)
    }
    row = {
        "map": [q, c],
        "A": A,
        "max_fibre": maximum,
        "target": a,
        "least_start": min(members),
        "mean_time_at_max": sum(times[n] for n in members) / maximum,
        "max_time_at_max": max(times[n] for n in members),
        "max_exit_time": max(times),
        "max_fibre_exponent": math.log(maximum, A),
        "total_exiting": sum(exits.values()),
        "exit_targets": len(exits),
        "cycle_basin_starts": sum(v < 0 for v in labels[1:]),
        "unresolved": 0,
        "D": d,
        "low_exit_starts": sum(labels[m] >= A for m in range(1, d)),
        "post_dip_fibres": len(post),
        "max_post_dip": max(post.values(), default=0),
        "max_fibre_truncations_log2A": finite,
        "moment_exponents": {
            str(p): math.log(sum(v**p for v in exits.values()), A) / p
            for p in (2, 3, 4)
        },
    }
    return row
