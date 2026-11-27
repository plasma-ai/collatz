"""Exact scope checks and actual reachable phase diagnostics for the joint Fourier law.

Integer witnesses use explicit exact checks. Complex computations are floating diagnostics,
with exact integer residues and separately displayed height truncation bounds.
No finite scan is an asymptotic certificate.
"""
from __future__ import annotations
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path
import numpy as np
OUT = Path(__file__).resolve().parents[1] / 'output' / 'words.json'

def center(x, q):
    return (x + q // 2) % q - q // 2

def geometry():
    n, xi, denominator = (10, 896, 256)
    phases = []
    height = 0
    for j, b in enumerate([3, 3], 1):
        height += b
        q = 3 ** (n - 2 * j + 2)
        r = center(xi * pow(2, 1 - height, q), q)
        depth = (abs(r) & -abs(r)).bit_length() - 1
        phases.append(dict(j=j, height=height, numerator=r, modulus=q, black=denominator * abs(r) <= q, depth=depth))
    if not (phases[0]['black'] and (not phases[1]['black'])):
        raise ArithmeticError("Finite obligation failed: phases[0]['black'] and (not phases[1]['black'])")
    if not phases[1]['height'] < phases[0]['height'] + phases[0]['depth']:
        raise ArithmeticError("Finite obligation failed: phases[1]['height'] < phases[0]['height'] + phases[0]['depth']")
    reentry = None
    for n in range(10, 100):
        q = 3 ** n
        for depth in range(12, 2 * n):
            r = 2 ** depth
            if not (8 * q < 9 * denominator * r and denominator * r <= q):
                continue
            xi = 4 * r % q
            word = [3, 3, 5, 3]
            height = 0
            rows = []
            for j, b in enumerate(word, 1):
                height += b
                Q = 3 ** (n - 2 * j + 2)
                rj = center(xi * pow(2, 1 - height, Q), Q)
                rows.append(dict(j=j, height=height, numerator=rj, modulus=Q, black=denominator * abs(rj) <= Q))
            if rows[0]['black'] and (not rows[1]['black']) and rows[3]['black']:
                if not height <= 3 + depth:
                    raise ArithmeticError('Finite obligation failed: height <= 3 + depth')
                reentry = dict(n=n, xi=xi, top=3 + depth, core=1, denominator=denominator, word=word, rows=rows)
                break
        if reentry:
            break
    if not reentry is not None:
        raise ArithmeticError('Finite obligation failed: reentry is not None')
    return dict(sloping_exit=phases, main_core_reentry=reentry)

def head(n, xi, k, H):
    """c_k(A), including exact rational phases converted only at exp()."""
    c = np.zeros(H + 1, dtype=complex)
    c[0] = 1
    for j in range(1, k + 1):
        t = np.zeros_like(c)
        for A in range(1, H + 1):
            t[A] = (t[A - 1] + c[A - 1]) / 2
        q = 3 ** (n - j + 1)
        r = xi % q
        for A in range(H + 1):
            t[A] *= complex(math.cos(2 * math.pi * (r / q)), -math.sin(2 * math.pi * (r / q)))
            r = (r + (q if r & 1 else 0)) // 2
        c = t
    return c

def reachable():
    rows = []
    for n in [40, 80, 120, 200]:
        r = 3 * n // 2
        k = 7 * n // 10
        H = 5 * k + 64
        c = head(n, 2 ** r, k, H)
        p = np.array([0.0 if A < k else math.comb(A - 1, k - 1) * 2.0 ** (-A) for A in range(H + 1)])
        tail = sum((math.comb(H, j) for j in range(k))) * 2.0 ** (-H)
        rows.append(dict(n=n, k=k, r=r, head_l1=float(abs(c).sum()), distance_to_height_law=float(abs(c - p).sum()), quadratic=float(np.vdot(c, c).real), height_quadratic=float(np.dot(p, p)), omitted_probability=tail))
    n, k, H, xi = (7, 3, 11, 19)
    c = head(n, xi, k, H)
    direct = np.zeros(H + 1, dtype=complex)
    q = 3 ** n
    for word in itertools.product(range(1, H + 1), repeat=k):
        if sum(word) > H:
            continue
        A = 0
        X = 0
        for j, a in enumerate(word):
            A += a
            X = (X + 3 ** j * pow(2, -A, q)) % q
        direct[A] += 2.0 ** (-A) * np.exp(-2j * np.pi * (xi * X % q / q))
    error = float(np.max(abs(c - direct)))
    if not error < 2e-15:
        raise ArithmeticError('Finite obligation failed: error < 2e-15')
    return dict(rows=rows, independent_word_error=error)

def conditioned_ceiling():
    out = []
    for n in [20, 40, 80, 120, 160, 200]:
        k = 3 * n // 2
        c = head(n, 2 ** k, n, k)
        prob = math.comb(k - 1, n - 1) * 2.0 ** (-k)
        ratio = c[k] / prob
        out.append(dict(n=n, A=k, conditional=[float(ratio.real), float(ratio.imag)], absolute=float(abs(ratio)), mass=prob))
    return out

def hypergeometric_check():
    cases = 0
    for population in range(2, 30):
        for success in range(1, population):
            for draws in range(population + 1):
                lhs = sum((Fraction(math.comb(success, h) * math.comb(population - success, draws - h), math.comb(population, draws)) * Fraction(1, 2) ** h for h in range(max(0, draws - (population - success)), min(success, draws) + 1)), Fraction(0))
                rhs = (1 - Fraction(success, 2 * population)) ** draws
                if not lhs <= rhs:
                    raise ArithmeticError('Finite obligation failed: lhs <= rhs')
                cases += 1
    return cases

def main():
    result = dict(geometry=geometry(), reachable=reachable(), conditioned_ceiling=conditioned_ceiling(), exact_hypergeometric_checks=hypergeometric_check())
    OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
if __name__ == '__main__':
    main()
