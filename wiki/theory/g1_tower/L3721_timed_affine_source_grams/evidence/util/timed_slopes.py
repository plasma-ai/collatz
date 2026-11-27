"""Attack the timed three-sum lemma using slope labels alone.

The slopes are A_t=2^(L-t)*product_(j<t) b_j, with positive odd b_j.
No affine toll coordinate is used to distinguish triples here.
"""

from itertools import product
import json
from pathlib import Path
import time


from checks import require


def test(branches):
    L, p = len(branches), 1
    slopes = []
    for t in range(L + 1):
        slopes.append((1 << (L - t)) * p)
        if t < L:
            p *= branches[t]
    buckets = {}
    for i in range(L + 1):
        for j in range(i, L + 1):
            for k in range(j, L + 1):
                key = (i + j + k, slopes[i] + slopes[j] + slopes[k])
                triple = (i, j, k)
                if key in buckets:
                    require(
                        False,
                        f'timed three-sum collision: {branches}, {buckets[key]}, {triple}',
                    )
                buckets[key] = triple
