"""Seek original n=0 mod 3^b payment through the fixed formal offset.

The formal offset is not an ordinary positive orbit. A hit is accepted
only after replay on the least positive original CRT source and another
ordinary source in that progression. No finite empty result excludes
larger odd budgets.
"""
from fractions import Fraction as Q
from .exact import T

def v3(x):
    if not x:
        raise ValueError('valuation of zero')
    a = 0
    while x % 3 == 0:
        x //= 3
        a += 1
    return a

def check(a, b, reverse, peak):
    mod3 = 3 ** max(0, -(v3(a.numerator) - v3(a.denominator)))
    mod2 = 16384
    n0 = 15775 + mod2 * (-15775 * pow(mod2, -1, mod3) % mod3) if mod3 > 1 else 15775
    source = a * n0 + b
    if not (source.denominator == 1 and 0 < source < n0):
        raise RuntimeError('Exact obligation failed: source.denominator == 1 and 0 < source < n0')
    word = reverse[::-1]
    for n in (n0, n0 + 64 * mod2 * mod3):
        m = a * n + b
        if not (m.denominator == 1 and 0 < m < n):
            raise RuntimeError('Exact obligation failed: m.denominator == 1 and 0 < m < n')
        z = int(m)
        for bit in word:
            if not z % 2 == int(bit):
                raise RuntimeError('Exact obligation failed: z % 2 == int(bit)')
            z = T(z)
        if not z == Q(37179 * n - 677, 16384):
            raise RuntimeError('Exact obligation failed: z == Q(37179 * n - 677, 16384)')
    return {'source_slope': str(a), 'source_offset': str(b), 'mod3': mod3, 'guard': 0, 'first_n': n0, 'first_m': int(source), 'word': word, 'odds': word.count('1'), 'evens': word.count('0'), 'peak_price': str(peak)}

def search(A, node_cap=2000000):
    a0, b0 = (Q(37179, 16384), Q(-677, 16384))
    Z = -1
    while a0 * Q(2 ** (A + Z + 1), 3 ** A) < 1:
        Z += 1
    todo = [(a0, b0, 0, 0, '', a0)]
    nodes = 0
    best = (a0, b0, '')
    while todo:
        a, b, odds, evens, rev, peak = todo.pop()
        nodes += 1
        if nodes > node_cap:
            return {'A': A, 'Z': Z, 'nodes': nodes, 'ending': 'node cap', 'complete': False}
        if not b.denominator & b.denominator - 1 == 0:
            raise RuntimeError('Exact obligation failed: b.denominator & b.denominator - 1 == 0')
        if a < best[0]:
            best = (a, b, rev)
        if a < 1:
            return {'A': A, 'Z': Z, 'nodes': nodes, 'ending': 'paid zero guard', 'witness': check(a, b, rev, peak), 'complete': False}
        if a * Q(2, 3) ** (A - odds) >= 1:
            continue
        if evens < Z:
            todo.append((2 * a, 2 * b, odds, evens + 1, rev + '0', max(peak, 2 * a)))
        if odds < A:
            bb = (2 * b - 1) / 3
            if bb.denominator & bb.denominator - 1 == 0:
                aa = 2 * a / 3
                todo.append((aa, bb, odds + 1, evens, rev + '1', max(peak, aa)))
    return {'A': A, 'Z': Z, 'nodes': nodes, 'ending': 'finite empty', 'complete': True, 'best_price': str(best[0]), 'best_offset': str(best[1]), 'best_word': best[2][::-1]}
