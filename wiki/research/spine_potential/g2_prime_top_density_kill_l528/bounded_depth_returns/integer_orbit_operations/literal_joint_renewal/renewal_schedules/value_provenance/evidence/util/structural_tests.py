"""Check the repaired density enumeration and the bounded-depth tape control.

The tape's finite realizers are different ordinary integers. No infinite
ordinary orbit or full-future pd certificate is asserted for a finite prefix.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd, isqrt

import value_tests as ex


def density_test(Y, M):
    enumerated = set()
    types = 0
    for K in range(1, M + 1):
        if K % 2 == 0 or K % 3 == 0:
            continue
        H = M // K
        for a in range(1, H + 1):
            for S in ex.census.smooth(9 * M * Y // 4, 3):
                if 4 * S * K < 3 * a * Y or 4 * S * K > 9 * a * Y:
                    continue
                types += 1
                lo = max(Y, -(-(S * K - H) // a))
                hi = min(2 * Y, (S * K + H) // a)
                for X in range(lo, hi + 1):
                    b = S * K - a * X
                    if gcd(a, b) == 1:
                        if not max(a, abs(b)) * ex.census.nonS(a * X + b, 3) <= M:
                            raise ArithmeticError(
                                'max(a, abs(b)) * ex.census.nonS(a * X + b, 3) <= M'
                            )
                        enumerated.add(X)
    via_census = {
        X
        for X in range(Y, 2 * Y + 1)
        if any((z['m'] <= M for z in ex.census.census(X)))
    }
    if not enumerated == via_census:
        raise ArithmeticError('enumerated == via_census')
    return dict(Y=Y, M=M, count=len(enumerated), types=types)


def mechanical(blocks):
    ds = [isqrt(2 * (k + 1) ** 2) - isqrt(2 * k * k) - 1 for k in range(blocks)]
    if not set(ds) <= {0, 1}:
        raise ArithmeticError('set(ds) <= {0, 1}')
    word = '110' * 3 + ''.join(('110' if d == 0 else '101' for d in ds))
    P, H, C = ex.word_map(word)
    n = -C * pow(P, -1, H) % H
    if not n > 0:
        raise ArithmeticError('n > 0')
    hs = ex.census.orbit(n, 3, len(word))
    if not len(hs) == len(word) + 1:
        raise ArithmeticError('len(hs) == len(word) + 1')
    if not ''.join((str(z[1] % 2) for z in hs[:-1])) == word:
        raise ArithmeticError("''.join((str(z[1] % 2) for z in hs[:-1])) == word")
    if not min((z[1] for z in hs)) >= n:
        raise ArithmeticError('min((z[1] for z in hs)) >= n')
    if not all((3**s >= 2**t for t, X, s, C in hs)):
        raise ArithmeticError('all((3 ** s >= 2 ** t for t, X, s, C in hs))')
    s = sum((int(e) for e in word))
    if not 3 * s == 2 * len(word):
        raise ArithmeticError('3 * s == 2 * len(word)')
    maxruns = max((len(v) for v in word.split('0')))
    if not maxruns <= 3:
        raise ArithmeticError('maxruns <= 3')
    periodic = []
    for b in range(1, 13):
        top = 0
        for t in range(len(word) - b + 1):
            w = word[t : t + b]
            r = 1
            while word[t + r * b : t + (r + 1) * b] == w:
                r += 1
            top = max(top, r)
        periodic.append((b, top))
    return dict(
        blocks=blocks,
        length=len(word),
        n=n,
        max_odd_run=maxruns,
        odd_density=F(s, len(word)),
        max_powers_by_length=periodic,
        endpoint=hs[-1][1],
        finite_prefix_floor=True,
    )


def run():
    d = [
        density_test(Y, M)
        for Y in (32, 64, 128, 256)
        for M in (1, 2, 4, 8)
        if 4 * M <= Y
    ]
    t = [mechanical(N) for N in (32, 128, 512)]
    hs = ex.census.orbit(7, 3, 10)
    y = 1
    for _ in range(4):
        y = (3 * y + 1) // 2 if y % 2 else y // 2
    if not (hs[2][1] == 17 and hs[6][1] == 10 and (y == 1)):
        raise ArithmeticError('hs[2][1] == 17 and hs[6][1] == 10 and (y == 1)')
    if not min((z[1] for z in hs[:7])) == 7:
        raise ArithmeticError('min((z[1] for z in hs[:7])) == 7')
    if not hs[6][1] == y + 3 ** (hs[6][2] - hs[2][2]) == 10 > 7:
        raise ArithmeticError('hs[6][1] == y + 3 ** (hs[6][2] - hs[2][2]) == 10 > 7')
    shadow_case = dict(
        n=7,
        k=2,
        X=17,
        m=1,
        alpha=4,
        beta=0,
        K=1,
        shadow_endpoint=y,
        original_endpoint=10,
        floor_before_endpoint=True,
    )
    return dict(density=d, tapes=t, shadow=shadow_case)
