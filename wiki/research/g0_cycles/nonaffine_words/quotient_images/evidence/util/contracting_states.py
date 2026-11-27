"""Replay the rejected pointwise-contraction state constructor.

States (h,c) mean Y=(7X-c)/(9*2^h). Every state has 0<Y<X for X>=3.
The source word is input; no target word is supplied. Closed state paths give
same-count literal targets, ordinary integrality by full unit closure, and
strict original maximum descent if admissible. The product identity in the
owning research proves that a positive same-count pointwise contraction is
impossible; this finite replay retains the tested controls, not coverage.
"""

from __future__ import annotations

import json
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

from util.changed import cycle, gauge, need
from util.quotient import attempt, oddstep

OUT = Path(__file__).resolve().parents[1] / 'output'


def graph(hmax=4):
    states = [
        (h, c)
        for h in range(hmax + 1)
        for c in range(22 - 27 * 2**h, 21)
        if c % 2 == (h > 0)
    ]
    by = defaultdict(list)
    for u in states:
        h, c = u
        n = 3 * c + 7 - 9 * 2**h
        need(n != 0, 'no zero numerator in these states')
        e = 0
        while n % 2 == 0:
            n //= 2
            e += 1
        for exponent in range(1, e + 1):
            cp = (3 * c + 7 - 9 * 2**h) // 2**exponent
            for hp in range(hmax + 1):
                f = exponent + hp - h
                v = (hp, cp)
                if f >= 1 and v in states:
                    by[(u, exponent)].append((v, f))
    return states, by


def path(w, states, edges):
    for start in states:
        seen = {start: ()}
        for e in w:
            nxt = {}
            for u, walk in seen.items():
                for v, f in edges.get((u, e), ()):
                    if v not in nxt:
                        nxt[v] = walk + ((u, e, f, v),)
            seen = nxt
            if not seen:
                break
        if start in seen:
            return seen[start]
    return None


def certificate(w, states, edges, d=1):
    walk = path(w, states, edges)
    if walk is None:
        return None
    xs = cycle(w, 3, d)
    need(d == 1, 'this constructor consumes literal unit forcing')
    fs = tuple(edge[2] for edge in walk)
    ys = tuple((7 * x - c) / (9 * 2**h) for x, ((h, c), _, _, _) in zip(xs, walk))
    need(cycle(fs) == ys, 'constructed target is the literal fixed point')
    pp, qq = gauge(w, xs)
    rec = dict(
        source=w,
        target=fs,
        states=[edge[0] for edge in walk],
        source_values=xs,
        target_values=ys,
        source_min=min(xs),
        source_max=max(xs),
        target_max=max(ys),
    )
    if min(xs) < 3:
        rec['status'] = 'outside_positive_integer_guard'
        return rec
    need(all(0 < y < x for x, y in zip(xs, ys)), 'pointwise contraction')
    need(
        all(
            oddstep(y, 3, 1) == (ys[(i + 1) % len(ys)], fs[i]) for i, y in enumerate(ys)
        ),
        'every literal valuation',
    )
    need(sum(w) == sum(fs), 'same full exponent total')
    need(not all(y == 1 for y in ys), 'nontrivial target on tested source')
    residues = tuple(c * p for p, ((h, c), _, _, _) in zip(pp, walk))
    lifts = tuple(2**h * p for p, ((h, c), _, _, _) in zip(pp, walk))
    z = []
    for i, (r, lift) in enumerate(zip(residues, lifts)):
        need(7 * qq[i] - 9 * lift * ys[i] == r, 'quotient row')
        need((9 * lift * ys[i] + r) / (7 * pp[i]) == xs[i], 'source inverse')
        t = 7 * qq[i]
        r0 = t.numerator * pow(t.denominator, -1, 9) % 9
        if 2 * r0 >= 9:
            r0 -= 9
        offset = F(r - r0, 9)
        need(offset.denominator == 1, 'full nine congruence')
        z.append(abs(offset))
    radius = int(max(z))
    rows, why = attempt(w, 3, 1, 7, 9, radius)
    hit = next((r for r in rows if set(r['target_values']) == set(ys)), None)
    need(why == 'checked' and hit is not None, 'accepted exact quotient component')
    rec.update(
        status='accepted',
        radius=radius,
        quotient={k: v for k, v in hit.items() if k != 'images'},
    )
    return rec


def main():
    OUT.mkdir(exist_ok=True)
    states, edges = graph()
    need(
        len(states) == 414 and sum(map(len, edges.values())) == 902,
        'declared contraction graph',
    )
    print('GRAPH', len(states), sum(map(len, edges.values())), flush=True)
    cases = [
        ('G7', (1, 2) * 7 + (1, 1, 4)),
        ('seven_block', (1, 1, 3)),
        ('seven_hole', (1, 1, 3, 1, 1, 2, 1, 3)),
        ('prime186793', (1,) * 12 + (2, 3, 7)),
        ('orphan14303', (2, 2, 1, 3, 1, 1, 2, 2, 1, 1, 3, 1, 1, 2, 1, 2, 1)),
        ('forcing295_normalized', (1, 1, 2, 2, 1, 3)),
        ('unit_fixed', (2,)),
        ('negative5', (1, 2)),
        ('negative17', (1, 1, 1, 2, 1, 1, 4)),
    ]
    records = []
    for label, w in cases:
        row = certificate(w, states, edges)
        need(
            row is None or row['status'] != 'accepted',
            'no positive retained contraction',
        )
        records.append(dict(label=label, result=row))
        print(
            'CASE',
            label,
            'no_closed_path'
            if row is None
            else {
                k: row[k] for k in ('status', 'source_min', 'source_max', 'target_max')
            },
            flush=True,
        )
    data = dict(
        state_count=len(states),
        edge_count=sum(map(len, edges.values())),
        states=states,
        edges=[(u, e, v, f) for (u, e), vs in edges.items() for v, f in vs],
        cases=records,
    )
    (OUT / 'contracting_states.json').write_text(
        json.dumps(data, default=str, indent=2) + '\n'
    )


if __name__ == '__main__':
    main()
