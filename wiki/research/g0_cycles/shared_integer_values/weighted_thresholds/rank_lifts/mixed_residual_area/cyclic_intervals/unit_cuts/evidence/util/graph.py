"""Complete least-label graph; exact threshold and cost filters."""

from __future__ import annotations

from fractions import Fraction as F


def graph(d):
    M = 12 * d
    t = (M & -M).bit_length() - 1
    vertices = [h for h in range(7, M, 2) if h % 3]
    edges = {h: {} for h in vertices}
    for h in vertices:
        for e in range(1, t + 2):
            g = 1 << min(e, t)
            if (3 * h + 1) % g:
                continue
            mod = M // g
            r = (3 * h + 1) // g * pow((1 << e) // g, -1, mod) % mod
            for v in range(r, M, mod):
                if v < 7 or v % 2 == 0 or v % 3 == 0 or (v == h):
                    continue
                if (e == 1) != (v > h):
                    continue
                edges[h][v] = min(e, edges[h].get(v, e))
    return (vertices, edges)


def component_at(vertices, edges, L):
    allowed = set((h for h in vertices if h <= L))
    forward = {L}
    queue = [L]
    while queue:
        u = queue.pop()
        for v in edges[u]:
            if v in allowed and v not in forward:
                forward.add(v)
                queue.append(v)
    reverse = {h: [] for h in forward}
    for h in forward:
        for v in edges[h]:
            if v in forward:
                reverse[v].append(h)
    both = {L}
    queue = [L]
    while queue:
        u = queue.pop()
        for v in reverse[u]:
            if v not in both:
                both.add(v)
                queue.append(v)
    return both


def test(d, require_negative=True):
    vertices, edges = graph(d)
    rec = dict(
        d=d,
        vertices=len(vertices),
        edges=sum(map(len, edges.values())),
        thresholds=0,
        cyclic=0,
        size_survives=0,
        cost_survives=0,
        negative_row_survives=0,
        first_survivor=None,
        unit_cost_survives=0,
        first_unit_survivor=None,
        unit_thresholds=[],
        max_slack=None,
    )
    for L in vertices:
        S = component_at(vertices, edges, L)
        rec['thresholds'] += 1
        if len(S) < 2:
            continue
        rec['cyclic'] += 1
        slack = 2 * len(S) + 4 * d - 1 - L
        if rec['max_slack'] is None or slack > rec['max_slack']:
            rec['max_slack'] = slack
        Kmin = max(2, (L - 4 * d + 2) // 2)
        Kmax = min(len(S), 4 * d - 5)
        if Kmin > Kmax:
            continue
        rec['size_survives'] += 1
        costs = sorted((min((e for v, e in edges[h].items() if v in S)) for h in S))
        total = 0
        feasible = []
        for K, c in enumerate(costs, 1):
            total += c
            if Kmin <= K <= Kmax and total < 2 * K:
                feasible.append(K)
        if not feasible:
            continue
        rec['cost_survives'] += 1
        neg = [
            (h, v, e)
            for h in S
            for v, e in edges[h].items()
            if v in S and (1 << e) * v < 3 * h + 1
        ]
        if not neg and require_negative:
            continue
        rec['negative_row_survives'] += bool(neg)
        if rec['first_survivor'] is None:
            rec['first_survivor'] = dict(
                L=L,
                component=sorted(S),
                possible_K=[min(feasible), max(feasible)],
                negative=neg[0] if neg else None,
            )
        unitcosts = sorted(
            (
                F(min((e for v, e in edges[h].items() if v in S)))
                - F(8, 5)
                - F(1, 2 * h)
                for h in S
            )
        )
        unit_total = F(0)
        unitfeasible = []
        for K, c in enumerate(unitcosts, 1):
            unit_total += c
            if Kmin <= K <= Kmax and unit_total < 0:
                unitfeasible.append(K)
        if unitfeasible:
            rec['unit_cost_survives'] += 1
            rec['unit_thresholds'].append(L)
            if rec['first_unit_survivor'] is None:
                rec['first_unit_survivor'] = dict(
                    L=L,
                    component=sorted(S),
                    possible_K=[min(unitfeasible), max(unitfeasible)],
                    negative=neg[0] if neg else None,
                )
    return rec
