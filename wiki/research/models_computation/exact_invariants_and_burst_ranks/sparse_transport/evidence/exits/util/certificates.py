"""Whole-progression rank certificates from exact finite witnesses."""

from fractions import Fraction as F
from .common import require
from .core import T, v2, v3, rank, word, N0, PERIOD, code_map


def oddpart(x):
    return x >> v2(x)


def descent_certificate(n, t_target, factor=F(1)):
    """Certify rank(T^t_target n') < factor*(n'+1) on a progression."""
    R = n + 1
    x = n
    a = 0
    rows = []
    for t in range(t_target + 1):
        d = v2(x)
        u = x >> d
        k = v2(u + 1)
        s = v3(u + 1 >> k)
        rows.append((t, a, d, k, s))
        if t < t_target:
            if x & 1:
                a += 1
            x = T(x)
    E = max(59, max((t + d + k + 1 for t, a, d, k, s in rows)))
    S = max(1, max((s for *_, s in rows)) + 1)
    P = 3**S * 2**E
    t, a, d, k, s = rows[-1]
    c = F(2, 3) ** s * F(3**a, 2 ** (t + d))
    seed_rank = rank(x)
    ok = seed_rank < factor * R and c <= factor
    for u in (1, 2, 7):
        nn = n + P * u
        y = nn
        for _ in range(t_target):
            y = T(y)
        require(
            (rank(y) < factor * (nn + 1)) == ok, '(rank(y) < factor * (nn + 1)) == ok'
        )
        require(
            rank(y) == seed_rank + F(2, 3) ** s * F(3**a * P * u, 2 ** (t + d)),
            'rank(y) == seed_rank + F(2, 3) ** s * F(3 ** a * P * u, 2 ** (t + d))',
        )
    return dict(
        t=t_target, E=E, S=S, slope=str(c), certified=ok, ratio=str(F(seed_rank, R))
    )


def first_descent(n, factor=F(1)):
    R = n + 1
    y = n
    t = 0
    while not rank(y) < factor * R:
        y = T(y)
        t += 1
        require(t <= 200000, 'descent witness replay limit')
    return (t, y)


def constructor_target(code, target, K):
    """Least l whose path executes `code` and whose exit z = target mod 2^K."""
    A, B, C = code_map(code)
    mod = C * 2**K
    r = (target * C - B) * pow(A, -1, mod) % mod
    _, a, _, z0 = word(N0, 53)
    delta = 3**a * PERIOD // 2**53
    from math import gcd

    g = gcd(delta, mod)
    require((r - z0) % g == 0, '(r - z0) % g == 0')
    lm = mod // g
    ell = (r - z0) // g * pow(delta // g, -1, lm) % lm
    return (ell, lm)
