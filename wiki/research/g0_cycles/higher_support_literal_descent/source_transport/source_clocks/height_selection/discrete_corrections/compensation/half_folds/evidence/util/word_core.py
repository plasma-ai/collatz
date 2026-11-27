"""Exact mathematical helpers; invoked by the owning evidence entry point."""
import json, sys


from math import gcd


from itertools import product


def Cw(e, m=3):
    K = len(e); S = 0; c = 0
    for i, ei in enumerate(e):
        c += m ** (K - 1 - i) * 2 ** S; S += ei
    return c


def canon(e):
    K = len(e); return min(tuple(e[i:] + e[:i]) for i in range(K))


def prim(e):
    K = len(e)
    for p in range(1, K + 1):
        if K % p == 0 and tuple(e[p:] + e[:p]) == tuple(e): return p
    return K


def orbit(m, b, x0, steps=10**6):
    x = x0; xs = []; es = []
    for _ in range(steps):
        xs.append(x); y = m * x + b; e = 0
        while y % 2 == 0: y //= 2; e += 1
        es.append(e); x = y
        if x == x0: return xs, es
        if abs(x) > 10**30: break
    raise ValueError('no cycle')


def phases(m, b, e):
    K, A = len(e), sum(e); D = 2 ** A - m ** K
    out = []
    for i in range(K):
        r = e[i:] + e[:i]; num = b * Cw(r, m)
        if num % D:
            raise ArithmeticError("nonintegral cycle phase")
        out.append(num // D)
    return out


def comps(A, K):
    if K == 1:
        yield (A,); return
    for f in range(1, A - K + 2):
        for rest in comps(A - f, K - 1): yield (f,) + rest


def class_cycles(m, b, K, A, limit=3_000_000):
    D = 2 ** A - m ** K; d = abs(D) // gcd(abs(D), abs(b))
    out = []; n = 0
    # incremental enumeration with C mod d
    pw = [m ** (K - 1 - i) % d for i in range(K)]
    def rec(i, S, acc, pre):
        nonlocal n
        rem = A - S; left = K - i
        if left == 1:
            n += 1
            c = (acc + pw[i] * pow(2, S, d)) % d
            if c == 0: out.append(pre + (rem,))
            return
        t = (acc + pw[i] * pow(2, S, d)) % d
        for f in range(1, rem - left + 2): rec(i + 1, S + f, t, pre + (f,))
    if d == 1:
        out = list(comps(A, K)); n = len(out)
    else:
        rec(0, 0, 0, ())
    return D, d, n, out


def clock_search(m, b, e, x, H):
    """L10610 seed enumeration: all closed clocks with min h=0, max h<=H."""
    K = len(e); found = set()
    for r0 in range(x[0], 2 ** H * x[0] + 1):
        r = r0; hs = []; ok = True
        for i in range(K):
            if r <= 0: ok = False; break
            h = (r & -r).bit_length() - 1; hs.append(h)
            num = m * r + b * 2 ** h
            if num % 2 ** e[i]: ok = False; break
            r = num >> e[i]
        if not ok or r != r0 or min(hs) != 0 or max(hs) > H: continue
        tw = tuple(e[i] + hs[(i + 1) % K] - hs[i] for i in range(K))
        found.add(tw)
    return found


def aligned_span(e, f):
    S = Sp = 0; h = []
    for i in range(len(e)):
        h.append(Sp - S); S += e[i]; Sp += f[i]
    return max(h) - min(h)
