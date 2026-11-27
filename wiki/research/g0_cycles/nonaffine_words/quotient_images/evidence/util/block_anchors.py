"""Exact first tests of terminality and source-block anchoring.

Run from the repository root. This is exploratory evidence, not ordinary
source coverage. Imports are retained corpus code; no target enters anchors().
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from util.changed import cycle, gauge, need
from util.quotient import attempt, embed, oddstep
from util.windows import census, first_radius, optimal_error

OUT = Path(__file__).resolve().parents[1] / 'output'


def concise(row):
    return {k: v for k, v in row.items() if k != 'images'}


def boundaries(w):
    return tuple(i for i in range(len(w)) if w[i - 1] >= 2)


def anchors(w, m, d, radius, block_only=False):
    xs = cycle(w, m, d)
    bs = boundaries(w)
    scales = sorted({F(xs[i], xs[j]) / 2**t for i in bs for j in bs for t in range(17)})
    found = []
    for alpha in scales:
        p, q = alpha.numerator, alpha.denominator
        if q == 1:
            p, q = 3 * p, 3
        need(p % 2 == 1 and p > 0, 'admissible odd anchor numerator')
        rows, why = attempt(w, m, d, p, q, radius)
        if why != 'checked':
            continue
        for row in rows:
            if len(row['target']) < 2:
                continue
            if block_only:
                choices = [
                    set(row['images'][i]) if i in bs else set() for i in range(len(w))
                ]
                if embed(choices, row['target_values']) is None:
                    continue
            found.append(row)
    return dict(scales=len(scales), hits=found)


def main():
    OUT.mkdir(exist_ok=True)
    report = {}
    for d, w in ((17, (2, 5)), (5, (1, 2, 2))):
        xs = cycle(w, 3, d)
        bounds, targets = census(len(w), 3, d)
        nonconstant = [(u, ys) for u, ys in targets if len(u) > 1]
        least = min(nonconstant, key=lambda z: (len(z[0]), max(z[1])))
        need(
            set(least[1]) == set(xs), 'terminal source globally least in original rank'
        )
        need(sum(e >= 2 for e in w) == 2, 'terminal source is not a circuit')
        report[f'terminal_{d}'] = dict(
            source=w,
            values=xs,
            bounds=bounds,
            complete_census=[dict(word=u, values=ys) for u, ys in targets],
        )
        print('TERMINAL', d, report[f'terminal_{d}'], flush=True)

    w = (1, 1, 2, 2, 1, 3)
    xs = cycle(w, 3, 295)
    pp, qs = gauge(w, xs)
    bs = boundaries(w)
    bqs = tuple(qs[i] for i in bs)
    report['block_restriction'] = []
    for u in ((1, 1, 3), (1, 2, 2)):
        ys = cycle(u, 3, 295)
        radius = first_radius(bqs, ys)
        opt = optimal_error(bqs, ys, radius)
        opt['source_indices'] = tuple(bs[i] for i in opt['indices'])
        rec = dict(target=u, values=ys, least_radius=radius, optimum=opt)
        expected = (354, F(23699, 67)) if u == (1, 1, 3) else (258, F(17297, 67))
        need(radius == expected[0], 'exact boundary-only least radius')
        need(opt['error'] == expected[1], 'exact boundary-only global minimax error')
        report['block_restriction'].append(rec)
        print('BLOCK_ONLY', rec, flush=True)

    # Source-only first test: all raw block-minimum ratios, plus binary shrinking.
    # The targets are discovered by the literal image graph, not supplied.
    for r in (11, 16, 32):
        rec = anchors(w, 3, 295, r)
        report[f'source_anchors_R{r}'] = rec
        print(
            'ANCHORS', r, 'scales', rec['scales'], 'hits', len(rec['hits']), flush=True
        )
        need(rec['scales'] == 119 and not rec['hits'], 'complete stated anchor failure')
        if rec['hits']:
            print('ANCHOR_WITNESS', concise(rec['hits'][0]), flush=True)
            break

    # Close the binary tail at R<=32 using the complete lower-rank target census.
    bounds, all_targets = census(6, 3, 295)
    eligible = [
        (u, yy)
        for u, yy in all_targets
        if len(u) > 1 and (len(u), max(yy)) < (6, max(xs))
    ]
    need(len(eligible) == 3, 'all nonconstant lower-rank targets')
    amin = min(min(yy) for _, yy in eligible)
    amax = max(F(xs[i], xs[j]) for i in bs for j in bs)
    tail_upper = amax * max(qs) / 8 + F(65, 2)
    need(tail_upper < amin, 'every t>=3 anchor image lies below every eligible target')
    report['anchor_tail'] = dict(
        max_ratio=amax,
        upper=tail_upper,
        min_eligible=amin,
        t_at_least=3,
        radius_at_most=32,
    )
    print('ANCHOR_TAIL', report['anchor_tail'], flush=True)

    # Repair the anchor rule by a source-only adaptive radius; this retains all
    # phases, but can establish existence only on the given instance.
    for r in (64, 128, 256):
        rec = anchors(w, 3, 295, r)
        report[f'adaptive_anchors_R{r}'] = rec
        print('ADAPTIVE_ANCHORS', r, 'hits', len(rec['hits']), flush=True)
        if r == 64:
            need(not rec['hits'], 'declared radius-64 failure')
        if r == 128:
            need(len(rec['hits']) == 2, 'declared radius-128 repair')
        if rec['hits']:
            print('ADAPTIVE_WITNESS', concise(rec['hits'][0]), flush=True)
            break
    need(bool(rec['hits']), 'adaptive anchor repair closes the retained instance')

    # A singleton block set cannot embed a period-two output, at any scale/radius.
    control = (1, 1, 5)
    need(len(boundaries(control)) == 1, '5x+1 through 13 has one block')
    need(
        embed([{F(1), F(3)}, set(), set()], (F(1), F(3))) is None,
        'distinct source indices required for a two-cycle',
    )
    # Repair: use blocks only to choose scales, retaining all original phases.
    for w, m, d in (
        ((1, 1, 5), 5, 1),
        ((1, 3, 3), 5, 1),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1),
    ):
        rec = anchors(w, m, d, 0)
        report[f'anchor_control_{m}_{d}_{w}'] = rec
        print(
            'CONTROL',
            m,
            d,
            w,
            'scales',
            rec['scales'],
            'hits',
            len(rec['hits']),
            flush=True,
        )
    # Retain the full-cancellation rational certificate as a separate control.
    rows, why = attempt((1,) * 12 + (2, 3, 7), 3, 1, 186793, 8388608, 1)
    need(
        why == 'checked' and any(r['target_values'] == (F(1, 13),) for r in rows),
        'prime-186793 conductor cancellation survives',
    )
    report['prime_control'] = rows
    # The weak ordinary block-closure claim has a universal trivial solution.
    # Test its literal row and inverse on integral source coordinates; forcing
    # and sign are separate checks, not consequences of this algebraic identity.
    for w, m, d in (
        ((2,), 3, 1),
        ((1, 2), 3, 1),
        ((1, 2), 3, -1),
        ((1, 1, 5), 5, 1),
        ((1, 1, 2, 2, 1, 3), 3, 295),
    ):
        vals = cycle(w, m, d)
        powers, coords = gauge(w, vals)
        q = 2
        while q <= 2 * max(map(abs, coords)):
            q *= 2
        for x, power, coord in zip(vals, powers, coords):
            need(coord.denominator == 1, 'integer coordinate')
            residue = coord - q
            need((coord - residue) / q == 1, 'radius-one row yields one')
            need((q + residue) / power == x, 'trivial row inverse')
        print(
            'TRIVIAL_CLOSURE',
            m,
            d,
            'source_sign',
            int(vals[0] > 0),
            'one_is_fixed',
            oddstep(F(1), m, d)[0] == 1,
            flush=True,
        )
    (OUT / 'attack_tests.json').write_text(
        json.dumps(report, default=str, indent=2) + '\n'
    )


if __name__ == '__main__':
    main()
