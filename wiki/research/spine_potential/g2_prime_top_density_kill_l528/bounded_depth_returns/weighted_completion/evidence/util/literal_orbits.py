"""Exact completed shortcut histories, global pd labels and canonical levels.

Finite checks do not assert an infinite integer realization or an H2 supplier.
"""

from __future__ import annotations


def need(c, msg):
    if not c:
        raise SystemExit('FAILED: ' + msg)


def v2(n):
    return (n & -n).bit_length() - 1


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
    O, E = [0], [0]
    for t, x in enumerate(xs[:-1]):
        if x % 2:
            O.append(O[-1] + 1)
            E.append(3 * E[-1])
        else:
            O.append(O[-1])
            E.append(E[-1] + 2**t)
    for t in range(len(xs)):
        need(2**t * (xs[t] + 1) == 3 ** O[t] * z0 + E[t], 'prefix identity')
    return O, E


def levels(O, E):
    out = []
    for t in range(len(O)):
        w = 3 ** O[t] + E[t]
        a = out[-1] if out else 0
        while 3 ** (a + 1) * 2**t <= w:
            a += 1
        while a > 0 and 3**a * 2**t > w:
            a -= 1
        need(3**a * 2**t <= w < 3 ** (a + 1) * 2**t, 'canonical level')
        out.append(a)
    return out


def pd_times(xs):
    B = [3 * v2(x + 1) - 2 * t for t, x in enumerate(xs)]
    out, best = [], None
    for t in range(len(B) - 1, -1, -1):
        if best is None or B[t] >= best:
            out.append(t)
            best = B[t]
    return sorted(t for t in out if t < len(xs) - 6)
