"""A prescribed word rewrite inside the exact quotient-image graph.

The source blocks are E=(2), V_r=(1,1,(2,1)^(r-1),3), r>=1.
The target blocks are W_r=(1,2)^r,2. No target search is used.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from util.changed import carry, cycle, gauge, need
from util.quotient import attempt, oddstep

OUT = Path(__file__).resolve().parents[1] / 'output'


def source_block(r):
    return (2,) if r == 0 else (1, 1) + (2, 1) * (r - 1) + (3,)


def target_block(r):
    return (1, 2) * r + (2,)


def words(rs):
    return (
        sum((source_block(r) for r in rs), ()),
        sum((target_block(r) for r in rs), ()),
    )


def verify_case(rs, d=1):
    w, v = words(rs)
    determinant = 2 ** sum(w) - 3 ** len(w)
    if determinant <= 0:
        return None
    xs, ys = cycle(w, 3, d), cycle(v, 3, d)
    ps, qs = gauge(w, xs)
    residues, lifts = [], []
    cursor = 0
    for r in rs:
        for j in range(2 * r + 1):
            i = cursor + j
            k = 2 if j == 0 else 4 if j % 2 else 7
            ell = ps[i] * (2 if j > 0 and j % 2 == 0 else 1)
            residue = k * d * ps[i]
            need(9 * qs[i] - 7 * ell * ys[i] == residue, 'exact quotient row')
            need((7 * ell * ys[i] + residue) / (9 * ps[i]) == xs[i], 'inverse')
            residues.append(residue)
            lifts.append(ell)
        cursor += 2 * r + 1
    need(len(xs) == len(ys) and sum(w) == sum(v), 'same presented counts')
    need(
        all(
            oddstep(xs[i], 3, d) == (xs[(i + 1) % len(xs)], w[i])
            for i in range(len(xs))
        ),
        'literal source',
    )
    need(
        all(
            oddstep(ys[i], 3, d) == (ys[(i + 1) % len(ys)], v[i])
            for i in range(len(ys))
        ),
        'literal target',
    )
    if max(rs) > 0 and min(xs) > d:
        need(max(ys) <= (6 * max(xs) - 7 * d) / 7, 'whole maximum comparison')
        need(max(ys) < max(xs), 'strict maximum comparison')
    rec = dict(
        blocks=rs,
        source=w,
        target=v,
        forcing=d,
        determinant=determinant,
        source_values=xs,
        target_values=ys,
        source_conductor=xs[0].denominator,
        target_conductor=ys[0].denominator,
        source_max=max(xs),
        target_max=max(ys),
        residues=residues,
        source_p=ps,
        source_q=qs,
        target_lifts=lifts,
        source_primitive=len(set(xs)),
        target_primitive=len(set(ys)),
    )
    # The prescribed residues enter L2798 only when every congruence holds.
    windows = []
    for q_i, r_i in zip(qs, residues):
        z = 9 * q_i
        if gcd(z.denominator, 7) != 1:
            rec['graph_status'] = 'q_not_unit_after_cancellation'
            return rec
        r0 = z.numerator * pow(z.denominator, -1, 7) % 7
        if 2 * r0 >= 7:
            r0 -= 7
        t = F(r_i - r0, 7)
        if t.denominator != 1:
            rec['graph_status'] = 'prescribed_residue_not_congruent'
            return rec
        windows.append(abs(t))
    radius = int(max(windows))
    rec['radius'] = radius
    if len(set(xs)) != len(xs) or (len(set(ys)), max(ys)) >= (len(xs), max(xs)):
        rec['graph_status'] = 'presentation_or_rank_not_admissible'
        return rec
    rows, why = attempt(w, 3, d, 9, 7, radius)
    need(why == 'checked', 'graph residue domain')
    hit = next((r for r in rows if set(r['target_values']) == set(ys)), None)
    need(hit is not None, 'prescribed target actually found in quotient graph')
    rec['graph_status'] = 'accepted'
    rec['graph_certificate'] = {k: z for k, z in hit.items() if k != 'images'}
    return rec


def main():
    OUT.mkdir(exist_ok=True)
    # Exact affine conjugacy for each block over all x, verified by coefficients.
    for r in range(31):
        w, v = source_block(r), target_block(r)
        a = 2 ** sum(w)
        b = 3 ** len(w)
        need(7 * carry(v) == 9 * carry(w) - 2 * (a - b), 'all-x constant identity')
    samples = 0
    for n in range(1, 5):
        for rs in itertools.product(range(5), repeat=n):
            w, v = words(rs)
            D = 2 ** sum(w) - 3 ** len(w)
            if D <= 0 or max(rs) == 0:
                continue
            xs, ys = cycle(w), cycle(v)
            need(min(xs) > 1, 'positive source block domain')
            need(max(ys) <= (6 * max(xs) - 7) / 7, 'unbounded-formula sample')
            need(
                (D % 7 == 0) == (n % 2 == 0 and sum(rs) % 3 == 0),
                'exact seven-divisibility condition',
            )
            samples += 1
    cases = [
        verify_case((1,), 1),
        verify_case((1,), 5),
        verify_case((1, 2), 1),
        verify_case((1, 2), 233),
        verify_case((1, 0, 2), 1),
        verify_case((4, 0, 1), 1),
    ]
    need(
        cases[2]['source_conductor'] == 233 and cases[2]['target_conductor'] == 1631,
        'exact rational seven-normalizer obstruction',
    )
    need(
        cases[3]['source_conductor'] == 1 and cases[3]['target_conductor'] == 7,
        'integer changed-forcing source fails target integrality',
    )
    need(
        cases[3]['source_max'] == 4741 and cases[3]['target_max'] == F(26815, 7),
        'retained seven-normalizer maxima',
    )
    need(
        cases[3]['graph_status'] == 'prescribed_residue_not_congruent',
        'prescribed changed-forcing quotient residues are rejected',
    )
    for row in cases:
        need(row is not None, 'positive test source')
        print(
            'CASE',
            {
                k: row[k]
                for k in (
                    'blocks',
                    'forcing',
                    'determinant',
                    'source_conductor',
                    'target_conductor',
                    'source_max',
                    'target_max',
                    'graph_status',
                )
            },
            flush=True,
        )
    print('AFFINE_BLOCKS', 31, 'POSITIVE_WORD_SAMPLES', samples, flush=True)
    (OUT / 'seven_fold.json').write_text(
        json.dumps(dict(samples=samples, cases=cases), default=str, indent=2) + '\n'
    )


if __name__ == '__main__':
    main()
