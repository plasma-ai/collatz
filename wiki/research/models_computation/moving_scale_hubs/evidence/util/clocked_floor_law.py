"""Explore a short-time subset by an explicitly defined inverse-tree law.

All sampling probabilities are rational functions of the existing certified
rows. No forward random-word law or empirical transfer is assumed.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction

from util.deep_checks import certificate_rows
from util.short_floor import floor149
from util.single_height import CV


def probabilities():
    rows = certificate_rows(5)
    weights = {e: floor149.derive_weight(e, 21, 32) for e in range(1, 55)}
    out = {}
    for m, row in rows.items():
        terms = [
            (e, r, weights[e] * min(CV[r + 81 * j] for j in range(3))) for e, r in row
        ]
        denom = sum((v for _, _, v in terms))
        if not denom >= CV[m]:
            raise ValueError('denom >= CV[m]')
        out[m] = [(e, r, v / denom) for e, r, v in terms]
    return out


def run_checks():
    rows = probabilities()
    means = []
    for m, row in rows.items():
        et = sum(
            (
                float(p) * (Fraction(1, 32) if e == 1 else e - math.log2(3))
                for e, r, p in row
            )
        )
        ee = sum((float(p) * e for e, r, p in row))
        means.append((ee / et, m, ee, et))
    means.sort(reverse=True)
    tests = []
    for lam in [2, 2.5, 3, 3.5, 4, 4.5, 5, 5.25]:
        for delta in [1 / 256, 1 / 64, 1 / 16]:
            vals = []
            for m, row in rows.items():
                val = sum(
                    (
                        float(p)
                        * 2
                        ** (
                            delta * (e - lam * (1 / 32 if e == 1 else e - math.log2(3)))
                        )
                        for e, r, p in row
                    )
                )
                vals.append((val, m))
            tests.append(dict(lam=lam, delta=delta, maximum=max(vals)))
    result = dict(worst_mean=means[:10], best_mean=means[-5:], exponential_tests=tests)
    print(json.dumps(result))
