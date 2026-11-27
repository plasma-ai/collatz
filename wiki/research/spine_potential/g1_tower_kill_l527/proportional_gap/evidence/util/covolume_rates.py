"""Check the factorized valuation and ordinary leading rates, without LLL."""

from __future__ import annotations

import json
import math
from fractions import Fraction

from util.asymmetric_windows import expected, require
from util.covolume_index import addmono, logq, mulmono, normdiff


def mono(x, a):
    return [x[0] - 20 * x[1] * math.log2(a), x[0], -20 * x[1]]


def diff(x, y, a):
    q = normdiff(x, y, a)
    require(x[0] != y[0], 'Exact obligation: x[0] != y[0]')
    if x[1] == y[1]:
        require(
            abs(x[0] - y[0]) == 6 and a in (3, 5),
            'Exact obligation: abs(x[0] - y[0]) == 6 and a in (3, 5)',
        )
    return [logq(q), min(x[0], y[0]), -20 * max(x[1], y[1])]


def plus(x, y):
    return [a + b for a, b in zip(x, y)]


def source(m0, m1, M0, M1, a):
    q = (26, 1)
    zs = [(295, 11), (275, 10)]
    ms = [m0, m1]
    Ms = [M0, M1]
    N = sum((M - m for M, m in zip(Ms, ms)))
    e = (m0 - 1) * (m0 - 2) // 2 + (m1 - 1) * (m1 - 2) // 2 - 4 - N * (N + 5) // 2
    out = mono(
        addmono(mulmono(q, e), addmono(mulmono(zs[0], m0 - 1), mulmono(zs[1], m1 - 1))),
        a,
    )
    out = plus(
        out,
        diff(addmono(mulmono(q, m0 - 1), zs[0]), addmono(mulmono(q, m1 - 1), zs[1]), a),
    )
    us = [addmono(mulmono(q, -m), mulmono(z, -1)) for m, z in zip(ms, zs)]
    for m, M, z in zip(ms, Ms, zs):
        for K in range(m + 1, M + 1):
            w = addmono(mulmono(q, -K), mulmono(z, -1))
            out = plus(out, plus(diff(w, us[0], a), diff(w, us[1], a)))
    return out


def adjacent(h, m, d, a):
    q = (26, 1)
    z0 = (295, 11)
    z1 = (275, 10)
    out = source(m - d, m + d + 2, m + h, m + h, a)
    u = addmono(mulmono(q, -(m - d)), mulmono(z0, -1))
    v1 = addmono(mulmono(q, -(m + d + 1)), mulmono(z1, -1))
    v2 = addmono(mulmono(q, -(m + d + 2)), mulmono(z1, -1))
    for x, y in [(v1, u), (v2, u), (v2, addmono(u, q))]:
        out = plus(out, diff(x, y, a))
    for j in range(3):
        _, _, _, be, D, _ = expected(h, m, d + j)
        s2 = 20 * ((D + 19) // 20)
        sa = -20 * be
        out = plus(out, [s2 + sa * math.log2(a), s2, sa])
    return out


def run():
    values = []
    alpha = math.log2(3)
    for h in [60, 120, 180, 240]:
        m = 18 * h // 5
        D = h // 6
        adj = adjacent(h, m, -D, 3)
        values.append(adj[1])
        common = source(m + D, m + D + 1, m + h, m + h, 3)
        odd = common[0] - common[1] - alpha * common[2]
        E0 = expected(h, m, 0)[5]
        weight_cost = 20 * alpha * sum(expected(h, m, -D + j)[5] - E0 for j in range(3))
        gram = adj[0] - weight_cost
        K0 = (m - 2 * h) * (m - 2 * h + 21) // 2 + 10
        hybrid = adj[1] + 20 * (K0 + 10) * alpha + odd
        descent = 5 * alpha * (E0 - K0)
        lhs = hybrid - gram + descent
        print(
            json.dumps(
                dict(
                    h=h,
                    adjacent_v2=adj[1],
                    v2_error_per_h=(adj[1] - float(Fraction(111761, 225)) * h * h) / h,
                    common_odd_error_per_h=(odd - 40 * alpha * (5 / 6) ** 2 * h * h)
                    / h,
                    covol_residual_free_rate=lhs / (h * h),
                    covol_linear_error=(lhs - 53 / 3 * alpha * h * h) / h,
                )
            ),
            flush=True,
        )
    for i in range(2):
        require(
            Fraction(values[i + 2] - 2 * values[i + 1] + values[i], 2 * 60 * 60)
            == Fraction(111761, 225),
            'Exact obligation: Fraction(values[i + 2] - 2 * values[i + 1] + values[i], 2 * 60 * 60) == Fraction(111761, 225)',
        )
    print(json.dumps(dict(exact_quadratic_valuation_check=True)), flush=True)
