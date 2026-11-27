"""Exact first tests of admissible H1 ramps with non-sublinear support gaps."""

from __future__ import annotations

import math


def run():
    out = []
    for num, den in [(3, 2), (8, 5)]:
        depths = [2]
        for j in range(20):
            depths.append((num * depths[-1] + den - 1) // den)
        S = A = 0
        rows = []
        for j, d in enumerate(depths[:-1]):
            T = S + j + d
            leading = 3**S
            if j:
                if not math.gcd(leading, A) == 1:
                    raise AssertionError('exact mathematical obligation failed')
            pd_lower = (3 * depths[j + 1] - 2 + 4) // 5
            if j in (4, 8, 12, 16, 19):
                rows.append(
                    {
                        'j': j,
                        'S': S,
                        'd': d,
                        'T': T,
                        'pd_depth_lower': pd_lower,
                        'gap_ratio': d / S,
                        'raw_primitive_bound_bits': T - math.log2(leading + A),
                        'anchor_discount': 3 * d - 2 * (S + j),
                    }
                )
            A = 3**d * A + 2 ** (S + d + j)
            S += d
        out.append({'ratio': [num, den], 'rows': rows})
    return out
