"""Exact prime-power tests of the weighted isometry and its last minimum."""

from __future__ import annotations

import math
import random
import time

from .exact import require


def vp(x, p, cap):
    if x == 0:
        return cap
    result = 0
    while x % p == 0:
        result += 1
        x //= p
    return result


def taylor(poly, center, mod):
    return [
        sum(
            poly[i] * math.comb(i, j) * pow(center, i - j, mod)
            for i in range(j, len(poly))
        )
        % mod
        for j in range(len(poly))
    ]


def profile(poly, centers, p, prec, t0):
    vals = [
        (2 * vp(c, p, prec) + j * t0, j)
        for c0 in centers
        for j, c in enumerate(taylor(poly, c0, p**prec))
    ]
    low = min((x for x, j in vals))
    require(low < 2 * prec, 'Retained exact obligation failed')
    return (low, max((j for x, j in vals if x == low)))


def primitive_root(p):
    for g in range(2, p):
        if len({pow(g, k, p) for k in range(1, p)}) == p - 1:
            return g
    raise AssertionError


def run():
    rng = random.Random(20261027)
    count = 0
    start = time.monotonic()
    for p in (5, 7, 13, 17, 19, 31, 41):
        prec = 60
        mod = p**prec
        g = primitive_root(p)
        for L in range(1, min(p, 17)):
            if (p - 1) % L or (L % 2 == 0 and (p - 1) % (2 * L)):
                continue
            omega = pow(pow(g, (p - 1) // L, mod), p**prec, mod)
            require(pow(omega, L, mod) == 1, 'Retained exact obligation failed')
            mu = 1 if L % 2 else pow(pow(g, (p - 1) // (2 * L), mod), p**prec, mod)
            eps = 1 if L % 2 else -1
            require(pow(mu, L, mod) == eps % mod, 'Retained exact obligation failed')
            Bs = [pow(omega, j, mod) for j in range(L)]
            As = [mu * x % mod for x in Bs]
            for t0 in range(1, 5):
                q = omega * (1 + p**t0) % mod
                for n in (2, 5, 10, 16, 24):
                    for sample in range(3):
                        poly = [
                            rng.randrange(1, p**3) * p ** rng.randrange(0, 8)
                            for _ in range(n + 1)
                        ]
                        if sample:
                            poly = [1]
                            for i in range(n):
                                root = (As[i % L] + p ** (1 + sample)) % mod
                                pp = [0] * (len(poly) + 1)
                                for j, c in enumerate(poly):
                                    pp[j] = (pp[j] - root * c) % mod
                                    pp[j + 1] = (pp[j + 1] + c) % mod
                                poly = pp
                        transformed = [
                            c * pow(q, i * (i + 1) // 2, mod) % mod
                            for i, c in enumerate(poly)
                        ]
                        inv = [
                            c * pow(pow(q, -1, mod), i * (i + 1) // 2, mod) % mod
                            for i, c in enumerate(transformed)
                        ]
                        require(
                            inv == [x % mod for x in poly],
                            'Retained exact obligation failed',
                        )
                        a = profile(poly, As, p, prec, t0)
                        b = profile(transformed, Bs, p, prec, t0)
                        require(a == b, (p, L, t0, n, sample, a, b))
                        count += 1
    return dict(
        weighted_transform_cases=count,
        norm_and_last_minimum_preserved=True,
        seconds=time.monotonic() - start,
    )
