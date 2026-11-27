"""Exact unchanged-run defect systems and support-preserving ratio reorderings."""

import json
from fractions import Fraction
from itertools import permutations
from math import gcd, lcm
from pathlib import Path

from .first_tests import literal, need, support
from .raw_graphs import cycle_value

ROOT = Path(__file__).resolve().parents[1] / 'output'


def defect_record(states, es, gs, m=3, c=1):
    n = len(states)
    D, C, xs = cycle_value(es, m, c)
    changed = [i for i, g in enumerate(gs) if g > 1]
    need(changed, 'a proper edge is required')
    runs = []
    for j, p in enumerate(changed):
        nxt = changed[(j + 1) % len(changed)]
        start = (p + 1) % n
        cur, B, r = start, 0, 0
        while cur != nxt:
            need(gs[cur] == 1, 'unchanged run')
            B += es[cur]
            r += 1
            cur = (cur + 1) % n
        t = (Fraction(states[start]) - xs[start]) / 2**B
        need(t > 0, 'strict normalized descent')
        runs.append(
            dict(
                chord_index=p,
                chord=[states[p], states[start]],
                e=es[p],
                g=gs[p],
                start=states[start],
                B=B,
                r=r,
                t=str(t),
                short=states[start] > 2 ** (B + 1),
            )
        )
    for j, run in enumerate(runs):
        prev = runs[j - 1]
        lhs = 2 ** (run['e'] + run['B']) * Fraction(run['t'])
        lhs -= m ** (prev['r'] + 1) * Fraction(prev['t'])
        need(lhs == c * (run['g'] - 1), 'compressed defect equation')
    ints = all(x.denominator == 1 for x in xs)
    even_ts = all(
        Fraction(r['t']).denominator == 1 and Fraction(r['t']).numerator % 2 == 0
        for r in runs
    )
    need(ints == even_ts, 'exact even-integer defect criterion')
    if ints:
        need(all(r['short'] for r in runs), 'unchanged-run height obstruction')
    return dict(
        states=states,
        word=es,
        offsets=gs,
        D=D,
        C=C,
        normalized=list(map(str, xs)),
        integral=ints,
        runs=runs,
        height_obstruction=any(not r['short'] for r in runs),
    )


def permutation_lift(rows, perm, m, c):
    q = [Fraction(1)]
    for j in perm:
        u, _, v = rows[j]
        q.append(q[-1] * Fraction(v, u))
    need(q[-1] == 1, 'permuted ratios balance')
    scale = lcm(*(z.denominator for z in q[:-1]))
    Ns = [int(scale * z) for z in q[:-1]]
    es = [rows[j][1] for j in perm]
    gs = [gcd(Ns[i], Ns[(i + 1) % len(Ns)]) for i in range(len(Ns))]
    need(gcd(*Ns) == 1, 'primitive integer clearing')
    for i, j in enumerate(perm):
        u, e, v = rows[j]
        need(
            Ns[i] // gs[i] == u and Ns[(i + 1) % len(Ns)] // gs[i] == v,
            'the quotient row is exactly the original integer unit row',
        )
        need(2**e * Ns[(i + 1) % len(Ns)] - m * Ns[i] == c * gs[i], 'gcd offset')
    return Ns, es, gs


def main():
    old = json.loads((ROOT / 'raw_graphs.json').read_text())
    out = {'path_loops': {}, 'permutations': {}}
    for name, obj in old.items():
        if not name.startswith('path'):
            continue
        records = [
            defect_record(z['states'], z['word'], z['normalizers'])
            for z in obj['loops']
            if z['proper']
        ]
        out['path_loops'][name] = records
        print(
            name,
            'proper loops',
            len(records),
            'height blocked',
            sum(z['height_obstruction'] for z in records),
            'height survives',
            sum(not z['height_obstruction'] for z in records),
            flush=True,
        )

    for name, n, m, c in [
        ('M5', 5, 3, -1),
        ('M17', 17, 3, -1),
        ('F13', 13, 5, 1),
        ('F17', 17, 5, 1),
    ]:
        rows = literal(n, m, c)
        original = [u for u, e, v in rows]
        S = set(support(original + [2, m]))
        total = integral = proper_integral = 0
        example = None
        norms = set()
        for perm in permutations(range(len(rows))):
            Ns, es, gs = permutation_lift(rows, perm, m, c)
            D, C, xs = cycle_value(es, m, c)
            total += 1
            if xs[0].denominator != 1:
                continue
            integral += 1
            norms.add(tuple(sorted(set(map(int, xs)))))
            if max(gs) == 1:
                continue
            proper_integral += 1
            need(max(Ns) > max(xs), 'proper lift cannot have smaller height')
            need(all(x < N for x, N in zip(xs, Ns)), 'strict lift comparison')
            if example is None and es == [e for u, e, v in rows]:
                example = dict(permutation=perm, **defect_record(Ns, es, gs, m, c))
                need(set(support(Ns)) <= S, 'no new primes in primitive ratio lift')
        out['permutations'][name] = dict(
            rows=rows,
            total=total,
            integral=integral,
            proper_integral=proper_integral,
            normalized_cycles=sorted(norms),
            example=example,
        )
        print(
            name,
            'permutations',
            total,
            'integral',
            integral,
            'proper integral',
            proper_integral,
            'normalized cycles',
            sorted(norms),
            flush=True,
        )

    # Rational unit rows and offset clearing do not pass the integer-row premise.
    Ns = [65, 121, 205, 331]
    es = [1, 1, 1, 4]
    raw = [2 ** es[i] * Ns[(i + 1) % 4] - 3 * Ns[i] for i in range(4)]
    gs = [gcd(Ns[i], Ns[(i + 1) % 4]) for i in range(4)]
    need(raw == [47] * 4 and gs == [1] * 4, 'rational/offset-47 control')
    out['R47'] = dict(
        states=Ns, word=es, raw_offsets=raw, gcds=gs, integer_unit_quotient_rows=False
    )
    (ROOT / 'defect_system.json').write_text(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
