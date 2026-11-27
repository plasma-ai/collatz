"""Close the complete tail of 15/16 parameter classes of the live-loss family.

This retains all left choices, not just the zero-defect continuation.
The residual m=11 mod16 is deliberately left unclaimed.
"""
from pathlib import Path
import json, sys
from core import step
from fuels import measures
from terminal import cylinder, nu

def packet(m):
    d = 24 * m + 8
    u = 16 * m + 9
    U = 3 * (3 ** u - 35) // 2
    M = (U - 143 * 2 ** (d - 1) + 103) // 17
    if not 17 * M == U - 143 * 2 ** (d - 1) + 103:
        raise ArithmeticError('Exact obligation failed: 17 * M == U - 143 * 2 ** (d - 1) + 103')
    root = (d - 1, -M, 2, 3)
    f = nu(U)
    if not (f >= 9) == (m % 16 == 11):
        raise ArithmeticError('Exact obligation failed: (f >= 9) == (m % 16 == 11)')
    if m % 16 == 11:
        return dict(m=m, residual=True, f=f)
    if not f in (5, 6, 7, 8):
        raise ArithmeticError('Exact obligation failed: f in (5, 6, 7, 8)')
    parents = {root: None}
    todo = [root]
    leaves = []
    mxdepth = 0
    while todo:
        s = todo.pop()
        opts = list(step(s))
        if not opts:
            leaves.append(s)
        for a, b, t in opts:
            if not (t[0] > 0 and t[1] < 0 and (t not in parents)):
                raise ArithmeticError('Exact obligation failed: t[0] > 0 and t[1] < 0 and (t not in parents)')
            parents[t] = (s, a, b)
            todo.append(t)
        if not len(parents) <= 8:
            raise ArithmeticError('Exact obligation failed: len(parents) <= 8')
    minimum = min((measures(s)['psi'] for s in parents))
    if not all((measures(s)['exact'] for s in parents)):
        raise ArithmeticError("Exact obligation failed: all((measures(s)['exact'] for s in parents))")
    if not all((-s[1] < 2 ** (d + 2 * m + 6) for s in parents)):
        raise ArithmeticError('Exact obligation failed: all((-s[1] < 2 ** (d + 2 * m + 6) for s in parents))')
    if not all((measures(s)['U'] < 2 ** (d + 2 * m + 11) for s in parents)):
        raise ArithmeticError("Exact obligation failed: all((measures(s)['U'] < 2 ** (d + 2 * m + 11) for s in parents))")
    lifts = []
    for s in leaves:
        suffix = []
        now = s
        while parents[now] is not None:
            prev, a, b = parents[now]
            suffix.append((a, b, now))
            now = prev
        suffix.reverse()
        mxdepth = max(mxdepth, len(suffix))
        if m < 4 or m == 7:
            n = 4 * m + 2
            left = (1, 2, 2, 1) * n + (1,) + tuple((r[0] for r in suffix))
            right = (1, 1, 2, 2) * n + (2,) + tuple((r[1] for r in suffix))
            X = cylinder(left)
            modulus = 2 ** (sum(left) + 1)
            X += modulus * ((2 - X) * pow(modulus, -1, 3) % 3)
            L = (5 * 2 ** d - 73) // 17
            Y = 2 ** d * X + L
            if not (X % 3 == 2 and Y % 3 == 1):
                raise ArithmeticError('Exact obligation failed: X % 3 == 2 and Y % 3 == 1')
            if not nu(3 * ((2 * X - 1) // 3) + 1) == 1:
                raise ArithmeticError('Exact obligation failed: nu(3 * ((2 * X - 1) // 3) + 1) == 1')
            if not nu(3 * ((4 * Y - 1) // 3) + 1) == 2:
                raise ArithmeticError('Exact obligation failed: nu(3 * ((4 * Y - 1) // 3) + 1) == 2')
            start = (X, Y)
            carrier = (d, L, 1, 0)
            for a, b in zip(left, right):
                if not (nu(3 * X + 1) == a and nu(3 * Y + 1) == b):
                    raise ArithmeticError('Exact obligation failed: nu(3 * X + 1) == a and nu(3 * Y + 1) == b')
                X = 3 * X + 1 >> a
                Y = 3 * Y + 1 >> b
                carrier = [t for aa, bb, t in step(carrier) if (aa, bb) == (a, b)][0]
                if not Y == 2 ** carrier[0] * X + carrier[1]:
                    raise ArithmeticError('Exact obligation failed: Y == 2 ** carrier[0] * X + carrier[1]')
                if m == 0:
                    if not measures(carrier)['exact']:
                        raise ArithmeticError("Exact obligation failed: measures(carrier)['exact']")
            if not Y == 2 ** s[0] * X + s[1]:
                raise ArithmeticError('Exact obligation failed: Y == 2 ** s[0] * X + s[1]')
            lifts.append(dict(seed=[str(z) for z in start], endpoint=[str(X), str(Y)], left=left, right=right))
    if not mxdepth == (3 if f <= 6 else 4):
        raise ArithmeticError('Exact obligation failed: mxdepth == (3 if f <= 6 else 4)')
    return dict(m=m, f=f, states=len(parents), leaves=len(leaves), depth=mxdepth, min_psi=minimum, ordinary_lifts=lifts)
