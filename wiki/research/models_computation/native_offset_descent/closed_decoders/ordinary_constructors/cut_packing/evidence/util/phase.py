"""Coprime phase profiles for deterministic control words."""

from math import gcd


def profile(a):
    n = len(a)
    E = sum(a)
    if gcd(n, E) != 1:
        return None
    f = [None] * n
    s = 0
    for j in range(n):
        f[j * E % n] = s - j * E // n
        s += a[j]
    return f


def J(a):
    f = profile(a)
    if f is None:
        return None
    n = len(f)
    d = [f[0] - (f[n - 1] - 1)] + [f[r] - f[r - 1] for r in range(1, n)]
    return sum((1 for x in d if x))


def christoffel(n, E):
    return [(j + 1) * E // n - j * E // n for j in range(n)]
