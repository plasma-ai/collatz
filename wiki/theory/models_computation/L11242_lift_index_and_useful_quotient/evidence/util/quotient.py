"""Pay a rank-two source-image lift in the entire mixed integer kernel."""

import importlib.util
import json
import math
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

from . import lattice as left

s, qd = left.s, left.s.qd


def l1(row):
    return sum(abs(int(x)) for x in row)


def as_fraction(x):
    return F(int(x.numerator), int(x.denominator))


def nearest(x):
    return (x + F(1, 2)).numerator // (x + F(1, 2)).denominator


def reduce_lift(row, zero, star, norms):
    v = list(map(int, row))
    for b, g, norm in reversed(list(zip(zero, star, norms))):
        m = nearest(left.dot(v, g) / norm)
        v = [a - m * t for a, t in zip(v, b)]
    return v


def gauss(rows, gram):
    u = [[1, 0], [0, 1]]
    rows = [list(map(int, row)) for row in rows]
    a, b, c = gram[0][0], gram[0][1], gram[1][1]
    count = 0
    while True:
        if c < a:
            rows.reverse()
            u.reverse()
            a, c = c, a
        m = nearest(b / a)
        if m == 0:
            break
        rows[1] = [x - m * y for x, y in zip(rows[1], rows[0])]
        u[1] = [x - m * y for x, y in zip(u[1], u[0])]
        c, b = c - 2 * m * b + m * m * a, b - m * a
        count += 1
        s.need(count < 10000, 'finite Gauss reduction')
    s.need(a > 0 and a <= c and 2 * abs(b) <= a, 'reduced rank-two metric')
    s.need(abs(u[0][0] * u[1][1] - u[0][1] * u[1][0]) == 1, 'same image lattice')
    return rows, [[a, b], [b, c]], u, count


def price(row, E, monos, word, j, endpoints):
    d, k = j + 1, 2 * j
    quad = [
        sum(int(a) * int(E[i, h]) for i, a in enumerate(row)) for h in range(E.ncols())
    ]
    linear = qd.lowering(quad, monos, word, d)
    value = sum(a * y for a, y in zip(linear, endpoints))
    aa = sum(linear[i] * 243**i * 128 ** (d - i) for i in range(d + 1))
    bb = sum(
        linear[i]
        * 128 ** (d - i)
        * sum(word[h] * 128**h * 243 ** (i - 1 - h) for h in range(i))
        for i in range(d + 1)
    )
    content = math.gcd(115 * aa, 251 * aa + 36 * 115 * bb)
    s.need(content != 0, 'nonzero image')
    pair = [115 * aa // content, (251 * aa + 36 * 115 * bb) // content]
    y0 = endpoints[0]
    original = 36 * ((y0 + 9) // 115) - 5
    pv = pair[0] * original + pair[1]
    s.need(content * pv == 36 * 128**d * value, 'same-source primitive pair')
    s.need(value % 128**k == 0, 'integer contact price')
    v2g = (content & -content).bit_length() - 1
    precision = 7 * (k + d) + 2 - v2g
    if pv:
        s.need(
            (abs(pv) & -abs(pv)).bit_length() - 1 >= precision, 'primitive precision'
        )
    return dict(
        mixed_l1=l1(row),
        quadratic_l1=l1(quad),
        linear_l1=l1(linear),
        useful=bool(value),
        content=str(content),
        precision=precision,
        primitive_pair=[str(x) for x in pair],
        primitive_value=str(pv),
        original=str(original),
        source=str(y0),
        mixed=list(map(int, row)),
        quadratic=quad,
        linear=linear,
    )


def inspect(word, j, inverse=None):
    d, k = j + 1, 2 * j
    E, monos, _ = qd.reduced_generators(word, d)
    A = qd.efficient_contacts(word, E, monos, k)
    kernel = qd.kernel(A)
    graph_metrics = None
    if inverse is not None:
        B = s.block(A, range(k), range(j))
        C = s.block(A, range(k), range(j, 3 * j + 2))
        L = fmpz_mat(inverse)
        s.need(
            L * B == fmpz_mat([[int(i == h) for h in range(j)] for i in range(j)]),
            'paid left inverse',
        )
        projector = (
            fmpz_mat([[int(i == h) for h in range(k)] for i in range(k)]) - B * L
        )
        adjacent = qd.kernel(projector * C)
        toric = -(L * C * adjacent.transpose()).transpose()
        graph = fmpz_mat(
            [list(t) + list(c) for t, c in zip(toric.tolist(), adjacent.tolist())]
        )
        s.need(graph.hnf() == kernel.hnf(), 'entire lifted lattice')
        graph_metrics = dict(
            max_adjacent_l1=max(l1(r) for r in adjacent.tolist()),
            max_graph_l1=max(l1(r) for r in graph.tolist()),
        )
    source = qd.source_matrix(word, d, monos)
    image3 = kernel * E * source.transpose()
    pairs = fmpz_mat(
        [
            [int(row[0]) // (115**2 * 128**d), int(row[1]) // (115 * 128**d)]
            for row in image3.tolist()
        ]
    )
    for a, b in zip(image3.tolist(), pairs.tolist()):
        s.need(
            a[0] == b[0] * 115**2 * 128**d
            and a[1] == b[1] * 115 * 128**d
            and a[2] == 0,
            'all source denominators paid',
        )
    h, transform = pairs.hnf(transform=True)
    s.need(h.rank() == 2, 'source rank two')
    lifts = s.block(transform, range(2), range(j + 2)) * kernel
    zero = (qd.kernel(pairs.transpose()) * kernel).lll()
    s.need(zero.nrows() == j, 'source-zero rank')
    zz = [[int(x) for x in row] for row in zero.tolist()]
    star, norms = left.gram_schmidt(zz)
    lifts = fmpz_mat([reduce_lift(row, zz, star, norms) for row in lifts.tolist()])
    Z, X = fmpq_mat(zero), fmpq_mat(lifts)
    projected = X - X * Z.transpose() * (Z * Z.transpose()).inv() * Z
    gram_q = projected * projected.transpose()
    gram = [[as_fraction(x) for x in row] for row in gram_q.tolist()]
    balanced, g, transform2, steps = gauss(lifts.tolist(), gram)
    paid = [reduce_lift(row, zz, star, norms) for row in balanced]
    radius_squared = sum(norms) / 4
    for i, row in enumerate(paid):
        s.need(
            F(sum(a * a for a in row)) <= g[i][i] + radius_squared,
            'complete Babai lift bound',
        )
    paid_mat = fmpz_mat(paid)
    s.need(A * paid_mat.transpose() == fmpz_mat(k, 2), 'exact paid contacts')
    all_rows = fmpz_mat(zz + paid)
    s.need(
        all_rows.hnf() == kernel.hnf(),
        'source quotient and zero lattice generate full kernel',
    )
    endpoints = qd.native(word)
    rows = [price(row, E, monos, word, j, endpoints) for row in paid]
    s.need(any(row['useful'] for row in rows), 'two images force a useful original row')
    original_rows = []
    for row in kernel.tolist():
        if any(fmpz_mat([row]) * E * source.transpose()):
            original_rows.append(price(row, E, monos, word, j, endpoints))
    return dict(
        J=j,
        word=word,
        graph_metrics=graph_metrics,
        image_index=str(abs(int(h[0, 0] * h[1, 1]))),
        quotient_gram=[[str(v) for v in row] for row in g],
        covering_radius_squared=str(radius_squared),
        gauss_steps=steps,
        max_zero_l1=max(l1(row) for row in zz),
        source_zero_basis=zz,
        paid_rows=rows,
        best_direct_l1=min(
            row['quadratic_l1'] for row in original_rows if row['useful']
        ),
        best_paid_l1=min(row['quadratic_l1'] for row in rows if row['useful']),
        endpoints=[str(y) for y in endpoints],
    )
