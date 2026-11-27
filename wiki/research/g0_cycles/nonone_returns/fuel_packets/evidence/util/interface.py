"""The next actual two-cut transformation on t=1(16), n=3(32), v=25(32).

The two output cuts are asynchronous; no same-time carry is reset there.
Modular tests cover remote t,n and direct tests retain positive ordinary pasts.
"""
from pathlib import Path
from fractions import Fraction as F
import json

def nu(n):
    if not n:
        raise ArithmeticError('Exact obligation failed: n')
    return (n & -n).bit_length() - 1

def mods(t, n, k=8):
    m = n << t
    j = (t + 5) // 2
    P = t + 6 + k
    G = pow(3, 16 * m, 1 << P)
    V = -15 * (G - 1 >> t + 6) * pow(17 * G, -1, 1 << k) % (1 << k)
    a = pow(3, j + 1, 1 << k)
    return (G % (1 << k), V, a)

def condition(t, n):
    G, V, a = mods(t, n)
    vl = -45 * pow(27 * a, -1, 64) % 64
    vr = (V - 90 * pow(243 * a * G, -1, 128)) % 128
    N = (154 - 693 * G - 243 * a * G * V) % 64
    viable = vr % 64 == vl
    if not N == 32 * (((t - 1) // 16 + (n - 3) // 32) % 2):
        raise ArithmeticError('Exact obligation failed: N == 32 * (((t - 1) // 16 + (n - 3) // 32) % 2)')
    if not viable == (N == 32):
        raise ArithmeticError('Exact obligation failed: viable == (N == 32)')
    if not vr % 32 == 25:
        raise ArithmeticError('Exact obligation failed: vr % 32 == 25')
    return dict(t=t, n=n, left_v_mod64=vl, right_v_mod128=vr, prefix_viable=viable, Q=7)

def modular_tests():
    out = []
    for u in (0, 1, 2, 3, 7, 8, 31, 100):
        t = 1 + 16 * u
        for w in range(32):
            n = 3 + 32 * w
            out.append(condition(t, n))
    return out

def apply(x, word):
    for a in word:
        x = (3 * x + 1) / 2 ** a
    return x

def actual_word(x, word):
    p = x
    ns = []
    for a in word:
        e = nu(3 * p + 1)
        ns.append(e)
        if e != a:
            return (False, ns, p)
        p = 3 * p + 1 >> e
    return (True, ns, p)

def direct_tests():
    out = []
    for n in (3, 35, 67, 99):
        t = 1
        m = 2 * n
        j = 3
        h = 4
        e = 24 * m + 3
        G = 3 ** (16 * m)
        a = 3 ** (j + 1)
        V = F(-15 * (G - 1), 17 * G * 2 ** (t + 6))
        co = condition(t, n)
        for base in (25, 57, 89, 121):
            v = base + 128 * (-base * pow(128, -1, 3) % 3)
            X = 1 + 2 ** (t + 6) * v
            M0 = (2 * 2 ** e + 103) // 17
            Y = 2 ** e * X - M0
            xs = (4 * X - 1) // 3
            Ls = (3 * 2 ** e - 143) // 17
            ys = 2 ** e * xs + Ls
            if not ((3 * xs + 1) // 4 == X and (3 * ys + 1) // 4 == Y):
                raise ArithmeticError('Exact obligation failed: (3 * xs + 1) // 4 == X and (3 * ys + 1) // 4 == Y')
            if not (nu(3 * xs + 1) == nu(3 * ys + 1) == 2 and 0 < 3 * Ls + 1 < 2 ** e):
                raise ArithmeticError('Exact obligation failed: nu(3 * xs + 1) == nu(3 * ys + 1) == 2 and 0 < 3 * Ls + 1 < 2 ** e')
            W = F(2 + a * v)
            Z = 2 + F(9 * a * G, 2) * (v - V)
            wb = (77 + a * 27 * v) / F(32)
            zb = (154 + 243 * a * G * (v - V)) / F(64)
            D = (154 - 693 * G - 243 * a * G * V) / F(64)
            if not (wb == apply(W, (1, 2, 2)) and zb == apply(Z, (1, 2, 2))):
                raise ArithmeticError('Exact obligation failed: wb == apply(W, (1, 2, 2)) and zb == apply(Z, (1, 2, 2))')
            if not zb == F(9 * G, 2) * wb + D:
                raise ArithmeticError('Exact obligation failed: zb == F(9 * G, 2) * wb + D')
            left = (2,) * j + (1, 1, 2, 2)
            right = (2,) + (1, 1, 2, 2) * (4 * m) + (2,) * h + (1, 1, 2, 2)
            lok, la, lend = actual_word(X, left)
            rok, ra, rend = actual_word(Y, right)
            if lok:
                if not lend == wb:
                    raise ArithmeticError('Exact obligation failed: lend == wb')
            if rok:
                if not rend == zb:
                    raise ArithmeticError('Exact obligation failed: rend == zb')
            predicted = co['prefix_viable'] and v % 128 == co['right_v_mod128']
            if not (lok and rok) == predicted:
                raise ArithmeticError('Exact obligation failed: (lok and rok) == predicted')
            if not (len(left) == j + 4 and len(right) == 16 * m + j + 6):
                raise ArithmeticError('Exact obligation failed: len(left) == j + 4 and len(right) == 16 * m + j + 6')
            if not sum(right) - e - 2 * j == 7:
                raise ArithmeticError('Exact obligation failed: sum(right) - e - 2 * j == 7')
            out.append(dict(t=t, n=n, v=v, left_valid=lok, right_valid=rok, left_cut=j + 4, right_cut=16 * m + j + 6, left_A=sum(left), right_B=sum(right), right_Q=7, Wbar=str(wb), Zbar=str(zb), D=str(D), seed_X=str(xs), seed_L=str(Ls), negative_entry_M=str(M0)))
    return out
