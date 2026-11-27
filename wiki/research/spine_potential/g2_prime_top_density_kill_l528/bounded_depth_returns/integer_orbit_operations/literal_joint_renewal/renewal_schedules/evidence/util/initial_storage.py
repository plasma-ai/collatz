"""The single-ray storage envelope also needs source debt beyond entry credit."""

from __future__ import annotations

import math
from fractions import Fraction as F

from renewal_support import lit
from potential_initial import initial


def run():
    n = 31
    first = initial(n)
    lit.need(
        first['first'] == 8 and first['R'] == F(65, 512), 'actual first literal pair'
    )
    hs, D = lit.complete_history(n)
    t = 12
    z = hs[t]
    lit.need(
        z['x'] == 155 and D[t] == 6 and lit.order(z['x'] + 1, 2) == 2,
        'later bounded-depth full-pd cut',
    )
    lit.need(next(r['t'] for r in hs if r['x'] < n) == 56, 'unchanged original floor')
    candidates = []
    for a in range(1, 14):
        for b in range(-13, 14):
            if math.gcd(a, b) != 1:
                continue
            A, B = 3 ** z['s'] * a, 2**t * b + a * z['C']
            g = math.gcd(A, B)
            A, B = A // g, B // g
            E = A * n + B
            if E == 0:
                continue
            Q = F(2 ** lit.order(E, 2), A + abs(B))
            N = F(max(a, abs(b)), Q)
            candidates.append(dict(local=(a, b), ray=(A, B), Q=Q, N=N, g=g))
    winner = min(candidates, key=lambda r: r['N'])
    lit.need(
        winner['local'] == (5, -7) and winner['N'] == F(225491, 524288),
        'exact global first-price winner',
    )
    lit.need(F(14, n) > winner['N'], 'outside local box cannot improve by Q<=n')
    B0 = first['R'] ** 2 / hs[8]['x']
    ratio = winner['N'] ** 4 / (B0 * z['x'])
    lit.need(ratio > 1, 'entry budget fails even for one arbitrary primitive row')
    return dict(
        n=n,
        start=8,
        t=t,
        X=z['x'],
        B0=B0,
        first=first,
        candidates=len(candidates),
        winner=winner,
        ratio=ratio,
        floor_exit=56,
    )
