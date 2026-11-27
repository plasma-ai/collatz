"""Primitive four-state relations and fully charged source-cycle corrections."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
import json
from pathlib import Path
import sys
import time

COMMON = (
    Path(__file__).resolve().parents[3]
    / 'L3721_timed_affine_source_grams/evidence/util'
)
sys.path.insert(0, str(COMMON))

from center_profiles import (
    orbit,
    lifted,
    evaluate,
    gram,
    minimum,
    combine,
    norm,
    mul,
    require,
    encode,
)


def determinant(points):
    (i, x), (j, y), (k, z) = points
    return (j - i) * (z - x) - (k - i) * (y - x)


def circuits(xs, labels):
    best = {}
    for indices in combinations(range(len(xs)), 4):
        points = [(i, xs[i]) for i in indices]
        coeff = [
            (-1) ** j * determinant(points[:j] + points[j + 1 :]) for j in range(4)
        ]
        content = gcd(*coeff)
        if not content:
            continue
        coeff = [m // content for m in coeff]
        if next(m for m in coeff if m) < 0:
            coeff = [-m for m in coeff]
        order = sum(m for m in coeff if m > 0)
        AA = sum(m * labels[i][0] for m, i in zip(coeff, indices))
        BB = sum(m * labels[i][1] for m, i in zip(coeff, indices))
        require(AA * xs[0] + BB == 0, 'same original integer in the circuit')
        kind = ('source' if AA else 'universal') + (
            '_even' if order % 2 == 0 else '_odd'
        )
        if kind in best and best[kind]['order'] <= order:
            continue
        require(
            sum(coeff) == sum(m * i for m, i in zip(coeff, indices)) == 0,
            'circuit balances multiplicity and time',
        )
        best[kind] = {
            'indices': indices,
            'coefficients': coeff,
            'order': order,
            'source_equation': [AA, BB],
        }
    return best


def sparse_minimum(F, vertices):
    """Exact symmetric elimination, preserving full correlation edges."""
    auto = Counter()
    for v, c in F.items():
        for w, d in F.items():
            auto[tuple(a - b for a, b in zip(v, w))] += c * d
    index = {v: i for i, v in enumerate(vertices)}
    G = {i: {i: Q(len(F) + 1)} for i in range(len(vertices))}
    zero = (0,) * len(vertices[0])
    for i, v in enumerate(vertices):
        for shift, c in auto.items():
            if shift == zero:
                continue
            w = tuple(a + b for a, b in zip(v, shift))
            if w in index:
                G[i][index[w]] = Q(c)
    records = []
    largest_degree = 0
    while len(G) > 1:
        v = min((i for i in G if i), key=lambda i: len(G[i]))
        row = G[v]
        pivot = row[v]
        require(pivot > 0, 'positive sparse Schur pivot')
        neighbors = sorted((j, c) for j, c in row.items() if j != v)
        largest_degree = max(largest_degree, len(neighbors))
        records.append((v, pivot, neighbors))
        for k, (i, ci) in enumerate(neighbors):
            for j, cj in neighbors[k:]:
                value = G[i].get(j, Q(0)) - ci * cj / pivot
                if value:
                    G[i][j] = G[j][i] = value
                else:
                    G[i].pop(j, None)
                    G[j].pop(i, None)
        for j, _ in neighbors:
            G[j].pop(v)
        del G[v]
    h = [Q(0)] * len(vertices)
    h[0] = Q(1)
    for v, pivot, neighbors in reversed(records):
        h[v] = -sum(c * h[j] for j, c in neighbors) / pivot
    H = {v: c for v, c in zip(vertices, h) if c}
    E = norm(H) + norm(mul(H, F))
    require(E == G[0][0], 'full sparse Schur energy including terminals')
    return E, h, largest_degree


def correction(xs, labels, circuit):
    positive, negative = [], []
    for i, m in zip(circuit['indices'], circuit['coefficients']):
        (positive if m > 0 else negative).extend([i] * abs(m))
    steps = list(zip(positive, negative))
    steps.sort(key=lambda ji: (ji[0] - ji[1] < 0, ji[0] - ji[1]))
    vertices = [(0, 0, 0)]
    current = (0, 0, 0)
    for k, (j, i) in enumerate(steps):
        current = (
            current[0] + j - i,
            current[1] + labels[j][0] - labels[i][0],
            current[2] + labels[j][1] - labels[i][1],
        )
        if k + 1 < len(steps):
            require(current[0] > 0, 'strictly positive internal time')
            vertices.append(current)
    require(
        current[0] == 0 and current[1] * xs[0] + current[2] == 0,
        'actual source closure',
    )
    # Deduplicate actual vertices; dependence after specialization is not a
    # second normalized coefficient. The first representative is retained.
    chosen, unfolded, seen = [], [], set()
    split = (len(vertices) - 1) // 2
    for position, v in enumerate(vertices):
        value = (v[0], v[1] * xs[0] + v[2])
        if value not in seen:
            chosen.append(v)
            unfolded.append(
                v if position <= split else tuple(a - b for a, b in zip(v, current))
            )
            seen.add(value)
    F = {(t, *label): 1 for t, label in enumerate(labels)}
    pp = [{v: 1} for v in chosen]
    qq = [evaluate(p, xs[0]) for p in pp]
    actualF = evaluate(F, xs[0])
    actual_vertices = [next(iter(p)) for p in qq]
    Eone, hone, degree_one = sparse_minimum(F, chosen)
    E0, h0, degree0 = sparse_minimum(F, unfolded)
    E1, h1, degree1 = sparse_minimum(actualF, actual_vertices)
    if len(chosen) <= 30:
        G0, _ = gram(F, [{v: 1} for v in unfolded])
        G1, _ = gram(actualF, qq)
        require(
            (E0, h0) == minimum(G0) and (E1, h1) == minimum(G1),
            'sparse and dense exact normal equations agree',
        )
    H = combine(qq, h1)
    prod = mul(H, evaluate(F, xs[0]))
    require(E1 == norm(H) + norm(prod), 'source cycle retains both complete norms')
    require(
        H[(0, 0)] == 1 and all(t > 0 for t, x in H if (t, x) != (0, 0)),
        'retained pointwise time-zero normalization',
    )
    scale = 1 << (len(xs) - 1)
    require(all(x % scale == 0 for t, x in H), 'ordinary integer spatial exponents')
    structure_checked = False
    if xs[0] == 65535:
        from long_cycle import adjacency, continuants

        L = len(chosen)
        require(L == len(vertices), 'deep circuit has no duplicate vertices')
        require(
            all(x >= 0 for t, x in actual_vertices),
            'deep circuit is an actual bidisk polynomial',
        )
        actual_edges = adjacency(actualF, actual_vertices)
        reference_edges = adjacency(F, unfolded)
        for k in range(L):
            expected = {(k - 1) % L: 1, (k + 1) % L: 1}
            require(
                actual_edges[k] == expected, 'entire odd circuit is the claimed cycle'
            )
            expected.pop(
                split + 1 if k == split else split if k == split + 1 else -1, None
            )
            require(
                reference_edges[k] == expected,
                'entire reference is the claimed two arms',
            )
        U = continuants(len(xs) + 1, {L - 1, L - 2})
        R, dR = U[L - 2]
        S, dS = U[L - 1]
        sign = (-1) ** L
        require(
            E1 == len(xs) + 1 - 2 * Q(R + sign, S),
            'continuant and sparse energies agree',
        )
        require(
            norm(H) == 1 - 2 * Q(dR * S - (R + sign) * dS, S * S),
            'envelope derivative equals expanded full multiplier norm',
        )
        require(E0 - E1 < 0, 'odd deep closure increases energy relative to both arms')
        structure_checked = True
    return {
        'directions': len(chosen) - 1,
        'reference_energy': E0,
        'actual_energy': E1,
        'paid_source_gain': E0 - E1,
        'multiplier_norm': norm(H),
        'product_norm': norm(prod),
        'one_arm_reference_energy': Eone,
        'one_arm_apparent_gain': Eone - E1,
        'largest_reference_elimination_degree': degree0,
        'largest_actual_elimination_degree': degree1,
        'deep_cycle_and_arms_checked': structure_checked,
        'bidisk': all(x >= 0 for t, x in actual_vertices),
        'last_h_time': max(t for t, x in H),
        'last_product_time': max(t for t, x in prod),
        'h': [[t, str(x // scale), str(v)] for (t, x), v in H.items()],
    }
