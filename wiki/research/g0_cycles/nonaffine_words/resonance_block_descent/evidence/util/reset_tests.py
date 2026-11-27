from block_redistribution import need
"""First tests for bounded numerical resets and prefix-pattern claims."""
from first_tests import C, orbit, TMP
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from functools import reduce
import json

def patterns(w, taps):
    k = len(w)
    a = sum(w)
    S = [0]
    for e in w:
        S.append(S[-1] + e)

    def s(j):
        return S[j % k] + j // k * a
    return len({tuple((s(j - t) - s(j - max(taps)) for t in taps)) for j in range(k)})

def small_relations(w):
    k = len(w)
    D = 2 ** sum(w) - 3 ** k
    Cs = [C(w[j:] + w[:j]) for j in range(k)]
    loc = {v: j for j, v in enumerate(Cs)}
    pairs = set()
    triples = set()
    edge_pairs = 0
    for i, j in combinations(range(k), 2):
        for a, b in product(range(-3, 4), repeat=2):
            if a == 0 or b == 0:
                continue
            value = a * Cs[i] + b * Cs[j]
            if value in (-D, 0, D):
                pairs.add((i, j, a, b, value // D))
            c = -a - b
            if c == 0 or abs(c) > 3:
                continue
            if -value % c:
                continue
            h = loc.get(-value // c)
            if h is not None and h not in (i, j):
                triples.add(tuple(sorted(((i, a), (j, b), (h, c)))))
    for i, j, a, b, v in pairs:
        if v and (j == (i + 1) % k and (a, b) == (-3 * v, 2 ** w[i] * v) or (i == (j + 1) % k and (b, a) == (-3 * v, 2 ** w[j] * v))):
            edge_pairs += 1
    equal_edges = 0
    for i, j in combinations(range(k), 2):
        if w[i] != w[j]:
            continue
        need(2 ** w[i] * (Cs[(i + 1) % k] - Cs[(j + 1) % k]) - 3 * (Cs[i] - Cs[j]) == 0, 'exact arithmetic check')
        equal_edges += 1
    return dict(K=k, A=sum(w), small_pair_relations=len(pairs), edge_pairs=edge_pairs, affine_three_label_resets=len(triples), equal_edge_four_label_resets=equal_edges, nonedge_pair_examples=[r for r in pairs if r[-1] == 0][:3])

def graph_control(w, d, m=3):
    values = orbit(w, d, m)
    need(all(x.denominator == 1 and x > 0 and x.numerator % 2 for x in values),
         'literal positive odd integer reset source')
    X = tuple(int(x) for x in values)
    lo, hi = (min(X), max(X))
    g = reduce(gcd, (x - X[0] for x in X), 0)
    while g and g % 2 == 0:
        g //= 2
    vs = {x for x in range(lo + 2, hi, 2) if (x - X[0]) % g == 0}
    edges = {}
    for x in vs:
        y = m * x + d
        if y <= 0:
            continue
        while y % 2 == 0:
            y //= 2
        if y in vs:
            edges[x] = y
    seen = set()
    cycles = []
    for x in vs:
        path = []
        pos = {}
        while x in edges and x not in seen and (x not in pos):
            pos[x] = len(path)
            path.append(x)
            x = edges[x]
        if x in pos:
            cycles.append(path[pos[x]:])
        seen.update(path)
    return dict(word=w, d=d, m=m, minimum=lo, maximum=hi, odd_difference_gcd=g, vertices=len(vs), edges=len(edges), cycles=cycles)
inputs = json.loads((TMP.parent / 'assets' / 'reset_words.json').read_text())
words = [tuple(w) for w in inputs['numerical_words']]
need(len(words) == 3 and all(len(w) == 40 and sum(w) == 64 and min(w) > 0 for w in words), 'complete numerical input words')
out = dict(patterns=[], numerical=[small_relations(w) for w in words], reset_graphs=[graph_control((1, 1, 2, 2, 1, 1, 3, 3), 11), graph_control((1, 2, 1, 2, 1, 2, 2, 2), 233), graph_control((1, 2), -1), graph_control((1, 3, 3), 1, 5)])
w = tuple(inputs['pattern_word'])
need(len(w) == 1636 and sum(w) == 2593 and min(w) > 0, 'complete prefix-pattern input word')
for taps in ((0, 1), (0, 1, 2), (0, 7, 17), (0, 1, 2, 3), (0, 17, 97, 307)):
    out['patterns'].append(dict(K=len(w), A=sum(w), taps=taps, patterns=patterns(w, taps)))
(TMP / 'reset_tests.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=1))
