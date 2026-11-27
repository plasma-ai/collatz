"""Native exact maps, parity cylinders and aligned ordinary carries."""

from pathlib import Path
import json
from tools import Checker

CHECKS = Checker(quiet=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
FIXED = json.loads((ASSETS / 'fixtures.json').read_text())


def require(ok, clause):
    if not CHECKS.check(clause, bool(ok)):
        raise ValueError(clause)


def T(x, q=3, c=1):
    return (q * x + c) // 2 if x & 1 else x // 2


def step(d, k, e, q=3, c=1):
    if d > 0:
        if k % 2 == 0:
            return (d, k // 2) if e == 0 else (d, (q * k + c - c * q**d) // 2)
        if e == 1:
            return (d + 1, (q * k + c) // 2)
        return (d - 1, (k - c * q ** (d - 1)) // 2)
    if d < 0:
        D, f = (-d, e ^ k % 2)
        if k % 2 == 0:
            return (d, k // 2) if f == 0 else (d, (q * k + c - c * q**D) // 2)
        if f == 1:
            return (d - 1, (q * k + c) // 2)
        return (d + 1, (k - c * q ** (D - 1)) // 2) if D > 1 else (0, -(k - c) // 2)
    if k % 2 == 0:
        return (0, k // 2) if e == 0 else (0, q * k // 2)
    return (1, (q * k + c) // 2) if e else (-1, (c - q * k) // 2)


def orbit(n, q=3, c=1, cap=10000):
    xs, seen = ([], {})
    while n not in seen and len(xs) < cap:
        seen[n] = len(xs)
        xs.append(n)
        n = T(n, q, c)
    return (xs, seen.get(n))


def branch(w, q=3, c=1):
    a, b = (1, 0)
    for i, e in enumerate(map(int, w)):
        a *= q**e
        b = q**e * b + c * e * 2**i
    M = 2 ** len(w)
    return (a, b, M, -b * pow(a, -1, M) % M)


def joint_at(n, j, t, q=3, c=1):
    r = n % (1 << j)
    k, d = (r, 0)
    for _ in range(j):
        d += k & 1
        k = T(k, q, c)
    x = n
    ox = 0
    for _ in range(j):
        ox += x & 1
        x = T(x, q, c)
    y = n >> j
    oy = 0
    for _ in range(j, t):
        e = x & 1
        d, k = step(d, k, e, q, c)
        ox += e
        oy += y & 1
        x, y = (T(x, q, c), T(y, q, c))
        require(d == ox - oy, 'd == ox - oy')
        require(
            x == q**d * y + k if d >= 0 else y == q ** (-d) * x + k,
            'x == q ** d * y + k if d >= 0 else y == q ** (-d) * x + k',
        )
    return dict(n=n, j=j, t=t, s=t - j, x=x, y=y, d=d, k=k, ox=ox, oy=oy)
