"""A continuing, arbitrarily large ternary erasure from ordinary seeds.

The seed phases are O1,B.  The long first stretch has no defect on
either side.  We retain the first new right defect and the exact
zero-left-defect continuation, including its final native obstruction.
"""
from pathlib import Path
import json, sys, math
from core import step, EDGES
from fuels import measures, row_test
from terminal import cylinder, nu
H = (73, 101, 143, 103)
PURE = {0: 1, 1: 1, 2: 2, 3: 2}

def case(m, lift=False):
    d = 24 * m + 8
    n = 4 * m + 2
    u = 16 * m + 9
    L = (5 * 2 ** d - 73) // 17
    if not (17 * L == 5 * 2 ** d - 73 and 0 < 3 * L + 1 < 2 ** d):
        raise ArithmeticError('Exact obligation failed: 17 * L == 5 * 2 ** d - 73 and 0 < 3 * L + 1 < 2 ** d')
    seed = (d, L, 1, 0)
    s = seed
    path = []
    for a, b in zip((1, 2, 2, 1) * n, (1, 1, 2, 2) * n):
        ts = [t for aa, bb, t in step(s) if (aa, bb) == (a, b)]
        if not len(ts) == 1:
            raise ArithmeticError('Exact obligation failed: len(ts) == 1')
        t = ts[0]
        path.append((s, a, b, t))
        s = t
    if not (s[0] == d and s[2:] == (1, 0)):
        raise ArithmeticError('Exact obligation failed: s[0] == d and s[2:] == (1, 0)')
    before = measures(s)
    if not (before['U'] == 2 * 3 ** u and before['u'] == u and (before['S'] == 2)):
        raise ArithmeticError("Exact obligation failed: before['U'] == 2 * 3 ** u and before['u'] == u and (before['S'] == 2)")
    t = [t for a, b, t in step(s) if (a, b) == (1, 2)][0]
    path.append((s, 1, 2, t))
    after = measures(t)
    if not (t[0] == d - 1 and t[2:] == (2, 3)):
        raise ArithmeticError('Exact obligation failed: t[0] == d - 1 and t[2:] == (2, 3)')
    if not (after['U'] == 3 * (3 ** u - 35) // 2 and after['u'] == 1):
        raise ArithmeticError("Exact obligation failed: after['U'] == 3 * (3 ** u - 35) // 2 and after['u'] == 1")
    if not after['f'] >= 5:
        raise ArithmeticError("Exact obligation failed: after['f'] >= 5")
    delta = row_test(s, 1, 2, t)
    if not list(step(t)):
        raise ArithmeticError('Exact obligation failed: list(step(t))')
    suffix = []
    s = t
    while True:
        a = PURE[s[2]]
        ts = [(b, t) for aa, b, t in step(s) if aa == a]
        if not ts:
            break
        if not len(ts) == 1:
            raise ArithmeticError('Exact obligation failed: len(ts) == 1')
        b, t = ts[0]
        suffix.append((s, a, b, t))
        s = t
        if not len(suffix) < 100000:
            raise ArithmeticError('Exact obligation failed: len(suffix) < 100000')
        if not (s[0] > 0 and s[1] < 0):
            raise ArithmeticError('Exact obligation failed: s[0] > 0 and s[1] < 0')
    allrows = path + suffix
    if not all((-r[3][1] < 4 ** r[3][0] for r in allrows)):
        raise ArithmeticError('Exact obligation failed: all((-r[3][1] < 4 ** r[3][0] for r in allrows))')
    kicks = [dict(i=i, s=r[0], a=r[1], b=r[2], t=r[3], before=measures(r[0]), after=measures(r[3])) for i, r in enumerate(suffix) if r[2] == 2 and r[0][3] in (0, 1)]
    z = dict(m=m, d=d, u=u, seed=seed, before=path[-1][0], after=path[-1][3], f_after=after['f'], delta=delta, suffix_length=len(suffix), suffix_kicks=kicks, terminal=s, min_psi=min((measures(r[3])['psi'] for r in allrows)))
    if lift:
        left = tuple((r[1] for r in allrows))
        right = tuple((r[2] for r in allrows))
        X = cylinder(left)
        Y = 2 ** d * X + L
        z['ordinary_seed'] = (str(X), str(Y))
        for r in allrows:
            a, b, t = r[1:]
            if not (nu(3 * X + 1) == a and nu(3 * Y + 1) == b):
                raise ArithmeticError('Exact obligation failed: nu(3 * X + 1) == a and nu(3 * Y + 1) == b')
            X = 3 * X + 1 >> a
            Y = 3 * Y + 1 >> b
            if not Y == 2 ** t[0] * X + t[1]:
                raise ArithmeticError('Exact obligation failed: Y == 2 ** t[0] * X + t[1]')
        z['ordinary_endpoint'] = (str(X), str(Y))
    return z
