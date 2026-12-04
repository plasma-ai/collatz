"""Complete source-defined parameter cells for weighted cumulative rounding.

The first test stops at a verified constructed output; it makes no coverage
claim from that success. There is no prescribed target or candidate radius.
"""
from .common import require
from fractions import Fraction as F
from itertools import product
from math import gcd
from .common import data, phases, word_of
from .geometric import word

def prefix(g):
    out = [0]
    for v in g:
        out.append(out[-1] + v)
    return out

def cells(s, v):
    cuts = {F(0), F(1)}
    for x, y in zip(s, v):
        if x == y:
            continue
        for integer in range(min(x, y) + 1, max(x, y)):
            cuts.add(F(integer - x, y - x))
    cuts = sorted(cuts)
    require(all((0 <= t <= 1 for t in cuts)), 'all((0 <= t <= 1 for t in cuts))')
    return [(a + b) / 2 for a, b in zip(cuts, cuts[1:])]

def legal_positions(choices, p):

    def visit(i, sofar):
        if i == len(choices):
            if sofar[-1] < p:
                yield sofar
            return
        for t in choices[i]:
            if t > sofar[-1]:
                yield from visit(i + 1, sofar + [t])
    yield from visit(0, [0])

def first_target(g, d=None, m=3):
    k = len(g)
    p = sum(g)
    A, S, Q = data(word(g), m)
    D = Q - A
    if d is None:
        d = abs(D) // gcd(abs(D), S)
    src = phases(word(g), d, m)
    require(all((v.denominator == 1 for v in src)), 'all((v.denominator == 1 for v in src))')
    require(word_of(src) == word(g), 'word_of(src) == word(g)')
    require(all((((m * x + d) / 2 if bit == '1' else x / 2) == src[(i + 1) % p] for i, (x, bit) in enumerate(zip(src, word(g))))), "all((((m * x + d) / 2 if bit == '1' else x / 2) == src[(i + 1) % p] for i, (x, bit) in enumerate(zip(src, word(g)))))")
    M = max(src)
    s = prefix(g)
    counts = dict(shifts=0, cells=0, legal_candidates=0, integral_candidates=0)
    for r in range(1, k):
        counts['shifts'] += 1
        v = prefix(g[r:] + g[:r])
        for theta in cells(s, v):
            counts['cells'] += 1
            u = [(1 - theta) * x + theta * y for x, y in zip(s, v)]
            choices = []
            for x in u[1:-1]:
                floor = x.numerator // x.denominator
                ceil = -(-x.numerator // x.denominator)
                choices.append(tuple(range(floor, ceil + 1)))
            for t in legal_positions(choices, p):
                counts['legal_candidates'] += 1
                SS = sum((m ** (k - 1 - j) * 2 ** t[j] for j in range(k)))
                if d * SS % D:
                    continue
                counts['integral_candidates'] += 1
                z = d * SS // D
                initial = z
                b = [yy - xx for xx, yy in zip(t, t[1:] + [p])]
                w = word(b)
                target = []
                ok = True
                for bit in w:
                    if not 0 < z < M:
                        ok = False
                        break
                    require(z % 2 == int(bit), 'z % 2 == int(bit)')
                    target.append(z)
                    z = (m * z + d) // 2 if bit == '1' else z // 2
                if not ok:
                    continue
                require(z == initial and all((a == 2 for a in b)) == False, 'z == initial and all((a == 2 for a in b)) == False')
                return dict(source_gaps=g, d=d, m=m, D=D, paid=gcd(abs(D), S), source_min=int(min(src)), source_max=int(M), shift=r, theta=str(theta), source_prefix=s, rotated_prefix=v, target_prefix=t, rounding_gaps=b, S=SS, target=target, target_min=min(target), target_max=max(target), counts=counts)
    return dict(source_gaps=g, d=d, m=m, D=D, source_max=int(M), no_output=True, counts=counts)

def main():
    examples = [([1] * 11 + [3, 3, 1, 3, 1, 5], None, 3), ([1] * 7 + [2] * 10, None, 3), ([1, 3, 3], 1, 5), ([1, 1, 5], 1, 5), ([1, 2], -1, 3), ([1, 1, 1, 2, 1, 1, 4], -1, 3), ([2], 1, 3)]
    for g, d, m in examples:
        print('parameter-first-test', first_target(g, d, m), flush=True)
    for p, k in [(5, 3), (4, 2)]:
        integer_words = []
        for g in product(range(1, p + 1), repeat=k):
            if sum(g) != p:
                continue
            A, S, Q = data(word(g))
            if S % (Q - A) == 0:
                require(all((a == 2 for a in g)), 'all((a == 2 for a in g))')
                integer_words.append(g)
        print('rational-unit-control-complete-signature', dict(p=p, k=k, integer_gap_words=integer_words, nonterminal_integer_words=0), flush=True)
