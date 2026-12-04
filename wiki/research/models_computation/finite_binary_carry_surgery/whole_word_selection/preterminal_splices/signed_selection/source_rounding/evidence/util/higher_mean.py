"""First tests of integer geometric means of three/four source rotations."""
from .common import require
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import gcd
from .common import data, phases
from .geometric import word, odd_phases
from .midpoint import necklace

def try_means(g, arity, d=None, m=3):
    k = len(g)
    A, S, Q = data(word(g), m)
    D = Q - A
    if d is None:
        d = abs(D) // gcd(abs(D), S)
    src = phases(word(g), d, m)
    x = odd_phases(g, d, m)
    seen = set()
    counts = dict(multisets=0, integer_gap_multisets=0, distinct=0, changed=0, native=0, lower=0)
    hits = []
    for shifts in combinations_with_replacement(range(k), arity):
        counts['multisets'] += 1
        nums = [sum((g[(i + r) % k] for r in shifts)) for i in range(k)]
        if any((v % arity for v in nums)):
            continue
        counts['integer_gap_multisets'] += 1
        b = [v // arity for v in nums]
        key = necklace(b)
        if key in seen:
            continue
        seen.add(key)
        counts['distinct'] += 1
        if key == necklace(g):
            continue
        counts['changed'] += 1
        AA, SS, QQ = data(word(b), m)
        require((AA, QQ) == (A, Q), '(AA, QQ) == (A, Q)')
        if d * SS % D:
            continue
        counts['native'] += 1
        z = odd_phases(b, d, m)
        vals = phases(word(b), d, m)
        require(all((v.denominator == 1 for v in vals)), 'all((v.denominator == 1 for v in vals))')
        require(all((v % 2 == int(bit) for v, bit in zip(vals, word(b)))), 'all((v % 2 == int(bit) for v, bit in zip(vals, word(b))))')
        if d > 0:
            for i in range(k):
                rhs = F(1)
                for r in shifts:
                    rhs *= x[(i + r) % k]
                require(z[i] ** arity < rhs, 'z[i] ** arity < rhs')
            require(max(vals) < max(src), 'max(vals) < max(src)')
        if 0 < min(vals) and max(vals) < max(src):
            counts['lower'] += 1
            if len(hits) < 3:
                hits.append(dict(shifts=shifts, gaps=b, W=word(b), S=SS, first=int(vals[0]), min=int(min(vals)), max=int(max(vals))))
    print('higher-mean', dict(gaps=g, m=m, d=d, D=D, paid=gcd(abs(D), S), max=int(max(src)), arity=arity, counts=counts, hits=hits), flush=True)

def main():
    g = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 1, 3, 1, 5]
    for arity in (3, 4):
        try_means(g, arity)
    for g, d, m in [([1, 1, 5], 1, 5), ([1, 3, 3], 1, 5), ([1, 2], -1, 3), ([1, 1, 1, 2, 1, 1, 4], -1, 3)]:
        for arity in (3, 4):
            try_means(g, arity, d, m)
    g = [1] * 7 + [2] * 10
    v = phases(word(g))
    A, S, Q = data(word(g))
    D = Q - A
    require(min(v) > 3 and max(v) < Q, 'min(v) > 3 and max(v) < Q')
    print('binary-gap-coverage-barrier', dict(gaps=g, D=D, paid=gcd(D, S), min_unit=str(min(v)), max_unit=str(max(v)), word=word(g)))
    rows = []
    for b in product(range(1, 4), repeat=3):
        if sum(b) != 7 or tuple(b) != necklace(list(b)):
            continue
        A, S, Q = data(word(b), 5)
        v = phases(word(b), 1, 5)
        rows.append(dict(gaps=b, S=S, D=Q - A, integral=S % (Q - A) == 0, max=str(max(v))))
    print('complete-5x+1-minimum17-integer-hull', rows)
