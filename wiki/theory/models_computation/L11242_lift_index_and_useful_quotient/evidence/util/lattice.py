"""First-test a full-matrix integral left inverse, including its actual norm."""

import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat

from . import schur as s


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def gram_schmidt(rows):
    star = []
    norm = []
    for row in rows:
        v = list(map(F, row))
        for old, n in zip(star, norm):
            mu = dot(row, old) / n
            v = [a - mu * b for a, b in zip(v, old)]
        star.append(v)
        norm.append(dot(v, v))
    return star, norm


def construct(cases):
    out = []
    for case in cases:
        j = case['J']
        word = case['word']
        if case['toric_saturation_index'] != 1:
            continue
        E, monos, _ = s.qd.reduced_generators(word, j + 1)
        A = s.qd.efficient_contacts(word, E, monos, 2 * j)
        B = s.block(A, range(2 * j), range(j))
        H, U = B.hnf(transform=True)
        s.need(
            s.block(H, range(j), range(j))
            == fmpz_mat([[int(i == h) for h in range(j)] for i in range(j)]),
            'primitive HNF',
        )
        L = s.block(U, range(j), range(2 * j))
        null = s.qd.kernel(B.transpose()).tolist()
        null = [list(map(int, row)) for row in null]
        star, norm = gram_schmidt(null)
        reduced = []
        for row in L.tolist():
            v = list(map(int, row))
            for b, g, n in reversed(list(zip(null, star, norm))):
                mu = dot(v, g) / n
                nearest = (mu + F(1, 2)).numerator // (mu + F(1, 2)).denominator
                v = [a - nearest * t for a, t in zip(v, b)]
            reduced.append(v)
        Li = fmpz_mat(reduced)
        identity = fmpz_mat([[int(i == h) for h in range(j)] for i in range(j)])
        s.need(Li * B == identity, 'entire integer left inverse')
        C = s.block(A, range(2 * j), range(j, 3 * j + 2))
        cost = Li * C
        projection = (
            fmpz_mat([[int(i == h) for h in range(2 * j)] for i in range(2 * j)])
            - B * Li
        )
        s.need(projection * B == fmpz_mat(2 * j, j), 'integral projection')
        adjacent = s.qd.kernel(projection * C)
        toric = -(cost * adjacent.transpose()).transpose()
        graph = fmpz_mat(
            [list(t) + list(c) for t, c in zip(toric.tolist(), adjacent.tolist())]
        )
        s.need(
            graph.hnf() == s.qd.kernel(A).hnf(), 'entire mixed integer kernel preserved'
        )
        l1_operator = max(
            sum(abs(int(cost[i, h])) for i in range(j)) for h in range(2 * j + 2)
        )
        quadratics = graph * E
        for c, quad in zip(adjacent.tolist(), quadratics.tolist()):
            s.need(
                sum(abs(int(x)) for x in quad)
                <= (371 + 2 * l1_operator) * sum(abs(int(x)) for x in c),
                'complete monomial coefficient lift price',
            )
        row = dict(
            J=j,
            word=word,
            hankel_abs=case['hankel_abs'],
            raw_left_norm=max(sum(abs(int(v)) for v in row) for row in L.tolist()),
            reduced_left_norm=max(sum(abs(int(v)) for v in row) for row in Li.tolist()),
            lift_operator_norm=max(
                sum(abs(int(v)) for v in row) for row in cost.tolist()
            ),
            lift_l1_operator_norm=l1_operator,
            quadratic_l1_payer=371 + 2 * l1_operator,
            complete_kernel_rank=graph.nrows(),
            reduced_left_inverse=reduced,
        )
        out.append(row)
    return out
