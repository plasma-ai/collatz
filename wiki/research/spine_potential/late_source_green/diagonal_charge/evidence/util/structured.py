"""Try to break the new uniform band budget with joint binary/ternary atoms.

For m=2^k 3^r-1 the initial v3 and first k odd steps are exact.
The claimed scale is 2^(-3K/4), K=floor(log2 m). Only a lower bound
from a single source is compared with that scale, not a whole-band norm.
Every reported complete value includes the exact geometric cycle formula.
"""
from math import log2
import json
from progression import window, walk, v3

def one(k, r):
    x = (1 << k) * 3 ** r - 1
    if x < 1:
        return None
    if not v3(x + 1) == r:
        raise AssertionError('Failed obligation: v3(x + 1) == r')
    if k:
        if not walk(x, k)[:2] == (3 ** (k + r) - 1, k):
            raise AssertionError('Failed obligation: walk(x, k)[:2] == (3 ** (k + r) - 1, k)')
    K = x.bit_length() - 1
    w = 2.0 ** (1.4 * r - 1.75 * log2(x + 1))
    y = x
    total = 0.0
    peak = w
    for g in range(1000):
        if y in (1, 2):
            total += w * (1 + (1.5 if y == 1 else 0.5) ** 0.35) / (1 - 0.75 ** 0.35)
            return dict(k=k, r=r, K=K, source=str(x), complete=True, g=g, band_scale_ratio=total * 2.0 ** (0.75 * K), largest_term_scale_ratio=peak * 2.0 ** (0.75 * K))
        total += w
        y, h, o = window(y)
        w *= 2.0 ** (0.35 * (o * log2(3) - h))
        peak = max(peak, w)
    raise RuntimeError(('unpaid original-source future', x, y, 1000))
if __name__ == '__main__':
    rows = [one(k, r) for k in (0, 1, 2, 4, 8, 16, 32, 64) for r in (1, 2, 4, 8, 16, 32, 64, 80)]
    rows = [r for r in rows if r is not None]
    if len(rows) != 64 or not all(row['complete'] for row in rows):
        raise AssertionError('All 64 specified original sources must have complete futures.')
    print(json.dumps(dict(test='joint_spike_diagonal', rows=rows)), flush=True)
