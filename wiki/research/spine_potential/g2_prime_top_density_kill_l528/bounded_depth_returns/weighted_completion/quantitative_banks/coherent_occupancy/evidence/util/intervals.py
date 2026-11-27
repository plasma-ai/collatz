"""Exact sliding-window maxima and variances for legal six-digit observables.

No numerical quadrature, random phases or Fourier truncation is used.
The result is finite and retains its frequency/character scope.
"""
from __future__ import annotations

import heapq
import math
from bisect import bisect_right
from fractions import Fraction as F

from .checks import need


def runs(ns, depth=6):
    N = 3**depth
    codes = [
        sum((j // 3 ** (depth - 1 - k) % 3 % 2 << k for k in range(depth)))
        for j in range(N)
    ]
    common = math.lcm(*ns)
    period = N * common
    steps = [common // n for n in ns]
    heap = [(step, i) for i, step in enumerate(steps)]
    heapq.heapify(heap)
    cur = [0] * len(ns)
    xor, last = (0, 0)
    good = []
    while heap:
        t = heap[0][0]
        if xor == 0 and last < t:
            if good and good[-1][1] == last:
                good[-1] = (good[-1][0], t)
            else:
                good.append((last, t))
        while heap and heap[0][0] == t:
            _, i = heapq.heappop(heap)
            new = codes[t // steps[i] % N]
            xor ^= cur[i] ^ new
            cur[i] = new
            if t < period:
                heapq.heappush(heap, (t + steps[i], i))
        last = t
    need(last == period and xor == 0, 'intervals: last == period and xor == 0')
    return (good, period)


def sliding(good, period, width, variance=True):
    need(0 < width <= 1, 'intervals: 0 < width <= 1')
    scale = width.denominator // math.gcd(period, width.denominator)
    Z = scale * period
    D = width.numerator * (Z // width.denominator)
    intervals = [(a * scale, b * scale) for a, b in good]
    total = sum((b - a for a, b in intervals))
    mu = F(total, Z)
    F0 = sum((max(0, min(b, D) - a) for a, b in intervals if a < D))
    jumps = {}
    for a, b in intervals:
        jumps[a % Z] = jumps.get(a % Z, 0) + 1
        jumps[b % Z] = jumps.get(b % Z, 0) - 1
    starts = [a for a, b in intervals]

    def at(x):
        x %= Z
        j = bisect_right(starts, x) - 1
        return int(j >= 0 and x < intervals[j][1])

    events = {}
    for x, jump in jumps.items():
        events[x] = events.get(x, 0) - jump
        t = (x - D) % Z
        events[t] = events.get(t, 0) + jump
    slope = at(D) - at(0)
    value = F0
    low = high = F0
    last = 0
    var_num = 0
    first_high = 0
    for t in sorted({Z} | {x for x in events if x}):
        length = t - last
        if variance:
            W = Z * value - D * total
            S = Z * slope
            var_num += (
                3 * W * W * length + 3 * W * S * length * length + S * S * length**3
            )
        value += slope * length
        if value > high:
            high, first_high = (value, t % Z)
        low = min(low, value)
        if t < Z:
            slope += events[t]
        last = t
    need(value == F0, 'intervals: value == F0')
    need(0 <= low <= high <= D, 'intervals: 0 <= low <= high <= D')
    var = F(var_num, 3 * D * D * Z**3) if variance else None
    need(
        var is None or 0 <= var <= mu * (1 - mu),
        'intervals: var is None or 0 <= var <= mu * (1 - mu)',
    )
    return dict(
        width=str(width),
        period_mean=str(mu),
        maximum_window_mean=str(F(high, D)),
        minimum_window_mean=str(F(low, D)),
        attaining_start=str(F(first_high, Z)),
        exact_variance=str(var) if var is not None else None,
    )


def sector_frequencies(M, positions):
    cuts = {F(1), F(3)}
    for s in positions:
        k = 0
        while 3**k < 2**s:
            k += 1
        if k:
            cut = F(2**s, 3 ** (k - 1))
            if 1 < cut < 3:
                cuts.add(cut)
    cc = sorted(cuts)
    out = []
    for a, b in zip(cc, cc[1:]):
        x = (a + b) / 2
        ns = []
        for s in positions:
            j = 0
            while 3**j * x < 2**s:
                j += 1
            ns.append(3**j * 2 ** (M - s))
        out.append((a, b, ns))
    return out


def run():
    need(
        sliding([(0, 1)], 2, F(1, 2))['maximum_window_mean'] == '1',
        "intervals: sliding([(0, 1)], 2, F(1, 2))['maximum_window_mean'] == '1'",
    )
    need(
        F(sliding([(0, 1)], 2, F(1, 2))['exact_variance']) == F(1, 12),
        "intervals: F(sliding([(0, 1)], 2, F(1, 2))['exact_variance']) == F(1, 12)",
    )
    need(
        sliding([(0, 2)], 2, F(1, 3))['exact_variance'] == '0',
        "intervals: sliding([(0, 2)], 2, F(1, 3))['exact_variance'] == '0'",
    )
    rows = []
    M = 8
    positions = [0, 1, 2, 7, 8]
    for a, b, ns in sector_frequencies(M, positions):
        good, L = runs(ns)
        stats = [sliding(good, L, F(U, 2**M)) for U in (1, 2, 4)]
        rows.append(
            dict(
                sector=[str(a), str(b)],
                frequencies=ns,
                period_denominator=L,
                good_runs=len(good),
                stats=stats,
            )
        )
    worst = max((F(row['stats'][0]['maximum_window_mean']) for row in rows))
    H = 27
    bound = worst + F(len(rows), H)
    need(worst == F(3005, 59049), 'intervals: worst == F(3005, 59049)')
    need(
        bound == F(13940, 59049) < F(2, 5),
        'intervals: bound == F(13940, 59049) < F(2, 5)',
    )
    out = dict(
        M=M,
        positions=positions,
        rows=rows,
        worst_unit_u_window=str(worst),
        H=H,
        all_phase_upper=str(bound),
        below_two_fifths=bound < F(2, 5),
    )
    return out
