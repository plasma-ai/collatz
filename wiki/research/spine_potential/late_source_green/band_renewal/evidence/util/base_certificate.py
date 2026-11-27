"""Exact rational enclosures; all 511 sources, and every infinite cycle tail."""
import json
from math import isqrt
from pathlib import Path
import sys

OUTPUT = Path(sys.argv[1])
OUTPUT.mkdir(parents=True, exist_ok=True)

SCALE = 1 << 80

def step(x):
    return (3*x+1)//2 if x & 1 else x//2

def upper_quarter(n, d):
    r = isqrt(isqrt((n * SCALE**4)//d))
    if not (r ** 4 * d <= n * SCALE ** 4 < (r + 1) ** 4 * d):
        raise AssertionError('failed: r ** 4 * d <= n * SCALE ** 4 < (r + 1) ** 4 * d')
    return r+1

out = []
for K in range(9):
    starts = range(1 << K, 1 << (K+1))
    hitting = []
    for E in starts:
        x, t = E, 0
        while x != 1:
            x = step(x)
            t += 1
            if not (t < 10000):
                raise AssertionError('failed: t < 10000')
        hitting.append(t)
    boundary = max(hitting)
    xs, os = list(starts), [0]*(1 << K)
    upper = []
    for t in range(boundary + 2):
        bound = sum(upper_quarter(3**o, 1 << t) for o in os)
        # The proposition is Base(8) <= 9/8 for q=1/4.
        if not (8 * bound <= 9 * (1 << K) * SCALE):
            raise AssertionError('failed: 8 * bound <= 9 * (1 << K) * SCALE')
        upper.append(bound / ((1 << K)*SCALE))
        for j,x in enumerate(xs):
            os[j] += x & 1
            xs[j] = step(x)
    if not (all((x in (1, 2) for x in xs))):
        raise AssertionError('failed: all((x in (1, 2) for x in xs))')
    out.append(dict(K=K,max_hit=boundary,checked_through=boundary+1,
                    max_upper=max(upper),at=upper.index(max(upper))))
# At t >= boundary all sources are in {1,2}; for each individual source,
# lambda_(t+2)^1/4=(3/4)^1/4 lambda_t^1/4, so the last two rows pay all t.
(OUTPUT / 'base_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
