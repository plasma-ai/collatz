"""Exact within-band collision diameter and expanding merge families.

Checks use integer equalities/inequalities, not floating comparison. Counts
below are only evidence for the algebraic identity proved on the linked claim pages.
"""

from fractions import Fraction
import json
import numpy as np


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def exact_window(m):
    h = max(1, m.bit_length() - 1)
    x, o = m, 0
    for _ in range(h):
        if x % 2:
            x = (3 * x + 1) // 2
            o += 1
        else:
            x //= 2
    return x, o, h


for K in range(1, 17):
    m = np.arange(1 << K, 1 << (K + 1), dtype=np.int64)
    y = m.copy()
    o = np.zeros_like(m)
    for t in range(K):
        odd = (y & 1) != 0
        y[odd] = (3 * y[odd] + 1) // 2
        y[~odd] //= 2
        o += odd
    po = 3**o
    carry = (1 << K) * y - po * m
    require(bool(np.all(carry >= po - 2**o)), 'lower carry bound')
    require(bool(np.all(carry <= 2 ** (K - o) * (po - 2**o))), 'upper carry bound')
    z, inv, counts = np.unique(y, return_inverse=True, return_counts=True)
    lo = np.full(len(z), 1 << (K + 1), dtype=np.int64)
    hi = np.zeros(len(z), dtype=np.int64)
    omin = np.full(len(z), K + 1, dtype=np.int64)
    omax = np.zeros(len(z), dtype=np.int64)
    np.minimum.at(lo, inv, m)
    np.maximum.at(hi, inv, m)
    np.minimum.at(omin, inv, o)
    np.maximum.at(omax, inv, o)
    require(bool(np.all(omin == omax)), 'same band/end point must have same odd count')
    D = (2 ** (K - omin) - 1) * (3**omin - 2**omin)
    require(bool(np.all((hi - lo) * 3**omin <= D)), 'collision diameter')
    require(bool(np.all((counts - 1) * 3**omin <= D)), 'multiplicity bound')
    merged = counts > 1
    require(not bool(np.any(merged & (omin >= K - 1))), 'top two odd classes injective')
    largest_o = int(omin[merged].max()) if merged.any() else None
    print(
        json.dumps(
            dict(
                test='complete_band_collision',
                K=K,
                source_count=len(m),
                endpoints=len(z),
                maximum_multiplicity=int(counts.max()),
                largest_merging_odd_count=largest_o,
                largest_merging_multiplier=(
                    str(Fraction(3**largest_o, 2**K)) if largest_o is not None else None
                ),
            )
        )
    )

for K in [3, 5, 7, 11, 17, 25, 41, 65, 101]:
    m1, m2 = 2 ** (K + 1) - 4, 2 ** (K + 1) - 3
    y1, o1, h1 = exact_window(m1)
    y2, o2, h2 = exact_window(m2)
    require(y1 == y2 == 2 * 3 ** (K - 2) - 1, 'expanding merge endpoint')
    require(o1 == o2 == K - 2 and h1 == h2 == K, 'expanding merge word counts')
    require((m1 + 1) % 3 and (m2 + 1) % 3, 'odd K sources have unit valuation price')
    lam = Fraction(3 ** (K - 2), 2**K)
    d4 = [lam * m1 / y1, lam * m2 / y1]
    require(
        all(Fraction(1, 2) <= d <= 1 for d in d4),
        'normalized weights stay bounded below',
    )
    print(
        json.dumps(
            dict(
                test='moving_merger_family',
                K=K,
                source1=m1,
                source2=m2,
                endpoint=y1,
                odd_count=o1,
                multiplier=str(lam),
                normalized_fourths=list(map(str, d4)),
                endpoint_over_band_top=str(Fraction(y1, 2 ** (K + 1))),
            )
        )
    )
