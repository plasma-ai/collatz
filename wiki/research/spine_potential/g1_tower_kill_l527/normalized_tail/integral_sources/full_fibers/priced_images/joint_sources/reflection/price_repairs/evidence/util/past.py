"""Bounded local Smith test of the backward contact image, no HNF transform."""

from __future__ import annotations

import json
from math import gcd

from .checks import require
from .local_content import minors_valuation
from .prefix import prefix
from .width import e


def run(i, b):
    S, T, E, d = prefix(i)
    K = d - 1
    rows = []
    for n in range(1, b + 1):
        power = e(b - n)
        row = [0] * (2 * b + 1)
        row[b + n] = 2 * 3**power
        for j in range(n, b + 1):
            ej = e(j - n)
            row[j] = 2**ej * 3 ** (power - ej)
        common = gcd(*row)
        rows.append([x // common for x in row])
    weights = [(1 << d * j) * 3 ** (K * (b - j)) for j in range(b + 1)]
    U = [3**S * x for x in weights] + [0] * b
    V = [E * x for x in weights] + [(1 << T - d) * x for x in weights[1:]]
    cap = S + K * b + e(b) + 100
    base = minors_valuation(rows, cap)
    vu = minors_valuation(rows + [U], cap) - base
    vv = minors_valuation(rows + [V], cap) - base
    det = minors_valuation(rows + [U, V], cap) - base
    require('past: det >= S + K * b', det >= S + K * b)
    print(
        json.dumps(
            dict(
                i=i,
                b=b,
                base=base,
                vu=vu,
                vv=vv,
                vdet=det,
                expected_det=S + K * b,
                common=min(vu, vv),
                primitive=det - 2 * min(vu, vv),
            )
        ),
        flush=True,
    )
