"""Exact phase-corrected fuel identity and tests of the proposed implications."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import sys, json, math
from core import step
H = (73, 101, 143, 103)
C = (0, 1, 2, 1)
K = {(0, 2): 210, (1, 2): 126}
lam = math.log2(81 / 64) / 6
c = (1 - lam) / 2

def nu(n):
    if not n != 0:
        raise ArithmeticError('Exact obligation failed: n != 0')
    return (n & -n).bit_length() - 1

def data(s):
    d, L, p, q = s
    U = -17 * L + H[p] * 2 ** d - H[q]
    phi = 2 * d - math.log2(U) - lam * nu(U) + C[p] - c * C[q]
    return (U, nu(U), phi)

def check_edge(s, a, b, t):
    d, L, p, q = s
    dd, LL, pp, qq = t
    U, f, P = data(s)
    V, g, Q = data(t)
    kl = K.get((p, a), 0)
    kr = K.get((q, b), 0)
    if not 2 ** b * V == 3 * U + kl * 2 ** d - kr:
        raise ArithmeticError('Exact obligation failed: 2 ** b * V == 3 * U + kl * 2 ** d - kr')
    el = 2 * a + C[pp] - C[p] - 3
    er = 2 * b + C[qq] - C[q] - 3
    if not el == {(0, 2): 2, (1, 2): 1}.get((p, a), 0):
        raise ArithmeticError('Exact obligation failed: el == {(0, 2): 2, (1, 2): 1}.get((p, a), 0)')
    if not er == {(0, 2): 2, (1, 2): 1}.get((q, b), 0):
        raise ArithmeticError('Exact obligation failed: er == {(0, 2): 2, (1, 2): 1}.get((q, b), 0)')
    N = F(3 * U + kl * 2 ** d - kr, 3 * U)
    gain = g - f + b
    delta = el - c * er - math.log2(N) - lam * gain
    if not abs(Q - P - delta) < 1e-10:
        raise ArithmeticError('Exact obligation failed: abs(Q - P - delta) < 1e-10')
    if kl == kr == 0:
        if not (Q == P or abs(Q - P) < 1e-10):
            raise ArithmeticError('Exact obligation failed: Q == P or abs(Q - P) < 1e-10')
    return dict(s=s, a=a, b=b, t=t, U=U, V=V, f=f, g=g, P=P, Q=Q, refill=gain, delta=delta)

def family():
    out = []
    for r in range(21):
        d = 12 + 8 * r
        L = (2 ** d - 101) // 17
        if not (17 * L == 2 ** d - 101 and 3 * L + 1 < 2 ** d):
            raise ArithmeticError('Exact obligation failed: 17 * L == 2 ** d - 101 and 3 * L + 1 < 2 ** d')
        seed = (d, L, 0, 0)
        first = [t for a, b, t in step(seed) if (a, b) == (1, 1)][0]
        second = [t for a, b, t in step(first) if (a, b) == (1, 2)][0]
        row = check_edge(first, 1, 2, second)
        if not (row['U'] == 6 * (18 * 2 ** d + 7) and row['V'] == 81 * 2 ** d):
            raise ArithmeticError("Exact obligation failed: row['U'] == 6 * (18 * 2 ** d + 7) and row['V'] == 81 * 2 ** d")
        if not (row['f'] == 1 and row['g'] == d):
            raise ArithmeticError("Exact obligation failed: row['f'] == 1 and row['g'] == d")
        out.append(row)
    return out

def rational_cycle(labels):
    w = sum(((1,) * s + (2, 2) for s in labels), ())
    A = 0
    rho = 0
    for a in w:
        rho = 3 * rho + 2 ** A
        A += a
    D = 2 ** A - 3 ** len(w)
    if D <= 0:
        return None
    x = F(rho, D)
    xs = []
    for a in w:
        xs.append(x)
        x = (3 * x + 1) / 2 ** a
    if not x == xs[0]:
        raise ArithmeticError('Exact obligation failed: x == xs[0]')
    return (w, xs)
