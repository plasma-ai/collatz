"""Exact tests of arbitrary rematching after componentwise Pell operations.

Also tests the sign mechanism in a quadratic linked-factor product.
All comparisons use integer or rational arithmetic.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
import math
from . import fixtures as ft

def chebyshev(x, j):
    a, b = (Fraction(1), Fraction(x))
    for _ in range(1, j):
        a, b = (b, 2 * x * b - a)
    return a if j == 0 else b

def inflate(A, B, j):
    c = B - A
    magnitude = abs(c)
    t = chebyshev((A + B) / magnitude, j)
    small, big = (magnitude * (t - 1) / 2, magnitude * (t + 1) / 2)
    return (small, big) if c > 0 else (big, small)

def state_rows(rows, mult):
    ans = []
    for A, B in rows:
        if not A.denominator == B.denominator == 1:
            raise ValueError('Failed exact obligation: A.denominator == B.denominator == 1')
        n = int(A) // mult
        if not (A == mult * n and n % 2):
            raise ValueError('Failed exact obligation: A == mult * n and n % 2')
        y, a = ft.odd_part(int(B))
        if not math.gcd(n, mult) == 1:
            raise ValueError('Failed exact obligation: math.gcd(n, mult) == 1')
        ans.append((n, a, y))
    return ans

def closes(rows):
    return Counter((n for n, _, _ in rows)) == Counter((y for _, _, y in rows))

def run():
    out = {}
    for name, f in ft.FIX.items():
        literal = [(Fraction(f['mult'] * n, f['denom']), Fraction(2 ** a * y, f['denom'])) for n, a, y in f['rows']]
        j = 5 if f['mult'] == 3 else 7
        enlarged = [inflate(A, B, j) for A, B in literal]
        if f['c'] != 1 and f['c'] != -1:
            out[name] = {'power': j, 'inflated_denominators': [[A.denominator, B.denominator] for A, B in enlarged]}
            continue
        for (A, B), (Ap, Bp), (_, a, _) in zip(literal, enlarged, f['rows']):
            if not Bp - Ap == B - A:
                raise ValueError('Failed exact obligation: Bp - Ap == B - A')
            for ratio in (Ap / A, Bp / B):
                if not ratio.denominator == 1:
                    raise ValueError('Failed exact obligation: ratio.denominator == 1')
                root = math.isqrt(ratio.numerator)
                if not (root * root == ratio and root % 2):
                    raise ValueError('Failed exact obligation: root * root == ratio and root % 2')
            if not (Ap > A and Bp > B):
                raise ValueError('Failed exact obligation: Ap > A and Bp > B')
            if not ft.odd_part(int(Bp))[1] == a:
                raise ValueError('Failed exact obligation: ft.odd_part(int(Bp))[1] == a')
            if not set(ft.support([A, B])) <= set(ft.support([Ap, Bp])):
                raise ValueError('Failed exact obligation: set(ft.support([A, B])) <= set(ft.support([Ap, Bp]))')
        larger_rows = state_rows(enlarged, f['mult'])
        if not (closes(f['rows']) and (not closes(larger_rows))):
            raise ValueError("Failed exact obligation: closes(f['rows']) and (not closes(larger_rows))")
        patterns = []
        original_product = math.prod((B / A for A, B in literal))
        for bits in product((0, 1), repeat=len(literal)):
            changed = [enlarged[i] if bit else literal[i] for i, bit in enumerate(bits)]
            changed_rows = state_rows(changed, f['mult'])
            ratio_product = math.prod((B / A for A, B in changed))
            if not closes(changed_rows) == (not any(bits)):
                raise ValueError('Failed exact obligation: closes(changed_rows) == (not any(bits))')
            if any(bits):
                if not (ratio_product < original_product) == (f['c'] == 1):
                    raise ValueError("Failed exact obligation: (ratio_product < original_product) == (f['c'] == 1)")
            patterns.append({'choices': list(bits), 'can_rematch': closes(changed_rows)})
        signs_checked = 0
        for signs in product((-1, 1), repeat=len(literal)):
            edge_signs = [signs[(i + 1) % len(literal)] if f['c'] > 0 else signs[i] for i in range(len(literal))]
            if not math.prod(edge_signs) == math.prod(signs):
                raise ValueError('Failed exact obligation: math.prod(edge_signs) == math.prod(signs)')
            signs_checked += 1
        surviving_subsets = []
        for bits in product((0, 1), repeat=len(literal)):
            boundary = [(bits[i] - bits[i - 1]) % 2 for i in range(len(bits))]
            if not any(boundary):
                surviving_subsets.append(list(bits))
        if not len(surviving_subsets) == 2:
            raise ValueError('Failed exact obligation: len(surviving_subsets) == 2')
        out[name] = {'power': j, 'original_rows': f['rows'], 'inflated_rows': larger_rows, 'original_support': ft.support([v for row in literal for v in row]), 'inflated_support': ft.support([v for row in enlarged for v in row]), 'rematching_patterns': patterns, 'quadratic_signs_checked': signs_checked, 'formal_trace_surviving_subsets': surviving_subsets}
    return out
