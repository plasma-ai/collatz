"""Original-rank check and unrestricted literal decoding of phase-state seeds."""

import json
from collections import defaultdict
from itertools import product
from pathlib import Path

from . import literal as C
from . import potentials as P
from . import phase_graph as G

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def source(ss):
    return sum(((1,) * s + (2, 2) for s in ss), ())


def state_value(u, x):
    h, j, b = u
    return 29 * C.F(2) ** h * C.F(3) ** j * (x - 1) / 18 + b


def restricted(ss, states, edges):
    w = source(ss)
    xs = C.cycle(w)
    M = max(xs)
    by = defaultdict(list)
    for u, v, s, t in edges:
        by[s].append((u, v, s, t))
    selected = []
    pos = 0
    for s in ss:
        allowed = []
        for edge in by[s]:
            u, v, _, t = edge
            z = state_value(u, xs[pos])
            vals = []
            for a in t:
                vals.append(z)
                z = (3 * z + 1) / (1 << a)
            C.need(
                z == state_value(v, xs[(pos + s + 2) % len(w)]),
                'literal edge endpoints',
            )
            if min(vals) > 0 and max(vals) < M:
                allowed.append(edge)
        selected.append(allowed)
        pos += s + 2
    for start in states:
        paths = {start: []}
        for choices in selected:
            nxt = {}
            for edge in choices:
                if edge[0] in paths and edge[1] not in nxt:
                    nxt[edge[1]] = paths[edge[0]] + [edge]
            paths = nxt
            if not paths:
                break
        if start in paths:
            path = paths[start]
            t = sum((edge[3] for edge in path), ())
            rec = P.record(w, P.potential(w, t))
            C.need(
                rec['full_G'] and C.F(rec['target_max']) < M,
                'full-G original-rank graph return',
            )
            return dict(record=rec, path=path, edge_counts=list(map(len, selected)))
    return dict(record=None, edge_counts=list(map(len, selected)))


def seeds(w, states):
    xs = C.cycle(w)
    M = max(xs)
    K, A = len(w), sum(w)
    D = C.det(w)
    counts = dict(seeds=0, eligible=0, returns=0, lower_max=0, lower_rank=0)
    best = None
    for u in states:
        counts['seeds'] += 1
        z = state_value(u, xs[0])
        if (
            z <= 0
            or z.numerator % 2 == 0
            or z.denominator % 2 == 0
            or (D * z).denominator != 1
        ):
            continue
        counts['eligible'] += 1
        ans = C.decode(z, K, A)
        if ans is None:
            continue
        t, ys = ans
        counts['returns'] += 1
        counts['lower_max'] += max(ys) < M
        rank = (C.period(t), max(ys))
        counts['lower_rank'] += rank < (C.period(w), M)
        if best is None or rank < best[0]:
            best = (rank, u, t)
    result = dict(counts=counts)
    if best:
        result.update(state=best[1], record=P.record(w, P.potential(w, best[2])))
    return result


def fixed(ss):
    w = source(ss)
    t = sum(((1, 1, 3) if s == 1 else (3, 1, 1, 1) for s in ss), ())
    rec = P.record(w, P.potential(w, t))
    xs = C.cycle(w)
    pos = 0
    bs = []
    for s in ss:
        bs.append(xs[pos])
        pos += s + 2
    X = max(bs)
    C.need(
        all(s == 1 for s, x in zip(ss, bs) if x == X),
        'maximal source boundary carries label one',
    )
    C.need(C.F(rec['source_max']) <= (9 * X + 5) / 4, 'source maximum bound')
    C.need(
        C.F(rec['target_max']) >= (29 * X - 55) / 8, 'target peak at maximal boundary'
    )
    C.need(
        C.period(w) == C.period(t),
        'unique ternary-gap decoding retains primitive period',
    )
    return dict(source_s=ss, max_boundary=str(X), record=rec)


def main():
    states, edges = G.build()
    C.need((len(states), len(edges)) == (182, 681), 'phase graph reconstruction')
    C.need(C.carry(source((2,))) == 73, 'exact expanding R2 numerator')
    for u, v, s, t in edges:
        block = source((s,))
        for x in (C.F(0), C.F(1)):
            left = (3 ** len(t) * state_value(u, x) + C.carry(t)) / (1 << sum(t))
            moved = (3 ** len(block) * x + C.carry(block)) / (1 << sum(block))
            C.need(
                left == state_value(v, moved), 'independent formal affine edge identity'
            )
    assets = json.loads((ASSETS / 'phase_sources.json').read_text())
    # Complete small primitive labels validate the maximum and primitive argument.
    fixed_checks = 0
    sample = None
    for n in range(1, 10):
        for ss in product((1, 2), repeat=n):
            w = source(ss)
            if (
                C.period(w) != len(w)
                or C.det(w) <= 0
                or min(ss[i:] + ss[:i] for i in range(n)) != ss
            ):
                continue
            rec = fixed(ss)
            fixed_checks += 1
            if C.F(rec['max_boundary']) > 37 and sample is None:
                sample = rec
    out = dict(fixed_map_checks=fixed_checks, fixed_map_large_sample=sample, cases=[])
    for name in ('mixed_source_s', 'rejected_source_s'):
        ss = assets[name]
        w = source(ss)
        rr = restricted(ss, states, edges)
        sr = seeds(w, states)
        fullstates = [
            (h, j, b)
            for h in range(-4, 9)
            for j in range(-3, 4)
            for b in range(-128, 129)
        ]
        broad = seeds(w, fullstates)
        out['cases'].append(
            dict(
                name=name,
                source_s=ss,
                restricted=rr,
                component_seeds=sr,
                broad_seeds=broad,
            )
        )
        print(
            name,
            'height graph',
            rr['record'] is not None,
            'component seeds',
            sr['counts'],
            'broad seeds',
            broad['counts'],
            flush=True,
        )
    print('fixed-map primitive/maximum checks', fixed_checks, flush=True)

    return out
