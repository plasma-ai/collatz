"""Exact local affine secant bound beyond the word's fixed-point scale."""

from __future__ import annotations

from fractions import Fraction as Q

from .common import need
from .return_data import data


def run():
    results = []
    for tag, seed, n in [
        ('collatz', 2**61 - 1, 260),
        ('collatz', 837799, 220),
        ('quinary', 7, 200),
        ('signed', 17, 80),
    ]:
        D = data(tag, seed, n)
        p = D['p']
        count = nonzero = 0
        worst = Q(0)
        for a in range(n - 13):
            for gap in range(1, 13):
                b = a + gap
                z = D['vals'][a]
                pp = p ** (D['O'][b] - D['O'][a])
                den = 2**gap - pp
                EE = 2**gap * D['vals'][b] - pp * z
                need(
                    den != 0 and abs(EE) < p**gap,
                    'source_secants: den != 0 and abs(EE) < p ** gap',
                )
                if z <= 2 * p**gap:
                    continue
                delta = z - D['vals'][b]
                need(delta, 'source_secants: delta')
                alpha = Q(D['P'][a], 2**a)
                beta = Q(D['P'][b], 2**b)
                C = Q(z) / alpha
                h = (alpha - beta) / delta
                error = h * C - 1
                need(
                    error == Q(EE, den * z - EE),
                    'source_secants: error == Q(EE, den * z - EE)',
                )
                bound = Q(2 * p**gap, z)
                need(abs(error) <= bound, 'source_secants: abs(error) <= bound')
                worst = max(worst, abs(error) / bound)
                count += 1
                nonzero += bool(EE)
        results.append(
            dict(
                map=tag,
                seed=str(seed),
                pairs=count,
                nonzero_deposit_pairs=nonzero,
                max_fraction=float(worst),
            )
        )
    need(
        results[0]['nonzero_deposit_pairs'] > 0,
        "source_secants: results[0]['nonzero_deposit_pairs'] > 0",
    )
    return results
