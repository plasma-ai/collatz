"""Fixed-depth merger tests on the complete native binomial support panels."""
from collections import Counter
from itertools import combinations

from .blocks import block, require, v2
from .inverse_envelope import smaller_ancestor
from .native_floor_support import exact_word


def first_block(x, depth):
    native = block(x)
    n = x
    for i in range(native.t+1):
        if n < x:
            return 'ordinary', i
        if smaller_ancestor(n, x, depth) is not None:
            return 'merge', i
        if i < native.t:
            n = (3*n+1) >> v2(3*n+1)
    return 'survives', None


def checks(quick=False):
    expected = {2: (2, 0, 0), 4: (4, 0, 2), 8: (34, 2, 34),
                12: (449, 2, 473), 16: (6104, 1, 6765)}
    panels = []
    for m in ((2, 4, 8) if quick else (2, 4, 8, 12, 16)):
        counts, examples = Counter(), {}
        for positions in combinations(range(m), m//2):
            pos = set(positions)
            word = [1]*m+[2 if i in pos else 1 for i in range(m)]
            source = exact_word(word)['x']
            kind, edge = first_block(source, 8)
            counts[kind] += 1
            examples.setdefault(kind, dict(source=source, word=word, edge=edge))
        require(tuple(counts[k] for k in ('merge', 'ordinary', 'survives')) == expected[m],
                'complete binomial merger panel')
        panels.append(dict(m=m, depth=8, counts=dict(counts), examples=examples))
    require(first_block(2413528481791, 8)[0] == 'survives', 'retained depth-eight survivor')
    return panels
