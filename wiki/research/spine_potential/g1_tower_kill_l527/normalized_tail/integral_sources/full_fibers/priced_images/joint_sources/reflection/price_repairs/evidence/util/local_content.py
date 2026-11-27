"""3-local content of the complete integral coefficient kernel's pullback.

For full row rank C, v3(gcd maximal minors of [C;ell]))-v3(Delta(C))
is the exact valuation of ell(ker_Z C). Uses local Smith elimination.
"""

from __future__ import annotations

import json

from .checks import require
from .width import e, matrix

TERNARY_POWERS = [(1, 3)]


def valuation(x):
    """Compute v3 exactly, reusing the same powers for every matrix entry."""
    if not x:
        return 10**9
    if x % 3:
        return 0
    ans = 0
    while TERNARY_POWERS[-1][0] < x.bit_length():
        exponent, power = TERNARY_POWERS[-1]
        TERNARY_POWERS.append((2 * exponent, power * power))
    for exponent, power in reversed(TERNARY_POWERS):
        if x % power == 0:
            ans += exponent
            x //= power
    return ans


def minors_valuation(rows, precision):
    modulus = 3**precision
    M = [[x % modulus for x in row] for row in rows]
    n, m = (len(M), len(M[0]))
    total = 0
    for k in range(n):
        best = (precision, None, None)
        for i in range(k, n):
            for j in range(k, m):
                v = valuation(M[i][j])
                if v < best[0]:
                    best = (v, i, j)
                    if v == 0:
                        break
            if best[0] == 0:
                break
        v, i, j = best
        require('local_content: i is not None', i is not None)
        M[k], M[i] = (M[i], M[k])
        for row in M:
            row[k], row[j] = (row[j], row[k])
        scale = 3**v
        inverse = pow(M[k][k] // scale, -1, modulus // scale)
        pivot = M[k]
        for i in range(k + 1, n):
            if M[i][k]:
                factor = M[i][k] // scale * inverse % (modulus // scale)
                for j in range(k + 1, m):
                    M[i][j] = (M[i][j] - factor * pivot[j]) % modulus
                M[i][k] = 0
        total += v
    return total


def run(anchor, h, r):
    N = h + r
    rows, _, totalE = matrix(h, r, 0, 0)
    S = T = E = 0
    for j in range(anchor):
        dj = 6 + j + j.bit_count() % 2
        E = 3**dj * E + (1 << T)
        S += dj
        T += 1 + 7 + j + (j + 1).bit_count() % 2
    d = 6 + anchor + anchor.bit_count() % 2
    weights = [(1 << d * j) * 3 ** ((d - 1) * (N - j)) for j in range(N + 1)]
    U = [3**S * x for x in weights] + [0] * (N + 1)
    V = [E * x for x in weights] + [(1 << T - d) * x for x in weights]
    precision = 2 * (S + (d - 1) * N + e(h) + 100)
    base = minors_valuation(rows, precision)
    vu = minors_valuation(rows + [U], precision) - base
    vv = minors_valuation(rows + [V], precision) - base
    G = (d - 1) * h - e(h)
    print(
        json.dumps(
            dict(
                anchor=anchor,
                h=h,
                r=r,
                base=base,
                G=G,
                vu=vu,
                vv=vv,
                extra=min(vu, vv) - G,
            )
        ),
        flush=True,
    )
