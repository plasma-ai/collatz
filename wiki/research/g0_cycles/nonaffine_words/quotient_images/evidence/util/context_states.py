"""Context-certified maximum descent in the exact quotient graph.

States mean Y=((7*2^max(a,0))*X+b)/(9*2^max(-a,0)).
All coefficients have only 2 and 3 in their denominators. A closed path
constructs its target; local source lookahead certifies its global maximum.
"""

from __future__ import annotations

import json
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

from util.changed import cycle, gauge, need
from util.quotient import attempt, oddstep

OUT = Path(__file__).resolve().parents[1] / 'output'


def coefficients(state):
    a, b = state
    den = 9 * 2 ** max(-a, 0)
    return F(7 * 2 ** max(a, 0), den), F(b, den)


def graph(amax=2, bmax=128, emax=12):
    states = [
        (a, b)
        for a in range(-amax, amax + 1)
        for b in range(-bmax, bmax + 1)
        if b % 2 == (a != 0) and 21 * 2 ** max(a, 0) + b > 0
    ]
    present = set(states)
    edges = defaultdict(list)
    for u in states:
        a, b = u
        slope, offset = coefficients(u)
        for e in range(1, emax + 1):
            for ap in range(-amax, amax + 1):
                f = a + e - ap
                if f < 1:
                    continue
                bp = (3 * offset + 1 - slope) / 2**f * (9 * 2 ** max(-ap, 0))
                if bp.denominator != 1:
                    continue
                v = (ap, int(bp))
                if v in present:
                    edges[(u, e)].append((v, f))
    return states, edges


def guards(w, states, lookahead=6):
    allowed = []
    for i in range(len(w)):
        pref = [(F(1), F(0), 0)]
        A, B = F(1), F(0)
        for t in range(1, min(len(w), lookahead) + 1):
            e = w[(i + t - 1) % len(w)]
            A, B = 3 * A / 2**e, (3 * B + 1) / 2**e
            pref.append((A, B, t))
        row = {}
        for s in states:
            alpha, beta = coefficients(s)
            for A, B, t in pref:
                if alpha <= A and 3 * (A - alpha) + B - beta > 0:
                    row[s] = t
                    break
        allowed.append(row)
    return allowed


def path(w, states, edges, allowed):
    for start in sorted(allowed[0]):
        seen = {start: ()}
        for i, e in enumerate(w):
            nxt = {}
            for u, walk in seen.items():
                for v, f in edges.get((u, e), ()):
                    if v in allowed[(i + 1) % len(w)] and v not in nxt:
                        nxt[v] = walk + ((u, e, f, v),)
            seen = nxt
            if not seen:
                break
        if start in seen:
            return seen[start]
    return None


def certificate(w, states, edges):
    allowed = guards(w, states)
    walk = path(w, states, edges, allowed)
    if walk is None:
        return None
    fs = tuple(row[2] for row in walk)
    xs = cycle(w)
    ys = tuple(
        coefficients(row[0])[0] * x + coefficients(row[0])[1]
        for row, x in zip(walk, xs)
    )
    need(ys == cycle(fs), 'full unit closure from affine state identities')
    need(sum(w) == sum(fs), 'same complete counts')
    rec = dict(
        source=w,
        target=fs,
        states=[r[0] for r in walk],
        lookahead=[allowed[i][r[0]] for i, r in enumerate(walk)],
        source_values=xs,
        target_values=ys,
        source_min=min(xs),
        source_max=max(xs),
        target_max=max(ys),
    )
    if min(xs) < 3:
        rec['status'] = 'outside_positive_integer_guard'
        return rec
    need(all(y > 0 for y in ys), 'whole target positive')
    need(
        all(y < xs[(i + rec['lookahead'][i]) % len(w)] for i, y in enumerate(ys)),
        'every context maximum witness',
    )
    need(max(ys) < max(xs), 'strict original maximum')
    need(
        all(
            oddstep(ys[i], 3, 1) == (ys[(i + 1) % len(ys)], fs[i])
            for i in range(len(ys))
        ),
        'all exact target valuations',
    )
    pp, qq = gauge(w, xs)
    exponents = [p.bit_length() - 1 for p in pp]
    shift = max(0, max(row[0][0] - t for t, row in zip(exponents, walk)))
    p0 = 7 * 2**shift
    # Adding 9b preserves every residue mod the whole source denominator b.
    # It makes the numerator odd when binary lift normalization made it even.
    source_den = xs[0].denominator
    numerator = p0 if p0 % 2 else p0 + 9 * source_den
    residues = []
    radius = 0
    for i, row in enumerate(walk):
        a, b = row[0]
        lift = 2 ** (shift + exponents[i] - a)
        residue = numerator * qq[i] - 9 * lift * ys[i]
        need(residue.denominator == 1, 'integer source-derived residue')
        z = numerator * qq[i]
        r0 = z.numerator * pow(z.denominator, -1, 9) % 9
        if 2 * r0 >= 9:
            r0 -= 9
        dz = (residue - r0) / 9
        need(dz.denominator == 1, 'full residue congruence')
        radius = max(radius, int(abs(dz)))
        need((9 * lift * ys[i] + residue) / (numerator * pp[i]) == xs[i], 'inverse row')
        residues.append(residue)
    rows, why = attempt(w, 3, 1, numerator, 9, radius)
    hit = next((r for r in rows if set(r['target_values']) == set(ys)), None)
    need(why == 'checked' and hit is not None, 'actual quotient-image component')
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
        len(states) == 414 and sum(map(len, edges.values())) == 1175,
        'declared context graph',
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
        if label in {'G7', 'seven_block', 'prime186793'}:
            need(
                row is not None and row['status'] == 'accepted',
                'retained context success',
            )
        elif label in {'seven_hole', 'orphan14303', 'forcing295_normalized'}:
            need(row is None, 'retained bounded-graph rejection')
        records.append(dict(label=label, result=row))
        print(
            'CASE',
            label,
            'no_guarded_closed_path'
            if row is None
            else {
                k: row[k] for k in ('status', 'source_min', 'source_max', 'target_max')
            },
            flush=True,
        )
    (OUT / 'context_states.json').write_text(
        json.dumps(
            dict(
                state_count=len(states),
                edge_count=sum(map(len, edges.values())),
                cases=records,
            ),
            default=str,
            indent=2,
        )
        + '\n'
    )
    # Replay the already tested two graph sizes and two context lengths.
    rejected = [
        ('prime_target', (3,) + (1,) * 11 + (3, 4, 3), F(17269355, 2428309)),
        ('seven_hole', (1, 1, 3, 1, 1, 2, 1, 3), F(1663, 233)),
        (
            'orphan',
            (2, 2, 1, 3, 1, 1, 2, 2, 1, 1, 3, 1, 1, 2, 1, 2, 1),
            F(1152985, 14303),
        ),
        ('forcing295', (1, 1, 2, 2, 1, 3), F(977, 295)),
    ]
    replay = []
    for amax, bmax in ((2, 128), (3, 256)):
        ss, ee = graph(amax, bmax)
        for label, w, minimum in rejected:
            need(
                min(cycle(w)) == minimum and minimum > 3,
                'exact rejected positive source',
            )
            for lookahead in (6, len(w)):
                walk = path(w, ss, ee, guards(w, ss, lookahead))
                need(walk is None, 'complete specified context rejection')
                replay.append(
                    dict(label=label, amax=amax, bmax=bmax, lookahead=lookahead)
                )
    (OUT / 'context_repair.json').write_text(json.dumps(replay, indent=2) + '\n')


if __name__ == '__main__':
    main()
