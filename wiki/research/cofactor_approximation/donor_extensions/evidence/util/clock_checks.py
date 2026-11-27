"""Exact counterexample tests of the proposed T'-chain statements."""

from common import require
from fractions import Fraction as F
import json


def tp(y):
    return (y + 1) // 2 if y & 1 else 3 * y // 2


def update(u, v, k, d):
    pu, pv = (u & 1, v & 1)
    if not pu and (not pv):
        d = 3 * d / 2
    elif pu and pv:
        d = (d + 1 - F(3) ** k) / 2
    elif not pu and pv:
        k -= 1
        d = (d + 1) / 2
    else:
        k += 1
        d = (3 * d - F(3) ** k) / 2
    u, v = (tp(u), tp(v))
    require(v == F(3) ** k * u + d, 'v == F(3) ** k * u + d')
    return (u, v, k, d)


found = []
for start in range(2, 1002, 2):
    for e in range(1, 9):
        u, v, k, d = (start, 3**e * start, e, F(0))
        for t in range(1, 1501):
            u, v, k, d = update(u, v, k, d)
            if u == v:
                if k and len(found) < 8:
                    found.append(dict(start=start, e=e, t=t, endpoint=u, k=k, d=str(d)))
                break
            if u <= 3 and v <= 3:
                break
    if len(found) >= 8:
        break
print('actual meetings without affine absorption', json.dumps(found))
for h in [2, 4, 6, 8, 10, 12]:
    A = 9 ** (1 << h) - 1 >> h + 3
    Y = 2 * 3 ** (h + 2) * A
    rows = []
    for e in [1, 2, 3, 4, 6, 7, 9, 10]:
        if e > h + 2:
            continue
        u, v, k, d = (Y // 3**e, Y, e, F(0))
        for t in range(1, 250001):
            u, v, k, d = update(u, v, k, d)
            if u == v:
                rows.append((e, t, 'affine' if k == 0 else 'accidental', k))
                break
            if u <= 3 and v <= 3:
                rows.append((e, t, 'opposite-cycle-phases', k))
                break
        else:
            rows.append((e, 'censored'))
    print('normalized', h, rows, flush=True)
for u in range(2, 30, 2):
    require(
        update(u, 3 * u + 1, 1, F(1))[2] == 0, 'update(u, 3 * u + 1, 1, F(1))[2] == 0'
    )
print(
    'Conditioned-driver counterexample: e=1,N0=1,t=1, probability of k avoiding 0 is 0'
)

u, v, k, d = 10, 90, 2, F(0)
for t in range(1, 21):
    u, v, k, d = update(u, v, k, d)
    require((u == v) == (t == 20), 'first synchronous meeting fixture')
require((u, v, k, d) == (3, 3, 1, F(-6)), 'nonabsorbing convergent pair')
