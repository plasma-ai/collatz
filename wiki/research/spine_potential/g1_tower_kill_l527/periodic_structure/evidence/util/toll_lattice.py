"""Bounded exact residue/second-moment test of the general-toll heuristic.

Randomness, where mentioned, is ONLY a uniformly sampled toll vector from
the specified finite box. No probability is assigned to a deterministic
infinite family of Collatz-type cycles.
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path

from checks import check

OUT = Path(__file__).resolve().parent.parent / 'output'


def solve(Qs, Ks, Cs):
    P = 1
    N = 0
    S = 0
    for Q, K, C in zip(Qs, Ks, Cs):
        S = Q * S + (1 << N) * C
        P *= Q
        N += K
    D = (1 << N) - P
    check(D > 0, 'D > 0')
    if S % D:
        return (S, D, None)
    m = S // D
    source = m
    banks = []
    for Q, K, C in zip(Qs, Ks, Cs):
        check(gcd(m, 6) == 1 and m > 0, 'gcd(m, 6) == 1 and m > 0')
        banks.append(m)
        value = Q * m + C
        check(
            value % (1 << K) == 0 and (value >> K) % 2,
            'value % (1 << K) == 0 and (value >> K) % 2',
        )
        m = value >> K
    check(m == source, 'm == source')
    return (S, D, banks)


cases = [
    ((3,), (2,)),
    ((9,), (4,)),
    ((27,), (5,)),
    ((3, 3), (2, 2)),
    ((9, 9), (3, 4)),
    ((3, 9), (2, 3)),
    ((3, 3, 3), (2, 2, 2)),
    ((9, 9, 9), (3, 3, 4)),
    ((3, 9, 27), (2, 3, 5)),
]
rows = []
for Qs, Ks in cases:
    for B in (1, 11, 47):
        values = [c for c in range(1, B + 1) if gcd(c, 6) == 1]
        bins = Counter()
        hits = 0
        primitive_hits = 0
        floor_possible = 0
        sample = []
        for Cs in product(values, repeat=len(Qs)):
            S, D, banks = solve(Qs, Ks, Cs)
            bins[S % D] += 1
            floor_possible += S >= D
            if banks:
                hits += 1
                primitive = not (
                    len(set(Qs)) == len(set(Ks)) == len(set(Cs)) == 1 and len(Qs) > 1
                )
                primitive_hits += primitive
                if len(sample) < 2:
                    sample.append(dict(tolls=Cs, banks=banks))
        total = len(values) ** len(Qs)
        collisions = sum(n * (n - 1) for n in bins.values())
        row = dict(
            Qs=Qs,
            Ks=Ks,
            B=B,
            delta=D,
            total=total,
            hits=hits,
            primitive_hits=primitive_hits,
            model_total_over_delta=str(Fraction(total, D)),
            positive_source_candidates=floor_possible,
            exact_residue_collision_probability=str(
                Fraction(collisions, total * (total - 1))
            )
            if total > 1
            else None,
            uniform_residue_collision_probability=str(Fraction(1, D)),
            samples=sample,
        )
        rows.append(row)
(OUT / 'toll_lattice.json').write_text(json.dumps(rows, indent=2) + '\n')
print(
    json.dumps(
        {
            'cases': len(rows),
            'unit_box': [r for r in rows if r['B'] == 1],
            'largest_box': [r for r in rows if r['B'] == 47],
        }
    ),
    flush=True,
)
