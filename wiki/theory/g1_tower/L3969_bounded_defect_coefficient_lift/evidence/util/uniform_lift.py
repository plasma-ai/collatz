# ruff: noqa: E402
"""Exact tests of a uniform real lift on arbitrary binary depth defects.

This tests the displayed analytic bounds, not an all-source short-vector
assertion. Every selected affine certificate pays its original coefficient
lift and full primitive content.
"""

from __future__ import annotations

import math
from time import monotonic

from flint import fmpq_mat
from guards import require
from morphic import csk, fast_setup

Q = csk.Q
pc = csk.pc
r = Q(2, 3)
t = Q(32, 81)
small = Q(27, 32)
q = t * t
c0, c1 = csk.cs
z1 = csk.zs[1]
theta = -c0 / c1


def constants():
    alpha = q / r
    tail = alpha**3 / 8 / (1 - alpha**3 / 2) + 8 * alpha**6 / (1 - 2 * alpha**4)
    S1 = Q(1, 2) + 2 * alpha
    S2 = alpha / 4 + 4 * alpha**3
    edge = 1 - S1 - tail
    middle = 1 - Q(3, 4) * S1 - S2 - tail
    require(min(edge, middle) > Q(1, 40), 'min(edge, middle) > Q(1, 40)')
    require(1 + S1 + S2 + tail < 3, '1 + S1 + S2 + tail < 3')
    require(
        2 * alpha + 4 * alpha**3 + 8 * alpha**6 / (1 - 2 * alpha**4) < 1,
        '2 * alpha + 4 * alpha ** 3 + 8 * alpha ** 6 / (1 - 2 * alpha ** 4) < 1',
    )
    require(c1 > -2 * c0, 'c1 > -2 * c0')
    require(
        sum((c * z for c, z in zip(csk.cs, csk.zs))) < sum(csk.cs),
        'sum((c * z for c, z in zip(csk.cs, csk.zs))) < sum(csk.cs)',
    )
    require(alpha**5 / 2 < Q(1, 1000), 'alpha ** 5 / 2 < Q(1, 1000)')
    require(c1 < 27 and z1 < Q(1, 20), 'c1 < 27 and z1 < Q(1, 20)')
    require(62 + 16 * csk.C7 * 29 < 100, '62 + 16 * csk.C7 * 29 < 100')
    require(4 * q / r < 1, '4 * q / r < 1')
    return dict(
        alpha=str(alpha),
        edge_margin=str(edge),
        middle_margin=str(middle),
        tail_upper=str(tail),
    )


def det_bound(f, k, N):
    mat = fmpq_mat([[f[k + i - j] for j in range(N)] for i in range(N)])
    value = mat.det()
    require(value > 0, 'value > 0')
    ratio = value / f[k] ** N
    require(Q(1, 40) ** N <= ratio <= Q(3) ** N, 'Q(1, 40) ** N <= ratio <= Q(3) ** N')
    return value


def solve(n, source_override=None, label='TM'):
    began = monotonic()
    k, m = (3 * n, 4 * n)
    f, _, s, bits = fast_setup(5 * n + 25)
    heads = [sum(f[: m - j + 1]) for j in range(2 * n + 1)]
    E = [[Q(27)] * (2 * n + 1), [35 + 16 * csk.C7 * h for h in heads]]
    W = [sum(col) for col in zip(*E)]
    C = [[f[m + i - j] for j in range(2 * n + 1)] for i in range(1, n + 1)]
    pivot = fmpq_mat([[C[i][j] for j in range(n + 1, 2 * n + 1)] for i in range(n)])
    rhs = fmpq_mat([[-C[i][n - 1], -C[i][n]] for i in range(n)])
    sol = pivot.solve(rhs)
    B = [[Q(0), Q(0)] for _ in range(2 * n + 1)]
    B[n - 1] = [Q(1), Q(0)]
    B[n] = [Q(0), Q(1)]
    for i in range(n):
        B[n + 1 + i] = [sol[i, 0], sol[i, 1]]
    require(
        all(
            (
                not sum((row[j] * B[j][a] for j in range(2 * n + 1)))
                for row in C
                for a in range(2)
            )
        ),
        'all((not sum((row[j] * B[j][a] for j in range(2 * n + 1))) for row in C for a in range(2)))',
    )
    image = [
        [sum((row[j] * B[j][a] for j in range(2 * n + 1))) for a in range(2)]
        for row in E
    ]
    determinant = fmpq_mat(image).det()
    denom_det = pivot.det()
    next_det = fmpq_mat(
        [[f[k + 1 + i - j] for j in range(n + 1)] for i in range(n + 1)]
    ).det()
    require(
        abs(determinant) == 432 * csk.C7 * next_det / denom_det,
        'abs(determinant) == 432 * csk.C7 * next_det / denom_det',
    )
    alpha = lambda j: csk.pc.qh.jm.v2q(f[j])
    H = 11 + (n + 1) * alpha(k + 1) - n * alpha(k)
    require(pc.qh.jm.v2q(determinant) == H, 'pc.qh.jm.v2q(determinant) == H')
    require(
        all((not x or pc.qh.jm.v2q(x) > 0 for row in B[n + 1 :] for x in row)),
        'all((not x or pc.qh.jm.v2q(x) > 0 for row in B[n + 1:] for x in row))',
    )
    require(
        all((pc.qh.jm.v2q(x) == 0 for x in image[0])),
        'all((pc.qh.jm.v2q(x) == 0 for x in image[0]))',
    )
    if n >= 2:
        det_bound(f, k, n)
        det_bound(f, k + 1, n + 1)
        require(
            f[k] / (2 * f[k - 1]) < Q(1, 1000), 'f[k] / (2 * f[k - 1]) < Q(1, 1000)'
        )
        require(
            all(
                (
                    sum((W[j] * abs(B[j][a]) for j in range(2 * n + 1))) < 110
                    for a in range(2)
                )
            ),
            'all((sum((W[j] * abs(B[j][a]) for j in range(2 * n + 1))) < 110 for a in range(2)))',
        )
        require(
            all((24 < x < 30 for x in image[0])), 'all((24 < x < 30 for x in image[0]))'
        )
    beta = image[1][0] / image[0][0]
    tau = determinant / image[0][0]
    require(beta > 0, 'beta > 0')
    inv = fmpq_mat(image).inv()
    lift = [
        [sum((B[i][a] * inv[a, j] for a in range(2))) for j in range(2)]
        for i in range(2 * n + 1)
    ]
    rows = [[W[i] * x for x in row] for i, row in enumerate(lift)]
    source = (16 * s - 19) * pow(27, -1, 1 << bits) % (1 << bits)
    if source_override is not None:
        source = source_override
    reduced, Z = pc.qh.jm.normalized_chart(rows, source % (1 << H), H)
    minima = pc.qh.jm.lib.minima.certified_minima(reduced)
    forms = []
    for v in minima['vectors']:
        pair = [sum((x * y for x, y in zip(row, v))) for row in Z]
        g = math.gcd(*(int(x) for x in pair))
        pair = [x / g for x in pair]
        coeff = [sum((x * y for x, y in zip(row, pair))) for row in lift]
        require(
            all((not sum((x * y for x, y in zip(row, coeff))) for row in C)),
            'all((not sum((x * y for x, y in zip(row, coeff))) for row in C))',
        )
        charge = sum((W[j] * abs(coeff[j]) for j in range(2 * n + 1)))
        model = abs(pair[0]) + abs((pair[1] - beta * pair[0]) / tau)
        if n >= 2:
            require(
                2 * model <= charge <= 250 * model, '2 * model <= charge <= 250 * model'
            )
        if source_override is not None and pair[0] * source + pair[1] == 0:
            forms.append(
                dict(
                    pair=list(map(str, pair)),
                    exact_zero=True,
                    charge_bits=csk.mt.logq(charge),
                )
            )
            continue
        record = csk.mr.paid_form(coeff, E, W, source, bits)
        require(Q(record['charge']) == charge, "Q(record['charge']) == charge")
        require(record['H'] < bits - 64, "record['H'] < bits - 64")
        record['root_negative'] = (
            Q(record['root']) < 0 if record['root'] is not None else None
        )
        record['exact_gain_positive'] = charge < 1 << record['H']
        record['content_bits'] = math.log2(int(record['content']))
        record['content_v2'] = csk.v2i(int(record['content']))
        record['coefficient_height_bits'] = math.log2(
            max((abs(int(x)) for x in record['b']))
        )
        if source_override is not None:
            require(
                Q(1 << record['H']) <= max(1, source_override) * charge,
                "Q(1 << record['H']) <= max(1, source_override) * charge",
            )
        forms.append(record)
    out = dict(
        n=n,
        k=k,
        H=H,
        label=label,
        source_override=source_override,
        lattice_only_control=source_override is not None,
        beta=str(beta),
        tau_log2=csk.mt.logq(abs(tau)),
        metric_center_gain=(H + csk.mt.logq(abs(tau))) / 2,
        balance_log2=csk.mt.logq(Q(minima['lambda2']) / Q(minima['lambda1'])),
        forms=forms,
        seconds=monotonic() - began,
    )
    return out


def paired_terms(bits, length):
    E = 0
    f = []
    for i in range(length):
        eps = bits[i // 2 % len(bits)] if i % 2 == 0 else 1 - bits[i // 2 % len(bits)]
        E += eps
        f.append(
            r**E
            * q ** (i * (i - 1) // 2)
            * sum((c * z**i for c, z in zip(csk.cs, csk.zs)))
        )
    return f
