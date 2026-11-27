"""Exact author evidence: window."""
from util.common import require, output_folder

OUT = output_folder('window')
from util.minima import F, chain, INF, replay
from functools import lru_cache
from pathlib import Path
import json

@lru_cache(None)
def H(width, d, z):
    vals = chain(z)
    best = min(((x + 1, 'O' * j) for j, x in enumerate(vals) if x % 2), default=(INF, ''))
    if d:
        for j in range(max(0, len(vals) - 1 - width), len(vals)):
            x = vals[j]
            val, w = H(width, d - 1, 2 * x)
            if val < best[0]:
                best = (val, 'O' * j + 'E' + w)
    return best
