"""Exact orbit, phase and bank computations; all guards survive python -O."""

from collections import Counter
from fractions import Fraction


def T(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2


def depth(x):
    z = x + 1
    return (z & -z).bit_length() - 1


def orbit(n, a=3, c=1, cap=3000):
    xs, seen = ([], {})
    while n not in seen and len(xs) < cap:
        seen[n] = len(xs)
        xs.append(n)
        n = T(n, a, c)
    return (xs, (seen.get(n), n))


def full_pd(xs, cycle_start, k):
    if not cycle_start is not None:
        raise AssertionError('Required mathematical obligation failed')
    cycle = xs[cycle_start:]
    future = xs[k:] + cycle
    return all((depth(x) <= depth(xs[k]) + 2 * h // 3 for h, x in enumerate(future)))


def packet_labels(xs):
    labels, j = ([], 0)
    for x in xs:
        if x % 2:
            labels.append('B')
            j = 0
        else:
            j += 1
            labels.append('A1' if j % 2 else 'A0')
    return labels


def pairs(xs):
    C = Counter()
    for h in range(1, len(xs)):
        for t in range(len(xs) - h):
            C[h, xs[t + h] - xs[t]] += 1
    return C


def bank_lower(N, energy, r0=3, R=16):
    return sum(
        (Fraction(N * N, N * 4**r + energy) for r in range(r0, R + 1)), Fraction()
    )


def bank_upper(N, r0=3, R=16):
    return sum(
        (Fraction(N, 4**r + N) for r in range(r0, R + 1)), Fraction()
    ) + Fraction(N, 3 * 4**R)


def group_energy(ys, groups):
    fourier = Counter()
    for t, x in enumerate(ys):
        for v, y in enumerate(ys):
            if groups[t] == groups[v]:
                fourier[t - v, x - y] += 1
    return sum((c * c for c in fourier.values()))
