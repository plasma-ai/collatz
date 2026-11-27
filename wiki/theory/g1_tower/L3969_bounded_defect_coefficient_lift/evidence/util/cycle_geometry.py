# ruff: noqa: E402
"""Actual 3x-1 cycle control for the new real-lift geometry."""

from __future__ import annotations

import math

import uniform_lift as ul
from flint import fmpq_mat
from guards import require

Q = ul.Q
pc = ul.pc


def run(n):
    R = Q(8, 9)
    block = 8
    c = Q(4, 9)
    require(R ** (2 * block) < ul.q / ul.r, 'R ** (2 * block) < ul.q / ul.r')
    mu = [
        R ** (block * i * i) * (1 - R ** (block * (2 * i + 1))) / (1 - R)
        for i in range(6 * n + 20)
    ]
    require(
        all(
            (
                mu[i - 1] * mu[i + 1] < ul.q / ul.r * mu[i] ** 2
                for i in range(1, len(mu) - 1)
            )
        ),
        'all((mu[i - 1] * mu[i + 1] < ul.q / ul.r * mu[i] ** 2 for i in range(1, len(mu) - 1)))',
    )
    m, D = (4 * n, 2 * n)
    C = [[mu[k - j] for j in range(D + 1)] for k in range(m + 1, m + n + 1)]
    heads = [sum(mu[: m - j + 1]) for j in range(D + 1)]
    E = [[Q(1)] * (D + 1), [-1 - c * h for h in heads]]
    W = [2 + c * h for h in heads]
    cols = list(range(n - 1, 2 * n + 1))
    matrix = fmpq_mat([[row[j] for j in cols] for row in C + E])
    solution = matrix.solve(fmpq_mat([[0, 0]] * n + [[1, 0], [0, 1]]))
    rows = [[W[j] * solution[i, a] for a in range(2)] for i, j in enumerate(cols)]
    info = pc.image_data(C, E, 5)
    H = info['value']
    require(
        H == info['determinant'] and info['slope'] == 0,
        "H == info['determinant'] and info['slope'] == 0",
    )
    reduced, Z = pc.qh.jm.normalized_chart(rows, 5, H)
    minima = pc.qh.jm.lib.minima.certified_minima(reduced)
    forms = []
    for v in minima['vectors']:
        pair = [sum((x * y for x, y in zip(row, v))) for row in Z]
        g = math.gcd(*(int(x) for x in pair))
        pair = [x / g for x in pair]
        b = [Q(0)] * (D + 1)
        for i, j in enumerate(cols):
            b[j] = solution[i, 0] * pair[0] + solution[i, 1] * pair[1]
        require(
            all((not sum((x * y for x, y in zip(row, b))) for row in C)),
            'all((not sum((x * y for x, y in zip(row, b))) for row in C))',
        )
        charge = sum((abs(x) * w for x, w in zip(b, W)))
        clear = math.lcm(*(int(x.q) for x in b))
        ints = [int(x * clear) for x in b]
        cg = math.gcd(*ints)
        ints = [x // cg for x in ints]
        lifted = [sum((x * y for x, y in zip(row, ints))) for row in E]
        ic = math.lcm(*(int(x.q) for x in lifted))
        iv = [int(x * ic) for x in lifted]
        content = math.gcd(*iv)
        require(
            [Q(x, content) for x in iv] == pair, '[Q(x, content) for x in iv] == pair'
        )
        require(
            Q(ic, content) * sum((abs(x) * w for x, w in zip(ints, W))) == charge,
            'Q(ic, content) * sum((abs(x) * w for x, w in zip(ints, W))) == charge',
        )
        require(math.gcd(*ints) == 1, 'math.gcd(*ints) == 1')
        value = 5 * pair[0] + pair[1]
        if not value:
            require(
                pair in ([Q(1), Q(-5)], [Q(-1), Q(5)]),
                'pair in ([Q(1), Q(-5)], [Q(-1), Q(5)])',
            )
            forms.append(
                dict(
                    pair=list(map(str, pair)),
                    actual_zero=True,
                    charge_bits=ul.csk.mt.logq(charge),
                )
            )
        else:
            exactH = pc.qh.jm.v2q(value)
            require(
                Q(1 << exactH) <= abs(value) <= 5 * charge,
                'Q(1 << exactH) <= abs(value) <= 5 * charge',
            )
            forms.append(
                dict(actual_zero=False, H=exactH, gain=exactH - ul.csk.mt.logq(charge))
            )
    require(
        sum((f['actual_zero'] for f in forms)) == 1,
        "sum((f['actual_zero'] for f in forms)) == 1",
    )
    out = dict(n=n, H=H, forms=forms)
    return out
