"""Pure-power cumulative source, with its exact original integer bank."""

from checks import require
import json
from pathlib import Path
from source import check, kernel, pair_record, reset_source
from polynomial_basis import normal, position


def run(D):
    L = 19 * D // 10 + 1
    phi = reset_source('ramp', 4, 1, L + 2 * D + 100)
    C = [1]
    for c in phi[:-1]:
        C.append(C[-1] + c)
    check(
        all((x & x - 1 == 0 for x in C)),
        'every cumulative coefficient is a power of two',
    )
    base, events, det = normal(C, L)
    rec = []
    for A, B in base:
        check(position([A, B])[0] <= D, 'normal rows fit the selected cut')
        rec.append(pair_record(list(map(int, B)) + [0] * (D + 1 - len(B)), C, D, L, 1))
    K, _ = kernel(C, D, L)
    rows = [pair_record(b, C, D, L, 1) for b in K]
    rows = sorted(
        (r for r in rows if not r['zero_image']), key=lambda r: -r['paid_margin']
    )
    first = rows[0]
    second = next(
        (
            r
            for r in rows[1:]
            if r['image'][0] * first['image'][1] != r['image'][1] * first['image'][0]
        )
    )
    return dict(
        D=D,
        L=L,
        cumulative=True,
        popov_margin=min((r['paid_margin'] for r in rec)),
        saturated_margin=second['paid_margin'],
        popov_degrees=[position(row)[0] for row in base],
    )
