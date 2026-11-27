"""Exhaustive row selection at lags 1,2,3 on the closed 306-state control.

Purpose: distinguish a failure of the three advertised row windows from
a failure of the full raw triangle family at these lags. Integer arithmetic
decides every norm comparison. It is not a uniform selection theorem.
"""

from itertools import combinations
from fractions import Fraction as F
from arithmetic import cycle, v
from triangle_identities import block
from minor_windows import L2171
from fixed_divisors import fast_core, fixed_divisor
import json

w = L2171
D, S, x = cycle(w)
q = x[0].denominator
n = [int(xx * q) for xx in x]
K = len(w)
for lag in (1, 2, 3):
    shifted = n[lag:] + n[:lag]
    count = zero = success = 0
    best = None
    bestdistinct = None
    blocks = [block(w, r, lag) for r in range(K)]
    for r, s, t in combinations(range(K), 3):
        count += 1
        d = (n[s] - n[r]) * (shifted[t] - shifted[r]) - (n[t] - n[r]) * (
            shifted[s] - shifted[r]
        )
        if not d:
            zero += 1
            continue
        c = fast_core(d)
        success += c < q * q
        if best is None or c < best[0]:
            best = (c, (r, s, t), v(d, 2), v(d, 3))
        if len({blocks[r], blocks[s], blocks[t]}) == 3:
            if bestdistinct is None or c < bestdistinct[0]:
                bestdistinct = (c, (r, s, t), v(d, 2), v(d, 3))
    for b in (best, bestdistinct):
        if b is None:
            continue
        div, cut, length, evals = fixed_divisor(w, list(b[1]), [(), (0,), (lag,)])
        print(
            json.dumps(
                dict(
                    lag=lag,
                    scope="all" if b is best else "distinct blocks",
                    count=count,
                    zero=zero,
                    success=success,
                    norm=str(F(b[0], q * q)),
                    norm_approx=float(F(b[0], q * q)),
                    rows=b[1],
                    v2=b[2],
                    v3=b[3],
                    fixed_divisor=div,
                    cut=cut,
                    unfolded_length=length,
                    normalized_norm=str(F(b[0], q * q * div)),
                ),
                default=str,
            ),
            flush=True,
        )
