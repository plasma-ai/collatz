"""Completed-orbit prefixes, pd starts and full fork certificates.

Only the fixed seeds named by source_checks are used. Six terminal cycle
steps suffice to determine global pd status at every retained earlier start:
the same cycle repeats with strictly decreasing absolute pd scores.
All evaluations use the original integer seed and divide the entire gcd.
"""

from __future__ import annotations

import math
from fractions import Fraction as Q

from .common import need


def v2(n):
    n = abs(n)
    need(n, 'source_orbits: n')
    return (n & -n).bit_length() - 1


def odd(n):
    n = abs(n)
    return n >> v2(n)


def orbit(x0):
    xs = [x0]
    while xs[-1] != 1:
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x % 2 else x // 2)
    for _ in range(6):
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return xs


def prefix(xs):
    z0 = xs[0] + 1
    P, E = ([1], [0])
    for t, x in enumerate(xs[:-1]):
        if x % 2:
            P.append(3 * P[-1])
            E.append(3 * E[-1])
        else:
            P.append(P[-1])
            E.append(E[-1] + 2**t)
    for t in range(len(xs)):
        need(
            2**t * (xs[t] + 1) == P[t] * z0 + E[t],
            'source_orbits: 2 ** t * (xs[t] + 1) == P[t] * z0 + E[t]',
        )
    return (P, E)


def pd_times(xs):
    B = [3 * v2(x + 1) - 2 * t for t, x in enumerate(xs)]
    out, best = ([], None)
    for t in range(len(B) - 1, -1, -1):
        if best is None or B[t] >= best:
            out.append(t)
            best = B[t]
    return set(t for t in out if t < len(xs) - 6)


def certificate(xs, P, E, cuts, gamma, shift):
    z0 = xs[0] + 1
    ts = [c + shift for c in cuts]
    T = max(ts)
    A = sum((g * P[t] * 2 ** (T - t) for g, t in zip(gamma, ts)))
    B = sum((g * E[t] * 2 ** (T - t) for g, t in zip(gamma, ts)))
    V = sum((g * (xs[t] + 1) for g, t in zip(gamma, ts)))
    need(A * z0 + B == 2**T * V, 'source_orbits: A * z0 + B == 2 ** T * V')
    G = math.gcd(A, B)
    e, h = (v2(G), odd(G))
    a, b = (A // G, B // G)
    nu = v2(a * z0 + b)
    H = abs(a) + abs(b)
    S, Y = (Q(A, 2**T), Q(B, 2**T))
    kappa = Q(abs(V), 2 ** v2(V) * h)
    need(
        kappa.denominator == 1 and kappa >= 1,
        'source_orbits: kappa.denominator == 1 and kappa >= 1',
    )
    lhs = Q(2**nu, H)
    rhs = Q(abs(V)) / ((abs(S) + abs(Y)) * kappa)
    need(lhs == rhs, 'source_orbits: lhs == rhs')
    return dict(
        T=T,
        A=A,
        B=B,
        V=V,
        e=e,
        h=h,
        nu=nu,
        H=H,
        sigma=nu - math.log2(H),
        kappa=int(kappa),
        ratio=math.log2(abs(V)) - math.log2(float(abs(S) + abs(Y))),
    )
