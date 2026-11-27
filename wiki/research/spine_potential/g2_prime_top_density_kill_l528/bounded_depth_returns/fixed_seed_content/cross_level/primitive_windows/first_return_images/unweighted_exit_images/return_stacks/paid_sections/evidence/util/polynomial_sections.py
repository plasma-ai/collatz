"""Whole-cylinder constant-scalar image sections, not sample interpolation."""
import json
from pathlib import Path
from math import gcd
from selection_probes import prefixes, kernel, Matrix, egcd

def reduced_kernel(rows, m):
    K = Matrix.eye(m)
    for row in rows:
        w = (Matrix([row]) * K.T).tolist()[0]
        if any(w):
            K = (Matrix(kernel([w], len(w))) * K).lll()
    return K.tolist()

def section(r, target):
    W = 'EC' * r + 'EEC' * 2
    P = prefixes(W)
    N = len(W)
    y0 = -P[-1][1] * pow(P[-1][0], -1, 2 ** N) % 2 ** N
    js = [0, 1, 2, 3] + list(range(2 * r - 2, 2 * r + 3))
    rows = []
    for i in range(4):
        u = [P[j + i][0] * 2 ** N for j in js]
        v = [P[j + i][0] * y0 + P[j + i][1] for j in js]
        rows.extend([v + [0] * 19, u + v + [0] * 10, [0] * 9 + u + v + [0], [0] * 18 + u + [0]])
    for k in (0, 1):
        v = [P[j + 4][k] for j in js]
        rows.extend([v + [0] * 18 + [-target[k]], [0] * 9 + v + [0] * 10, [0] * 18 + v + [0]])
    K = reduced_kernel(rows, 28)
    lam = 0
    c = [0] * 28
    for v in K:
        g, a, b = egcd(lam, v[-1])
        c = [a * x + b * y for x, y in zip(c, v)]
        lam = g
    if not lam == 1:
        raise AssertionError((r, target, lam))
    if not all((sum((x * y for x, y in zip(row, c))) == 0 for row in rows)):
        raise AssertionError('Failed obligation: all((sum((x * y for x, y in zip(row, c))) == 0 for row in rows))')
    if not c[-1] == 1:
        raise AssertionError('Failed obligation: c[-1] == 1')
    return dict(r=r, target=target, y0=y0, modulus=2 ** N, positions=js, row_polynomials=[c[:9], c[9:18], c[18:27]])
