"""Exact first tests of complete climbers, block transport and entrance counts.

No time cap: each finite reach label ends at the upper boundary or a cycle.
Run from the repository root. Output is exploratory, with no asymptotic claim.
"""

import math
from collections import Counter
from fractions import Fraction

from .deep_return import stopped_balance, trace
from .graph import boundary_graph, step


def require(test, msg):
    if not test:
        raise ValueError(msg)


def ceil_root(n, d):
    lo, hi = 0, 1 << ((n.bit_length() + d - 1) // d)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**d >= n:
            hi = mid
        else:
            lo = mid
    require((hi - 1) ** d < n <= hi**d, 'integer upper threshold')
    return hi


class Reach:
    def __init__(self, H, q, c):
        self.H, self.q, self.c = H, q, c
        self.memo = {}

    def label(self, n):
        path, seen = [], {}
        v = n
        while v < self.H and v not in self.memo and v not in seen:
            require(v > 0, 'positive orbit')
            seen[v] = len(path)
            path.append(v)
            v = step(v, self.q, self.c)
        if v >= self.H:
            label = v
        elif v in self.memo:
            label = self.memo[v]
        else:
            label = -min(path[seen[v] :])
        for x in path:
            self.memo[x] = label
        return label

    def block(self, v, k):
        label = self.label(v)
        terminal = abs(label)
        x, odd, peak = v, 0, v
        for t in range(k):
            if x == terminal:
                return x, odd, peak, t, ('exit' if label > 0 else 'cycle')
            odd += x % 2
            x = step(x, self.q, self.c)
            peak = max(peak, x)
        kind = ('exit' if label > 0 else 'cycle') if x == terminal else 'live'
        return x, odd, peak, k, kind


def climbers(k, q, c, numerator, denominator, rounds=7):
    R = 1 << k
    H = ceil_root(R**numerator, denominator)
    graph = Reach(H, q, c)
    true = [n for n in range(1, R) if graph.label(n) >= H]
    mass = Counter({n: 1 for n in range(1, R)})
    exits, deaths = 0, 0
    rows, contraction = [], None
    max_multiplicity_ratio = (Fraction(), None)
    for j in range(rounds):
        new, buckets = Counter(), Counter()
        n_contract = 0
        for v, weight in mass.items():
            length = k if j == 0 else max(1, v.bit_length() - 1)
            x, odd, peak, time, kind = graph.block(v, length)
            if kind == 'exit':
                exits += weight
            elif kind == 'cycle':
                deaths += weight
            else:
                new[x] += weight
                if j == 0:
                    buckets[odd, x] += weight
                if x < v and graph.label(x) >= H:
                    n_contract += weight
                    if contraction is None:
                        contraction = dict(
                            source=v,
                            image=x,
                            clock=length,
                            odd=odd,
                            peak=peak,
                            H=H,
                            block=j,
                        )
        mass = new
        good = {v: w for v, w in mass.items() if graph.label(v) >= H}
        require(exits + sum(good.values()) == len(true), 'exact block remainder')
        require(exits + deaths + sum(mass.values()) == R - 1, 'source conservation')
        if j == 0:
            for (odd, x), weight in buckets.items():
                ratio = Fraction(weight * q**odd, math.comb(k, odd))
                if ratio > max_multiplicity_ratio[0]:
                    max_multiplicity_ratio = (ratio, [odd, x, weight])
        rows.append(
            dict(
                block=j + 1,
                live_mass=sum(mass.values()),
                distinct=len(mass),
                maximum_mass=max(mass.values(), default=0),
                exiting_mass=exits,
                cycle_mass=deaths,
                future_hit_mass=sum(good.values()),
                future_hit_distinct=len(good),
                future_hit_max=max(good.values(), default=0),
                future_hit_mean=str(Fraction(sum(good.values()), len(good)))
                if good
                else '0',
                contracting_climber_mass=n_contract,
                frontier=[[v, w] for v, w in sorted(good.items())]
                if len(good) < 60
                else None,
            )
        )
    return dict(
        map=[q, c],
        k=k,
        kappa=[numerator, denominator],
        R=R,
        H=H,
        total=len(true),
        climbers=true if len(true) < 100 else None,
        contraction_witness=contraction,
        blocks=rows,
        multiplicity_over_binomial_mean=[
            str(max_multiplicity_ratio[0]),
            max_multiplicity_ratio[1],
        ],
        labels_resolved=len(graph.memo),
        unresolved=0,
    )


def levels(a, q, c, override_R=None):
    A, H = 1 << a, 1 << (a + 1)
    R = override_R or (1 << ((5 * a + 7) // 8))
    K = 32 * a + 7
    m = (H // R).bit_length() - 1
    ann, _ = boundary_graph(A // 2, H, q, c)
    full, _ = boundary_graph(1, H, q, c)
    selected = (q, c) == (3, 1)
    starts = [
        n
        for n in range(A + 1, H, 2)
        if not selected or (n % 4 == 1 and 3 * n + 1 < 4 * A)
    ]
    support = {ann[n] for n in starts if 0 < ann[n] < A // 2}
    packets, outcomes = Counter(), Counter()
    for b in support:
        kind, u, clock = trace(b, R, H, q, c, K)
        outcomes[kind] += 1
        if kind == 'low':
            packets[u] += 1
    entrance, distinct = [0] * (m + 1), [set() for _ in range(m + 1)]
    ever = [0] * (m + 1)
    increasing_witness, repeated_witness = None, None
    for u, weight in packets.items():
        y = u
        terminal = abs(full[u])
        armed, unit = [True] * (m + 1), [0] * (m + 1)
        walk = []
        while True:
            walk.append(y)
            for i in range(m + 1):
                Y = R << i
                if armed[i] and y >= Y:
                    unit[i] += 1
                    distinct[i].add(y)
                    armed[i] = False
                if 8 * y < Y:
                    armed[i] = True
            if y == terminal:
                break
            y = step(y, q, c)
        if increasing_witness is None and any(unit[i + 1] > unit[i] for i in range(m)):
            increasing_witness = dict(u=u, mass=weight, entrances=unit, path=walk)
        if repeated_witness is None and unit[0] > 1:
            repeated_witness = dict(u=u, mass=weight, entrances=unit, path=walk)
        entrance = [e + weight * n for e, n in zip(entrance, unit)]
        ever = [e + weight * int(n > 0) for e, n in zip(ever, unit)]
    L = sum(w for u, w in packets.items() if full[u] >= H)
    require(entrance[-1] == L, 'exact final entrance mass')
    require(
        ever[-1] == L and ever[0] <= sum(packets.values()), 'distinct-source endpoints'
    )
    require(all(ever[i + 1] <= ever[i] for i in range(m)), 'nested first crossings')
    balance = stopped_balance(packets, full, H, q, c)
    cycle_terminal = sum(w * -full[u] for u, w in packets.items() if full[u] < 0)
    return dict(
        map=[q, c],
        a=a,
        R=R,
        selected_sources=len(starts),
        support=len(support),
        packets=sum(packets.values()),
        outcomes=outcomes,
        L=L,
        e=entrance,
        ever=ever,
        d=[len(s) for s in distinct],
        ratios=[
            str(Fraction(entrance[i + 1], entrance[i])) if entrance[i] else None
            for i in range(m)
        ],
        unit_increasing_witness=increasing_witness,
        repeated_base_witness=repeated_witness,
        cycle_terminal=cycle_terminal,
        balance=balance,
    )


def horizon_checks():
    rows = []
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for k in range(2, 10):
            R = 1 << k
            peaks1, peaks2 = [], []
            for n in range(R):
                x, peak, odd = n, n, 0
                for j in range(2 * k):
                    odd += x % 2
                    x = step(x, q, c)
                    peak = max(peak, x)
                    if j < k:
                        require(
                            x * (1 << (j + 1)) < R * q**odd,
                            'exact dyadic affine envelope',
                        )
                    if j + 1 == k:
                        peaks1.append(peak)
                peaks2.append(peak)
            for H in (R, 2 * R, 4 * R, R * R):
                early1 = sum(x >= H for x in peaks1)
                early2 = sum(x >= H for x in peaks2)
                if q == 3:
                    require(early1 * H <= R * R, 'exact free-horizon maximal bound')
                    cubic = (
                        Fraction(49, 9)
                        * Fraction(7, 2) ** (2 * k)
                        * (Fraction(R + k, H)) ** 3
                    )
                    require(early2 <= cubic, 'doubled-horizon cubic union bound')
                rows.append(
                    dict(map=[q, c], R=R, H=H, horizon_k=early1, horizon_2k=early2)
                )
    require(49**32 < 2**181, 'doubled-horizon exponent below 21/32')
    return rows


def moments(k, q, c):
    R, H = 1 << k, 1 << (2 * k)
    graph = Reach(H, q, c)
    for n in range(1, R):
        graph.label(n)
    mass = Counter({n: 1 for n in range(1, R)})
    scale = 1 << 60

    def interval(weights):
        lower = sum(w * math.isqrt(v * scale * scale) for v, w in weights.items())
        return lower, lower + sum(weights.values())

    initial = interval(mass)
    absorbed = Counter()
    ratios, first_increase = [], None
    budget_low, budget_high = 0, 0
    previous = initial
    j = 0
    while mass:
        new = Counter()
        for v, weight in mass.items():
            length = k if j == 0 else max(1, v.bit_length() - 1)
            x, _, _, _, kind = graph.block(v, length)
            if kind == 'live':
                new[x] += weight
            elif kind == 'exit':
                absorbed[x] += weight
        mass = new
        state = mass + absorbed
        current = interval(state)
        if first_increase is None and current[0] > previous[1]:
            first_increase = dict(
                block=j + 1,
                before=previous,
                after=current,
                surviving_sources=sum(mass.values()),
                states=len(mass),
            )
        budget_low += max(0, current[0] - previous[1])
        budget_high += max(0, current[1] - previous[0])
        ratios.append(float(Fraction(current[1], initial[0])))
        previous = current
        j += 1
        require(j <= H, 'finite block stopping without a time cap')
    return dict(
        map=[q, c],
        k=k,
        H=H,
        blocks=j,
        total_exit_mass=sum(absorbed.values()),
        first_increase=first_increase,
        max_ratio=max(ratios, default=0),
        ratios=ratios,
        positive_budget_over_initial=[
            float(Fraction(budget_low, initial[1])),
            float(Fraction(budget_high, initial[0])),
        ],
        positive_budget_interval=[budget_low, budget_high],
        scale=scale,
    )
