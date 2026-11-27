"""Ordinary seeded family with unbounded one-kick loss of ternary-free fuel.

It refutes a constant per-kick price, while remaining inside the cone.
The initial long pure stretch pays this loss from its original seed reserve.
"""
from pathlib import Path
import sys, json, math
from core import step
from fuels import measures, row_test

def nu(n):
    return (n & -n).bit_length() - 1

def cylinder(w):
    A = rho = 0
    for a in w:
        rho = 3 * rho + 2 ** A
        A += a
    return (2 ** A - rho) * pow(3 ** len(w), -1, 2 ** (A + 1)) % 2 ** (A + 1)

def case(m):
    e = 24 * m + 3
    L = (3 * 2 ** e - 143) // 17
    if not (17 * L == 3 * 2 ** e - 143 and 0 < 3 * L + 1 < 2 ** e):
        raise ArithmeticError('Exact obligation failed: 17 * L == 3 * 2 ** e - 143 and 0 < 3 * L + 1 < 2 ** e')
    left = (2, 2) + (1, 1, 2, 2) * (4 * m) + (1,)
    right = left[:-1] + (2,)
    X = cylinder(left)
    Y = 2 ** e * X + L
    s = (e, L, 0, 0)
    seed = (X, Y)
    minimum = float('inf')
    last = None
    for a, b in zip(left, right):
        if not (nu(3 * X + 1) == a and nu(3 * Y + 1) == b):
            raise ArithmeticError('Exact obligation failed: nu(3 * X + 1) == a and nu(3 * Y + 1) == b')
        ts = [t for aa, bb, t in step(s) if (aa, bb) == (a, b)]
        if not len(ts) == 1:
            raise ArithmeticError('Exact obligation failed: len(ts) == 1')
        t = ts[0]
        X = 3 * X + 1 >> a
        Y = 3 * Y + 1 >> b
        if not Y == (1 << t[0]) * X + t[1]:
            raise ArithmeticError('Exact obligation failed: Y == (1 << t[0]) * X + t[1]')
        if not -t[1] < 1 << 2 * t[0]:
            raise ArithmeticError('Exact obligation failed: -t[1] < 1 << 2 * t[0]')
        minimum = min(minimum, measures(t)['psi'])
        last = (s, a, b, t)
        s = t
    before, a, b, after = last
    N = 16 * m + 2
    u = measures(before)
    v = measures(after)
    if not (before[0] == e and before[2:] == (0, 0)):
        raise ArithmeticError('Exact obligation failed: before[0] == e and before[2:] == (0, 0)')
    if not (u['U'] == 70 * 3 ** N and u['u'] == N and (u['S'] == 70)):
        raise ArithmeticError("Exact obligation failed: u['U'] == 70 * 3 ** N and u['u'] == N and (u['S'] == 70)")
    if not (v['U'] == 105 * (3 ** N - 1) // 2 and v['u'] == 1):
        raise ArithmeticError("Exact obligation failed: v['U'] == 105 * (3 ** N - 1) // 2 and v['u'] == 1")
    if not (after[0] == e - 1 and after[2:] == (1, 3)):
        raise ArithmeticError('Exact obligation failed: after[0] == e - 1 and after[2:] == (1, 3)')
    delta = row_test(before, a, b, after)
    return dict(m=m, e=e, N=N, seed_X=str(seed[0]), seed_Y=str(seed[1]), seed_L=str(L), before=before, after=after, delta=delta, min_psi=minimum, first_pure_rows=N - 1)
