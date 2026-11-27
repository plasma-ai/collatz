from util.common import need
"""Exact finite tests; no infinite stopping or native-price conclusion."""
from fractions import Fraction as F
from itertools import product
import math
import sympy as s
X, U, V = s.symbols('X U V')

def path(y, p, q, cap=10000):
    ys, word = ([y], [])
    while len(word) < cap:
        if y % q == 0:
            e = 0
        elif y % q == q - 1:
            e = 1
        else:
            return (ys, word)
        y = (p * y + (p - q) * e) // q
        ys.append(y)
        word.append(e)
    raise ValueError('cap reached')

def least_survivors(p, q, depth, coset=None):
    pp = [p ** n for n in range(depth + 1)]
    qq = [q ** n for n in range(depth + 1)]
    ip = [pow(pp[n], -1, q) for n in range(depth)]
    best = [None] * (depth + 1)
    c = p - q

    def visit(n, a, t, bits):
        if n:
            if coset is None:
                y = a or qq[n]
            else:
                residue, mod = coset
                y = a + qq[n] * ((residue - a) * pow(qq[n], -1, mod) % mod)
                if not y:
                    y = qq[n] * mod
            if best[n] is None or y < best[n][0]:
                best[n] = (y, bits)
        if n == depth:
            return
        for e in (0, 1):
            d = (-e - t) * ip[n] % q
            aa = a + qq[n] * d
            tt = (p * (t + pp[n] * d) + c * e) // q
            need(p * (t + pp[n] * d) + c * e == q * tt, 'Exact obligation at line 51')
            visit(n + 1, aa, tt, bits + (e,))
    visit(0, 0, 0, ())
    rows = []
    for n in range(1, depth + 1):
        y, w = best[n]
        ys, full = path(y, p, q)
        need(full[:n] == list(w), 'Exact obligation at line 58')
        strongest = (F(0), None)
        for u in range(len(full)):
            for h in range(1, len(full) - u):
                j = u + h
                while j < len(full) and full[j] == full[j - h]:
                    j += 1
                if j <= u + h:
                    continue
                ratio = F(q ** j, p ** u * (p ** h - q ** h) * (y + 1))
                need(ratio <= 1, 'Exact obligation at line 70')
                if ratio > strongest[0]:
                    strongest = (ratio, [u, h, j])
        rows.append(dict(n=n, y=y, word=''.join(map(str, full)), survival=len(full), endpoint=ys[-1], log2_source=math.log2(y), best_repetition_ratio=str(strongest[0]), repetition_indices=strongest[1]))
    return dict(p=p, q=q, coset=coset, rows=rows)

def involution_checks():
    cases = 0
    for p, q in [(9, 8), (243, 128), (2187, 2048), (3, 2)]:
        c, beta = (p - q, F(q, p))
        for e in product([0, 1], repeat=5):
            E = sum((v * X ** j for j, v in enumerate(e)))
            for A in [1 + X, 2 - X + X ** 2, 1 - 2 * X + 3 * X ** 3]:
                P = s.Poly(A * E, X).rem(s.Poly(X ** 5, X)).as_expr()
                At = s.expand((1 - X) * A)
                Pt = s.expand(A - (1 - X) * P)
                Ec = sum(((1 - v) * X ** j for j, v in enumerate(e)))
                need(s.rem(At * Ec - Pt, X ** 5, X) == 0, 'Exact obligation at line 91')
                for y in [1, 27, 106, 139]:
                    val = p * y * A.subs(X, beta) + c * P.subs(X, beta)
                    valt = p * (-1 - y) * At.subs(X, beta) + c * Pt.subs(X, beta)
                    need(s.factor(valt + c * val / p) == 0, 'Exact obligation at line 95')
                    d = max(s.degree(A, X), s.degree(P, X))
                    need(p ** (d + 1) * valt == -c * p ** d * val, 'Exact obligation at line 98')
                    cases += 1
    return cases

def affine_checks():
    cases = 0
    for p, q in [(9, 8), (243, 128), (2187, 2048)]:
        for word in [(0, 1, 0), (1, 1, 0, 1)]:
            k = len(word)
            B = (p - q) * sum((e * p ** (k - 1 - j) * q ** j for j, e in enumerate(word)))
            line = (p ** k * U + B) / q ** k
            for phi in [U ** 2 + U * V - V ** 2 + 1, (q ** k * V - p ** k * U - B) ** 2, U ** 3 * V ** 2 - 5 * V + 7]:
                b = s.degree(phi, V)
                H = s.expand(q ** (k * b) * phi.subs(V, line))
                need(s.Poly(H, U).domain == s.ZZ, 'Exact obligation at line 114')
                need(s.degree(H, U) <= s.total_degree(phi), 'Exact obligation at line 115')
                cases += 1
    return cases

def mahler_checks():
    results = []
    for p, q in [(3, 2), (9, 8), (243, 128)]:
        low = None
        for n in range(1, 5):
            for D in product(range(-2, 3), repeat=n):
                if D[-1] == 0:
                    continue
                C = [-p * D[0]] + [q * D[i - 1] - p * D[i] for i in range(1, n)] + [q * D[-1]]
                length = sum(map(abs, C))
                need(length >= (p - q) * sum(map(abs, D)) + 2 * q * abs(D[-1]), 'Exact obligation at line 128')
                low = length if low is None else min(low, length)
        need(low == p + q, 'Exact obligation at line 130')
        results.append([p, q, low])
    return results
