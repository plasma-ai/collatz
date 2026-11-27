"""Exact first tests of fixed-total counting and block renormalization.

Fourier l1 values are only discovery diagnostics. The l1 obstruction is
proved by exact Parseval and |A_h|<=N, using the integer residue histogram.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd
import cmath
import json
from exact_pairs import HERE, labels
from mixed_pairs import controls

def words(A, K):
    seen = set()
    for cuts in combinations(range(1, A), K - 1):
        pts = (0,) + cuts + (A,)
        w = tuple((pts[j + 1] - pts[j] for j in range(K)))
        if not gcd(A, K) == 1:
            raise AssertionError('gcd(A, K) == 1')
        B = 0
        depths = []
        for j, a in enumerate(w):
            depths.append(K * B - A * j)
            B += a
        m = min(range(K), key=depths.__getitem__)
        seen.add(w[m:] + w[:m])
    return sorted(seen)

def counting():
    out = []
    for A, K in [(5, 3), (8, 5), (13, 8)]:
        ws = words(A, K)
        D = 2 ** A - 3 ** K
        hist = Counter((labels(w)[1][0] % D for w in ws))
        N = len(ws)
        energy = D * sum((n * n for n in hist.values()))
        bound = Fraction(energy, N * D)
        if not bound >= 1:
            raise AssertionError('bound >= 1')
        l1 = sum((abs(sum((n * cmath.exp(2j * cmath.pi * h * r / D) for r, n in hist.items()))) for h in range(D)))
        rec = dict(A=A, K=K, D=D, N=N, count=hist[0], occupied=len(hist), histogram=dict(hist), exact_l1_lower=str(Fraction(energy, N)), exact_normalized_triangle_lower=str(bound), normalized_triangle_approx=l1 / D)
        out.append(rec)
        print('COUNT', A, K, 'words', N, 'zero count', hist[0], 'exact triangle lower', bound, 'approx', l1 / D, flush=True)
    return out

def block(w, mu, c):
    S = 0
    B = 0
    for a in w:
        S = mu * S + 2 ** B
        B += a
    return (mu ** len(w), 2 ** B, c * S)

def renormalization():
    out = []
    for r, s, b in [(1, 1, 3), (2, 1, 3), (1, 2, 4), (2, 4, 5)]:
        w = [1, 2] * r + [1, 1, 2] * s + [b]
        D, ns = labels(w)
        q = abs(D) // gcd(D, ns[0])
        c = q
        xs = [Fraction(c * n, D) for n in ns]
        if not all((x.denominator == 1 for x in xs)):
            raise AssertionError('all((x.denominator == 1 for x in xs))')
        maps = [block([1, 2] * r, 3, c), block([1, 1, 2] * s, 3, c), block([b], 3, c)]
        endpoints = [xs[0], xs[2 * r], xs[2 * r + 3 * s]]
        for (u, v, C), x, y in zip(maps, endpoints, endpoints[1:] + endpoints[:1]):
            if not (u * x + C) / v == y:
                raise AssertionError('(u * x + C) / v == y')
        y = xs[2 * r]
        z = xs[2 * r + 3 * s]
        if not y + 5 * c == Fraction(9, 8) ** r * (xs[0] + 5 * c):
            raise AssertionError('y + 5 * c == Fraction(9, 8) ** r * (xs[0] + 5 * c)')
        if not 11 * z + 19 * c == Fraction(27, 16) ** s * (11 * y + 19 * c):
            raise AssertionError('11 * z + 19 * c == Fraction(27, 16) ** s * (11 * y + 19 * c)')
        if not 11 * (y + 5 * c) - 36 * c == 11 * y + 19 * c:
            raise AssertionError('11 * (y + 5 * c) - 36 * c == 11 * y + 19 * c')
        out.append(dict(r=r, s=s, b=b, unit_root=str(Fraction(ns[0], D)), clearing=q, closed_boundaries=list(map(str, endpoints)), compressed_branches=maps, original_odd_mass=str(sum(xs)), boundary_mass=str(sum(endpoints)), unchanged_minimum=str(min(xs))))
        print('BLOCK', r, s, b, 'clearing', q, 'boundaries', list(map(str, endpoints)), flush=True)
    native = []
    for name, w, mu, c in controls():
        if len(w) < 2:
            continue
        D, ns = labels(w, mu, c)
        xs = [Fraction(n, D) for n in ns]
        cut = len(w) // 2
        u, v, C = block(w[:cut], mu, c)
        U, V, CC = block(w[cut:], mu, c)
        if not (u * xs[0] + C) / v == xs[cut]:
            raise AssertionError('(u * xs[0] + C) / v == xs[cut]')
        if not (U * xs[cut] + CC) / V == xs[0]:
            raise AssertionError('(U * xs[cut] + CC) / V == xs[0]')
        native.append(dict(name=name, mu=mu, c=c, first_length=cut, second_length=len(w) - cut, endpoints=[str(xs[0]), str(xs[cut])]))
    return dict(family=out, native_controls=native)
if __name__ == '__main__':
    result = dict(counting=counting(), renormalization=renormalization())
    (HERE / 'board_tests.json').write_text(json.dumps(result, indent=2) + '\n')
