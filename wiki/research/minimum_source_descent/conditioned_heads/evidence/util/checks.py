"""Exact ties, fixed H1 classes, B-reservoir failure and first-crossing controls."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
from .words import info, D1, carries, source, follow
from .denominator_graph import graph, decide

def branch(x, b, a=3, c=1):
    return (a * x + c) / 2 if b == '1' else x / 2

def affine(x, w, a=3, c=1):
    for b in w:
        x = branch(x, b, a, c)
    return x

def main():
    ties = [(F(1, 4), F(-15, 4)), (F(3, 8), F(-41, 8)), (F(11, 16), F(-57, 16)), (F(9, 16), F(-115, 16))]
    forced = []
    for p, q in ties:
        for w in ('110', '110101'):
            N, O, C = info(w)
            co = p * C + (2 ** N - 3 ** O) * q
            if not (co.denominator == 1 and int(co) in carries(N, O)):
                raise ValueError('evidence obligation failed')
        N, O, C = info('110101101')
        co = p * C + (2 ** N - 3 ** O) * q
        if not (co.denominator == 1 and int(co) not in carries(N, O)):
            raise ValueError('evidence obligation failed')
        forced.append(int(co))
    if not forced == [1153, 1621, 1706, 2323]:
        raise ValueError('evidence obligation failed')
    for R, U, a, u in [('00001110', '0111110111000', 5, 29), ('01000101', '01101110100', 3, 7)]:
        if not (len(U) == len(R) + a and U.count('1') == R.count('1') + a):
            raise ValueError('evidence obligation failed')
        if not D1(U) == u * D1(R):
            raise ValueError('evidence obligation failed')
        depths = range(a + 2, a + 10)
        w = ''.join(('1' * d + R for d in depths)) + '1' * 12
        n = source(w)
        x = n
        b = F(u, 2 ** a) * (n + 1) - 1
        if not (b.denominator == 1 and 0 < b < n):
            raise ValueError('evidence obligation failed')
        y = int(b)
        for d in depths:
            x = follow(x, '1' * d + R)
            y = follow(y, '1' * (d - a) + U)
            if not y + 1 == F(u, 2 ** a) * (x + 1):
                raise ValueError('evidence obligation failed')
    b_checks = 0
    for m in range(1, 9):
        for suffix in product('AB', repeat=5):
            blocks = 'B' * m + 'A' + ''.join(suffix)
            w = ''.join(('110' if c == 'A' else '101' for c in blocks)) + '110'
            n = source(w)
            b = F(n + 7, 2 ** (m + 1)) - 1
            if not (b.denominator == 1 and b > 0):
                raise ValueError('evidence obligation failed')
            z = follow(n, '101' * m)
            if not follow(int(b), '1' * (2 * m)) == F(z + 5, 2):
                raise ValueError('evidence obligation failed')
            formal = F(-7)
            fformal = F(5, 2) * (formal + 3)
            for c in blocks:
                formal = affine(formal, '110' if c == 'A' else '101')
                fformal = affine(fformal, '110' if c == 'A' else '011')
                if not (formal <= -7 and fformal <= -10):
                    raise ValueError('evidence obligation failed')
            b_checks += 1
    for length in range(9):
        for bits in product('01', repeat=length):
            if not affine(F(-1), bits) >= -1:
                raise ValueError('evidence obligation failed')
    universal = []
    for k, d, u in [(1, 1, 1), (1, 2, 3), (1, 2, 5), (1, 9, 8), (2, 81, 64)]:
        live, edges = graph(k, d, u)
        verdict, word, states = decide(live, edges, 50000)
        if not verdict == 'universal':
            raise ValueError((k, d, u, verdict, word))
        universal.append([k, d, u, states])
    crossings = []
    for a, exponent, M in [(3, 2, 6), (5, 1, 4)]:
        for sign in (1, -1):
            for X in [F(1), F(3, 2), F(2), F(4)]:
                leaves = []

                def visit(word, clock, odds):
                    if clock > X:
                        leaves.append((word, clock, odds))
                        return
                    if odds >= M:
                        return
                    if clock * F(a, 2) ** (M - odds) <= X:
                        return
                    visit('0' + word, clock / 2, odds)
                    visit('1' + word, clock * F(a, 2), odds + 1)
                visit('', F(1), 0)
                weight = sum((clock ** exponent / F(a ** o) for _, clock, o in leaves))
                if not weight <= 1:
                    raise ValueError('evidence obligation failed')
                mask = set()
                for word, clock, o in leaves:
                    C = 0
                    for j, bit in enumerate(word):
                        if bit == '1':
                            C = a * C + sign * 2 ** j
                    residue = C * pow(2, -len(word), a ** o) % a ** o
                    mask.update(range(residue, a ** M, a ** o))
                if not F(len(mask), a ** M) <= 1 / X ** exponent:
                    raise ValueError('evidence obligation failed')
                crossings.append(dict(a=a, sign=sign, X=str(X), leaves=len(leaves), probability=str(F(len(mask), a ** M)), weight=str(weight)))
    out = dict(L6077_ABB_forced=forced, H1_classes=2, B_reservoir_cylinders=b_checks, universal_controls=universal, first_crossings=crossings)
    print('Exact ties, H1 histories, B-reservoir obstruction, rational positive controls and first-crossing masses passed.')
