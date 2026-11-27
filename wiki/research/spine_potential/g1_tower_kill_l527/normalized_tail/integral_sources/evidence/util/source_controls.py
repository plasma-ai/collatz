"""Actual-integer and cyclic controls for the paid source construction."""

from checks import require
import json
from math import log2
from pathlib import Path
from source import check, kernel, orbit_source, pair_record, run, source_rule, v2


def actual(seed, D):
    d = v2(seed + 1)
    M = (seed + 1) // 2**d
    L = 19 * D // 10 + 1
    c = orbit_source(seed, L + 2 * D + 150 + d)[d:]
    source_rule(c)
    B, _ = kernel(c, D, L)
    out = []
    for row in B:
        r = pair_record(row, c, D, L, d)
        if r['zero_image']:
            continue
        a, b = r['image']
        value = a * M + b
        check(v2(value) >= r['V'], 'actual integer meets guaranteed source precision')
        if value:
            check(
                abs(value) * int(r['gcd']) <= max(1, M) * int(r['raw_cost']),
                'one-integer ceiling',
            )
        out.append(dict(root=value == 0, margin=r['paid_margin']))
    return dict(
        seed=seed,
        bank=M,
        D=D,
        L=L,
        source_rank=len(B),
        root_rows=sum((r['root'] for r in out)),
        nonzero_rows=sum((not r['root'] for r in out)),
        best_nonzero_margin=max(
            (r['margin'] for r in out if not r['root']), default=None
        ),
    )


def cycles():
    for multiplier, depth, gap, toll, bank in [
        (3, 1, 1, 1, 1),
        (3, 2, 1, -1, 1),
        (5, 3, 4, 1, 5),
    ]:
        from fractions import Fraction as F

        x = F(2, multiplier)
        value = toll * (2**gap - 1) / (1 - 2**gap * x**depth)
        check(value == -(multiplier**depth) * bank, 'exact admissible cyclic bank')
    D, L = (12, 24)
    c = [2**i for i in range(L + 2 * D + 100)]
    B, _ = kernel(c, D, L)
    for row in B:
        r = pair_record(row, c, D, L, 1)
        check(r['zero_image'] or sum(r['image']) == 0, 'cyclic root retained')
    return True
