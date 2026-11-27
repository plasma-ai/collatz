"""Next actual right-defect returns in the m=11 mod16 residual.

The displayed formulas select the zero-left-defect route.  Complete
tail tests separately retain every left branch at the chosen parameters.
No asynchronous cut or smaller entrance height is substituted.
"""
from pathlib import Path
import json, sys
from core import step
from fuels import measures
from terminal import cylinder, nu
from live import PURE

def root(m):
    d = 24 * m + 8
    u = 16 * m + 9
    U = 3 * (3 ** u - 35) // 2
    M = (U - 143 * 2 ** (d - 1) + 103) // 17
    if not 17 * M == U - 143 * 2 ** (d - 1) + 103:
        raise ArithmeticError('Exact obligation failed: 17 * M == U - 143 * 2 ** (d - 1) + 103')
    return (d, (d - 1, -M, 2, 3))

def exact_returns(r):
    m = 11 + 16 * r
    d, s = root(m)
    W = (3 ** (16 * m + 9) - 35) // 1024
    if not 1024 * W == 3 ** (16 * m + 9) - 35:
        raise ArithmeticError('Exact obligation failed: 1024 * W == 3 ** (16 * m + 9) - 35')
    if not (measures(s)['U'] == 3 * 512 * W and W % 32 == (9 + 23 * r) % 32):
        raise ArithmeticError("Exact obligation failed: measures(s)['U'] == 3 * 512 * W and W % 32 == (9 + 23 * r) % 32")
    if not r % 4 in (2, 3):
        raise ArithmeticError('Exact obligation failed: r % 4 in (2, 3)')
    steps = 6 if r % 4 == 2 else 7
    rows = []
    for _ in range(steps):
        opts = [(a, b, t) for a, b, t in step(s) if a == PURE[s[2]]]
        if not len(opts) == 1:
            raise ArithmeticError('Exact obligation failed: len(opts) == 1')
        a, b, t = opts[0]
        rows.append((s, a, b, t))
        s = t
    if r % 4 == 2:
        if not (s[0] == d - 1 and s[2:] == (0, 3)):
            raise ArithmeticError('Exact obligation failed: s[0] == d - 1 and s[2:] == (0, 3)')
        if not measures(s)['U'] == (3 ** 7 * W - 105) // 2:
            raise ArithmeticError("Exact obligation failed: measures(s)['U'] == (3 ** 7 * W - 105) // 2")
        if not measures(s)['u'] == 1:
            raise ArithmeticError("Exact obligation failed: measures(s)['u'] == 1")
        survives = W % 16 == 11
        if not survives == (r % 16 == 14):
            raise ArithmeticError('Exact obligation failed: survives == (r % 16 == 14)')
    else:
        if not W % 8 == 6:
            raise ArithmeticError('Exact obligation failed: W % 8 == 6')
        if not (s[0] == d - 1 and s[2:] == (1, 3)):
            raise ArithmeticError('Exact obligation failed: s[0] == d - 1 and s[2:] == (1, 3)')
        if not measures(s)['U'] == (3 ** 8 * W - 126) // 4:
            raise ArithmeticError("Exact obligation failed: measures(s)['U'] == (3 ** 8 * W - 126) // 4")
        if not measures(s)['u'] == 2:
            raise ArithmeticError("Exact obligation failed: measures(s)['u'] == 2")
        survives = W % 32 == 30
        if not survives == (r % 32 == 19):
            raise ArithmeticError('Exact obligation failed: survives == (r % 32 == 19)')
    if not bool(list(step(s))) == survives:
        raise ArithmeticError('Exact obligation failed: bool(list(step(s))) == survives')
    return dict(m=m, r=r, W_mod32=W % 32, rows=rows, after=measures(s), continues=survives, total_A=sum((z[1] for z in rows)), total_B=sum((z[2] for z in rows)))

def complete_tail(m):
    d, s = root(m)
    start = s
    parents = {s: None}
    todo = [s]
    best = (1e+99, s)
    edges = 0
    while todo:
        s = todo.pop()
        mtr = measures(s)
        if not (mtr['exact'] and s[0] > 0):
            raise ArithmeticError("Exact obligation failed: mtr['exact'] and s[0] > 0")
        if mtr['psi'] < best[0]:
            best = (mtr['psi'], s)
        for a, b, t in step(s):
            edges += 1
            if t not in parents:
                parents[t] = (s, a, b)
                todo.append(t)
        if not len(parents) < 100000:
            raise ArithmeticError('Exact obligation failed: len(parents) < 100000')
    tail = []
    s = best[1]
    while parents[s] is not None:
        prev, a, b = parents[s]
        tail.append((a, b, s))
        s = prev
    tail.reverse()
    n = 4 * m + 2
    left = (1, 2, 2, 1) * n + (1,) + tuple((z[0] for z in tail))
    right = (1, 1, 2, 2) * n + (2,) + tuple((z[1] for z in tail))
    X = cylinder(left)
    modulus = 2 ** (sum(left) + 1)
    X += modulus * ((2 - X) * pow(modulus, -1, 3) % 3)
    L = (5 * 2 ** d - 73) // 17
    Y = 2 ** d * X + L
    initial = (X, Y)
    if not (X % 3 == 2 and Y % 3 == 1):
        raise ArithmeticError('Exact obligation failed: X % 3 == 2 and Y % 3 == 1')
    for a, b in zip(left, right):
        if not (nu(3 * X + 1) == a and nu(3 * Y + 1) == b):
            raise ArithmeticError('Exact obligation failed: nu(3 * X + 1) == a and nu(3 * Y + 1) == b')
        X = 3 * X + 1 >> a
        Y = 3 * Y + 1 >> b
    s = best[1]
    if not Y == 2 ** s[0] * X + s[1]:
        raise ArithmeticError('Exact obligation failed: Y == 2 ** s[0] * X + s[1]')
    return dict(m=m, states=len(parents), edges=edges, min_psi=best, minimum_debt=min((s[0] for s in parents)), ordinary_seed=[str(z) for z in initial], ordinary_endpoint=[str(X), str(Y)], tail=tail)
