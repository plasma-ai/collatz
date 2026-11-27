"""Exact paired-color/apex census in a finite central band after L1179's top.

Candidate band width is 3*isqrt(L)+1. Only finite diagnostics are claimed.
Actual tops are recovered from v2 of the centered residue; their left edge
uses the full integer frequency, not only its current conductor reduction.
"""

from __future__ import annotations

import math

from .checks import require
from .fibers import family


def valuation(a, p):
    v = 0
    while a % p == 0:
        v += 1
        a //= p
    return v


def scan(M, E=7):
    f = family(M, E)
    L, k, u = (f['L'], f['k'], f['u'])
    eta, H = (2**k * u, 2 * L + 2 - E)
    width = 3 * math.isqrt(L) + 1
    apices = {}
    points = black_count = 0
    max_point_depth = 0
    for j in range(1, L // 2 + 1):
        K, lc = (L - 2 * j + 2, 2 * j * H // L)
        q = 3**K
        lo = max(k + 2, lc - width, 2 * j + 1)
        hi = min(H - (L - 2 * j), lc + width)
        if j == L // 2:
            lo, hi = (max(lo, H), min(hi, H))
        if lo > hi:
            continue
        inv2 = pow(2, -1, q)
        z = eta * pow(2, 1 - lo, q) % q
        for height in range(lo, hi + 1):
            points += 1
            v = z if 2 * z < q else z - q
            raw_depth = (q // abs(v)).bit_length() - 1
            max_point_depth = max(max_point_depth, raw_depth)
            if 2**E * abs(v) <= q:
                black_count += 1
                twos = valuation(v, 2)
                top, odd = (height + twos, v // 2**twos)
                diff = eta - 2 ** (top - 1) * odd
                Kmax = min(L, valuation(diff, 3)) if diff else L
                if Kmax % 2 != L % 2:
                    Kmax -= 1
                j0 = (L - Kmax + 2) // 2
                q0 = 3**Kmax
                require(
                    eta * pow(2, 1 - top, q0) % q0 == odd % q0,
                    'eta * pow(2, 1 - top, q0) % q0 == odd % q0',
                )
                D = (q0 // abs(odd)).bit_length() - 1 - E
                key = (j0, top)
                value = apices.setdefault(
                    key,
                    dict(
                        j=j0,
                        top=top,
                        core=odd,
                        K=Kmax,
                        depth_floor=D,
                        shadow=q0 >= 2 * u,
                        seen=0,
                        max_remaining_top=0,
                    ),
                )
                value['seen'] += 1
                value['max_remaining_top'] = max(
                    value['max_remaining_top'], top - height
                )
            z = z * inv2 % q
    aps = sorted(apices.values(), key=lambda x: x['depth_floor'], reverse=True)
    return dict(
        M=M,
        L=L,
        k=k,
        points=points,
        black_points=black_count,
        apices=len(aps),
        max_point_depth_floor=max_point_depth,
        max_triangle_depth_floor=max([a['depth_floor'] for a in aps], default=0),
        max_remaining_top=max([a['max_remaining_top'] for a in aps], default=0),
        inside_shadow=sum((a['shadow'] for a in aps)),
        details=aps,
    )
