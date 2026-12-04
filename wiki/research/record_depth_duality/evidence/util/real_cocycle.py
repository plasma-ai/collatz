"""Exact finite checks for real cocycle; no asymptotic inference."""

from __future__ import annotations

from fractions import Fraction as F

from .native import require


def trajectory(a, s, x0, N):
    xs = [x0]
    for _ in range(N):
        x = xs[-1]
        xs.append((a * x + s) // 2 if x % 2 else x // 2)
    k = 0
    A = []
    ks = []
    for n, x in enumerate(xs):
        ks.append(k)
        A.append(F(2**n * x, a**k))
        if x % 2:
            k += 1
    for n in range(N):
        v = xs[n] % 2
        require(
            A[n + 1] == A[n] * (1 + F(s * v, a * xs[n])),
            'real_cocycle: A[n + 1] == A[n] * (1 + F(s * v, a * xs[n]))',
            (a, s, x0, n),
        )
    th = A[N]
    eps = [th * F(a ** ks[n], 2**n) - xs[n] for n in range(N + 1)]
    for n in range(N):
        v = xs[n] % 2
        require(
            eps[n + 1] == (a**v * eps[n] - s * v) / 2,
            'real_cocycle: eps[n + 1] == (a ** v * eps[n] - s * v) / 2',
        )
    require(eps[N] == 0, 'real_cocycle: eps[N] == 0')
    return (min(eps[:N]), max(eps[:N]), float(A[N] / x0))


def run():
    for a, s, x0 in [
        (3, 1, 27),
        (3, 1, 703),
        (3, -1, 7),
        (3, -1, 25),
        (5, 1, 7),
        (5, 1, 9),
    ]:
        N = 60 if a == 3 else 40
        lo, hi, r = trajectory(a, s, x0, N)
