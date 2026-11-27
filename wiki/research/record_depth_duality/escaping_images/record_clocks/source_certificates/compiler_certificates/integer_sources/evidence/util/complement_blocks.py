"""Exact complementary-block native source, affine ranks and primitive sparse rays.

The infinite probability law is proved analytically; the code checks its finite
construction on one integer, signs, complete endpoints and rank calculations.
"""

import random
from fractions import Fraction as Q
from functools import reduce
from math import factorial, gcd

from sympy import Matrix

from .filter_checks import R, cylinder, need
from .paid_filters import coefficients
from .positive_rays import fixtures, make_words


def build(kmax=6):
    rng = random.Random(378208)
    bits, affine, labels, plants = [], [], [], []
    variable = 0
    for k in range(1, kmax + 1):
        L, start = 2**k, len(bits)
        block, forms = [], []
        for _ in range(L):
            x = rng.randrange(2)
            block.extend([x, 1 - x])
            forms.extend([(variable, 1, 0), (variable, -1, 1)])
            variable += 1
        bits.extend(block + [1 - x for x in block])
        affine.extend(forms + [(j, -s, 1 - b) for j, s, b in forms])
        labels.extend([(k, 0)] * (2 * L) + [(k, 1)] * (2 * L))
        plants.append(dict(k=k, L=L, start=start, lag=2 * L, m=2 * L - 1))
    need('000' not in ''.join(map(str, bits)) and '111' not in ''.join(map(str, bits)),
         'complementary dimers retain both triple-avoidance guards')
    return bits, affine, labels, plants


def repetition_matrix(affine, c, u, v, m):
    rows, offsets = [], []
    for i in range(m):
        row, constant = {}, 0
        for start, mult in ((u, 1), (v, -1)):
            for j, coef in enumerate(c):
                var, sign, add = affine[start + i + j]
                row[var] = row.get(var, 0) + mult * coef * sign
                constant += mult * coef * add
        rows.append({key: val for key, val in row.items() if val})
        offsets.append(constant)
    return rows, offsets


def rank_check(affine, labels, c, u, v, m):
    d = len(c) - 1
    rows, offsets = repetition_matrix(affine, c, u, v, m)
    clean_segments, current, begin = [], None, 0
    for i in range(m + 1):
        if i == m:
            tag = None
        else:
            a = labels[u + i:u + i + d + 1]
            b = labels[v + i:v + i + d + 1]
            tag = (a[0], b[0]) if len(set(a)) == len(set(b)) == 1 else None
        if tag != current:
            if current is not None:
                clean_segments.append((begin, i))
            begin, current = i, tag
    for a, b in clean_segments:
        need(sum(bool(rows[i]) for i in range(a, b)) >= (b - a) // 2,
             'at least one parity of equations is nontrivial on each clean piece')
    counts = {}
    for row in rows:
        need(len(row) <= 2 * (d + 1), 'bounded support per equation')
        for j in row:
            counts[j] = counts.get(j, 0) + 1
    need(all(n <= 8 * (d + 1) for n in counts.values()), 'four occurrences per random bit in each compared window')
    cols = sorted(counts)
    mat = Matrix([[row.get(j, 0) for j in cols] for row in rows])
    rank = mat.rank()
    nnz = sum(bool(row) for row in rows)
    need(rank * 16 * (d + 1)**2 >= nnz, 'exact incidence-to-rank lower bound')
    return dict(c=c, u=u, v=v, m=m, nonzero_rows=nnz, rank=rank,
                clean_pieces=clean_segments, variables=len(cols))


def sparse_ray_checks():
    stored = fixtures()['positive_rays']
    words = make_words()
    rows = []
    for fixture in stored:
        support = [j for j, c in enumerate(fixture['c']) if c]
        weights = [fixture['c'][j] for j in support]
        J = len(support)
        bits = words[fixture['name']]
        system = Matrix([[bits[i + j + 1] - bits[i + j] for j in support] for i in range(fixture['m'])])
        need(system.rank() == J - 1 and system * Matrix(weights) == Matrix.zeros(fixture['m'], 1),
             'minimal one-dimensional positive kernel ray')
        need(reduce(gcd, weights) == 1, 'primitive integer normalization')
        need(max(weights) <= max(1, factorial(J - 1)), 'primitive vertex meets cofactor height bound')
        rows.append(dict(name=fixture['name'], m=fixture['m'], taps=J, max_weight=max(weights)))
    return rows


def check():
    bits, affine, labels, plants = build()
    g = cylinder(bits)
    vals = [g]
    for e in bits:
        need((-vals[-1]) % 8 == e, 'one original source throughout every planted block')
        vals.append((9 * vals[-1] + e) // 8)
    results = []
    fixed = coefficients()[:-1]
    for plant in plants:
        n, h, m = plant['start'], plant['lag'], plant['m']
        need(all(bits[n + i] + bits[n + h + i] == 1 for i in range(m + 1)),
             'variable two-tap output is exactly constant')
        A0 = vals[n] + vals[n + h]
        A1 = vals[n + 1] + vals[n + h + 1]
        need(8 * A1 == 9 * A0 + 1 and A1 > A0 > 0, 'positive integer output retains its native guard')
        need((A0 + 1) % 8**(m + 1) == 0, 'constant filtered word pays every native division')
        cp = R**n * (1 + R**h)
        floor = Q(8**(m + 1)) / cp - 1
        need(floor <= g, 'same source pays each changing filter')
        held = []
        for c in fixed:
            d = len(c) - 1
            if n + 1 + m + d > len(bits):
                continue
            s = [sum(c[j] * bits[n + i + j] for j in range(d + 1)) for i in range(m + 1)]
            if len(set(s)) == 1:
                held.append(c)
        results.append(dict(**plant, evaluation=str(cp), floor=str(floor),
                            normalized_source=A0, repeated_fixed_filters=held))
    need(not results[-1]['repeated_fixed_filters'], 'long planted repetition missed by every tested fixed filter')
    rank_rows = []
    selected = [(1,), (1, 1), (1, 0, 1), (1, -2, 1), (9, -8), (1, 1, -1, 1)]
    for c in selected:
        for u, v, m in ((0, 1, 64), (17, 23, 64), (120, 248, 64), (121, 248, 64)):
            rank_rows.append(rank_check(affine, labels, c, u, v, m))
    rays = sparse_ray_checks()
    need(len(bits) == 504 and len(plants) == 6 and len(rank_rows) == 24 and len(rays) == 40,
         'complete finite block, affine-rank and primitive-ray coverage')
    need((plants[-1]['start'], plants[-1]['lag'], plants[-1]['m']) == (248,128,127),
         'final changing-filter plant')
