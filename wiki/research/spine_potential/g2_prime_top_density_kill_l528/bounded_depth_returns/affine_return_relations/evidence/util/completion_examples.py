"""Exact completion obstructions and periodic alternatives."""

from __future__ import annotations

import json
import random
from pathlib import Path

from . import adaptive
from .guards import require
from .window_lattices import exact_small_lift, periodic_bank

HERE = Path(__file__).resolve().parent.parent / 'output'


def lfsr(r, N):
    for mask in range(1, 1 << r, 2):
        state = 1
        seen = set()
        period = []
        while state not in seen:
            seen.add(state)
            period.append(state & 1)
            nxt = (state & mask).bit_count() % 2
            state = state >> 1 | nxt << r - 1
        if len(period) == (1 << r) - 1 and state == 1:
            return ([period[i % len(period)] for i in range(N)], mask, period)
    raise AssertionError(r)


def sources():
    for m in (12, 20, 32, 48):
        n = 2 * m
        T = n + 12
        for r in (5, 7, 9):
            bits, mask, period = lfsr(r, T + m)
            rng = random.Random(415400 + 100 * m + r)
            for i in range(n + m, T + m):
                bits[i] = rng.randrange(2)
            yield dict(
                source='lfsr_tail_change',
                order=r,
                mask=mask,
                certified_period=len(period),
                m=m,
                n=n,
                T=T,
                word=bits,
            )
    for m in (7, 13, 24, 40):
        n = 2 * m
        T = 3 * m + 12
        rng = random.Random(415500 + m)
        period = [rng.randrange(2) for _ in range(m)]
        bits = [period[i % m] for i in range(T)]
        bits += [rng.randrange(2) for _ in range(m)]
        yield dict(
            source='periodic_prefix_random_target',
            period=period,
            m=m,
            n=n,
            T=T,
            word=bits,
        )
    for r in (3, 4, 5):
        m = (1 << r) - 1
        n = 2 * m
        T = 3 * m + 12
        bits, mask, period = lfsr(r, T)
        bits += [1] + [0] * (m - 1)
        q = (m + 1) // 4
        rows = [[period[(i + j) % m] for j in range(m)] for i in range(m)]
        require(
            all(
                (
                    sum((x * y for x, y in zip(rows[i], rows[j]))) == q * (1 + (i == j))
                    for i in range(m)
                    for j in range(m)
                )
            ),
            'Exact obligation: all((sum((x * y for x, y in zip(rows[i], rows[j]))) == q * (1 + (i == j)) for i in range(m) for j in range(m)))',
        )
        coefficients = [-row[0] for row in rows]
        require(
            all(
                (
                    sum((c * row[j] for c, row in zip(coefficients, rows)))
                    + q * (j == 0)
                    == -q
                    for j in range(m)
                )
            ),
            'Exact obligation: all((sum((c * row[j] for c, row in zip(coefficients, rows))) + q * (j == 0) == -q for j in range(m)))',
        )
        yield dict(
            source='maximal_lfsr_period_unit_target',
            order=r,
            period=period,
            mask=mask,
            predicted_multiplier=q,
            explicit_weights=coefficients,
            m=m,
            n=n,
            T=T,
            word=bits,
        )


def run():
    adaptive.small_lift = exact_small_lift
    results = []
    for source in sources():
        r = adaptive.analyze(
            source['word'], source['m'], source['n'], source['T'], allow_multiplier=True
        )
        r.update({k: v for k, v in source.items() if k not in r})
        r['periodic_bank'] = periodic_bank(source['word'])
        if 'predicted_multiplier' in r:
            require(
                r['target_multiplier'] == r['predicted_multiplier'],
                "Exact obligation: r['target_multiplier'] == r['predicted_multiplier']",
            )
        if r['source'] == 'lfsr_tail_change' and r['m'] == 48 and r['order'] == 5:
            require(
                r['rank'] == 31 and r['status'] == 'outside_rational_span',
                'the stated rank-31 rational-span failure persists',
            )
            bits = r['word']
            require(
                all(bits[i + 6] == bits[i + 37] for i in range(97)),
                'all earlier windows have equal coordinates 6 and 37',
            )
            require(
                bits[108 + 6] != bits[108 + 37],
                'the target violates the earlier coordinate equality',
            )
        if r['source'] == 'periodic_prefix_random_target' and r['m'] == 40:
            require(
                r['target_multiplier'] == 25348295264,
                'the specified period-40 target has the stated least multiplier',
            )
        results.append(r)
        print(
            r['source'],
            'm',
            r['m'],
            'r',
            r.get('order'),
            r['status'],
            'rank',
            r['rank'],
            'c',
            r.get('target_multiplier'),
            'c_bits',
            r.get('target_multiplier', 0).bit_length(),
            'weight_bits',
            r.get('max_weight', 0).bit_length(),
            'surplus',
            round(r.get('surplus', 0), 3),
            'periodic',
            round(r['periodic_bank']['surplus'], 3),
            flush=True,
        )
    (HERE / 'completion_examples_results.json').write_text(
        json.dumps(results, indent=2) + '\n'
    )
