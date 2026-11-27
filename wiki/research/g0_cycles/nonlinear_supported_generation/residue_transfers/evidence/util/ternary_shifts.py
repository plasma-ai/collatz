"""Shifted 16/27 boundary rules, with no shared-conductor gate at 3.

Boundary representatives use the complete uniform interval for n>=55.
One-tile enumeration is complete in b, by a 2-adic tail bound.
The joint panel is explicitly limited to two tiles, b,c in 1..6.
"""

from audit import need, OUT
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
from phase_rules import affines, carry, decode, word
from uniform_shifts import scc


def tail_bound(j):
    N, S = (16 * 1121 - 729 * j, 0)
    for i in range(5):
        M = N - 27 * 3 ** (5 - i)
        need(M % 3, 'M % 3')
        a = (abs(M) & -abs(M)).bit_length() - 1
        if a == 0:
            return S
        N = M // 2**a
        S += a
    R = 27 - N
    need(R % 3, 'R % 3')
    return S + (abs(R) & -abs(R)).bit_length() - 1


def comparison(w, t, j):
    ss = affines(w)
    tt = affines(tuple(t) + (1,), Q(16, 27), Q(j, 27))
    cuts = []
    indices = []
    for a, b in ss:
        options = [((bb - b) / (a - aa), i) for i, (aa, bb) in enumerate(tt) if aa < a]
        options += [(Q(0), i) for i, (aa, bb) in enumerate(tt) if aa == a and bb < b]
        if not options:
            return None
        cut, i = min(options)
        cuts.append(cut)
        indices.append(i)
    cutoff = max([Q(0)] + cuts)
    threshold = max(55, cutoff.numerator // cutoff.denominator + 1)
    need(
        all(
            (
                tt[i][0] <= a and tt[i][0] * threshold + tt[i][1] < a * threshold + b
                for (a, b), i in zip(ss, indices)
            )
        ),
        'all((tt[i][0] <= a and tt[i][0] * threshold + tt[i][1] < a * threshold + b for (a, b), i in zip(ss, indices)))',
    )
    return dict(threshold=threshold, indices=indices)


def positive_cycle(vertices, edges, weight=lambda e: e['delta']):
    d = {v: 0 for v in vertices}
    pred = {}
    for iteration in range(len(vertices)):
        changed = None
        for ei, e in enumerate(edges):
            candidate = d[e['j']] + weight(e)
            if candidate > d[e['jp']]:
                d[e['jp']] = candidate
                pred[e['jp']] = ei
                changed = e['jp']
        if changed is None:
            need(
                all((d[e['jp']] >= d[e['j']] + weight(e) for e in edges)),
                "all((d[e['jp']] >= d[e['j']] + weight(e) for e in edges))",
            )
            return dict(positive_cycle=None, potential=d, iterations=iteration)
    v = changed
    for _ in vertices:
        v = edges[pred[v]]['j']
    start = v
    cycle = []
    while True:
        ei = pred[v]
        cycle.append(ei)
        v = edges[ei]['j']
        if v == start:
            break
    cycle.reverse()
    need(
        all(
            (
                edges[cycle[i]]['jp'] == edges[cycle[(i + 1) % len(cycle)]]['j']
                for i in range(len(cycle))
            )
        ),
        "all((edges[cycle[i]]['jp'] == edges[cycle[(i + 1) % len(cycle)]]['j'] for i in range(len(cycle))))",
    )
    need(
        sum((weight(edges[i]) for i in cycle)) > 0,
        'sum((weight(edges[i]) for i in cycle)) > 0',
    )
    return dict(
        positive_cycle=[edges[i] for i in cycle], potential=None, iterations=iteration
    )


def main():
    js = [j for j in range(-879, 389, 2) if j % 3]
    lifts = defaultdict(list)
    for j in js:
        lifts[j % 27].append(j)
    bounds = {j: tail_bound(j) for j in js}
    max_b = max(bounds.values()) - 7
    edges = []
    for bs in [(b,) for b in range(1, max_b + 1)] + list(
        product(range(1, 7), repeat=2)
    ):
        w = word(bs)
        C, K, A = (carry(w), len(w), sum(w))
        jp_residue = -16 * 1121 * pow(2, -bs[-1] - 7, 27) % 27
        for j in js:
            for jp in lifts[jp_residue]:
                num = 16 * C + 2**A * jp - 3**K * j
                need(num % 27 == 0, 'num % 27 == 0')
                t = decode(num // 27, K, A)
                if t is None:
                    continue
                if len(bs) == 1:
                    need(A <= bounds[j], 'A <= bounds[j]')
                comp = comparison(w, t, j)
                edges.append(
                    dict(
                        j=j,
                        jp=jp,
                        bs=bs,
                        target=t,
                        delta=sum((3 - b for b in bs)),
                        comparison=comp,
                    )
                )
    panels = []
    for label, ee in [
        ('single', [e for e in edges if len(e['bs']) == 1]),
        ('joint', edges),
        ('joint_compared', [e for e in edges if e['comparison'] is not None]),
    ]:
        audit = positive_cycle(js, ee)
        parts = scc(js, ee)
        summary = dict(
            label=label,
            vertices=len(js),
            edges=len(ee),
            max_single_b=max_b,
            largest_scc=max(map(len, parts)),
            has_positive_winding=audit['positive_cycle'] is not None,
            max_threshold=max(
                [
                    e['comparison']['threshold']
                    for e in ee
                    if e['comparison'] is not None
                ],
                default=None,
            ),
        )
        panels.append(dict(summary=summary, audit=audit))
        print(json.dumps(summary), flush=True)
    (OUT / 'ternary_shifts.json').write_text(
        json.dumps(dict(tail_bounds=bounds, edges=edges, panels=panels), indent=2)
        + '\n'
    )


if __name__ == '__main__':
    main()
