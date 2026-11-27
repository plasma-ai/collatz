"""Exact factorization of the three-source coefficient-basis determinant."""

from __future__ import annotations

import json

from flint import fmpq_mat

from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    det3,
    forms,
    inv,
    monomial,
    mul,
    polymul,
    power,
    require,
)


def norm(x):
    return abs(fmpq_mat([coords(mul(monomial(e), x)) for e in range(20)]).det())


def source_basis(m0, m1, M0, M1, a):
    q = monomial(26, a)
    zs = [monomial(295, a**11), monomial(275, a**10)]
    ms = [m0, m1]
    Ms = [M0, M1]
    N = sum((M - m for M, m in zip(Ms, ms)))
    require(min(ms) >= N + 2, 'Exact obligation: min(ms) >= N + 2')
    H = [ONE]
    for z, m, M in zip(zs, ms, Ms):
        for K in range(m + 1, M + 1):
            H = polymul(H, [-mul(power(q, -K), inv(z)), ONE])
    partial = []
    for z, m in zip(zs, ms):
        pp = [ZERO]
        for j in range(m + 1):
            pp.append(pp[-1] + mul(power(q, j * (j - 1) // 2), power(z, j)))
        partial.append(pp)
    rows = []
    for j in range(3):
        av = [mul(c, power(q, -(i + j) * (i + j + 1) // 2)) for i, c in enumerate(H)]
        rows.append(
            [sum(av, ZERO)]
            + [
                sum(
                    (mul(c, partial[s][ms[s] - i - j + 1]) for i, c in enumerate(av)),
                    ZERO,
                )
                for s in range(2)
            ]
        )
    return rows


def determinant_formula(m0, m1, M0, M1, a):
    q = monomial(26, a)
    z0 = monomial(295, a**11)
    z1 = monomial(275, a**10)
    ms = [m0, m1]
    Ms = [M0, M1]
    zs = [z0, z1]
    N = sum((M - m for M, m in zip(Ms, ms)))
    exponent = (
        (m0 - 1) * (m0 - 2) // 2 + (m1 - 1) * (m1 - 2) // 2 - 4 - N * (N + 5) // 2
    )
    answer = mul(power(q, exponent), mul(power(z0, m0 - 1), power(z1, m1 - 1)))
    answer = mul(answer, mul(power(q, m0 - 1), z0) - mul(power(q, m1 - 1), z1))
    u = [mul(power(q, -m), inv(z)) for m, z in zip(ms, zs)]
    for m, M, z in zip(ms, Ms, zs):
        for K in range(m + 1, M + 1):
            w = mul(power(q, -K), inv(z))
            answer = mul(answer, mul(w - u[0], w - u[1]))
    return answer


def adjacent_formula(h, m, d, a):
    q = monomial(26, a)
    z0 = monomial(295, a**11)
    z1 = monomial(275, a**10)
    J = determinant_formula(m - d, m + d + 2, m + h, m + h, a)
    u = mul(power(q, -(m - d)), inv(z0))
    v1 = mul(power(q, -(m + d + 1)), inv(z1))
    v2 = mul(power(q, -(m + d + 2)), inv(z1))
    coefficient = -mul(v1 - u, mul(v2 - u, v2 - mul(q, u)))
    return mul(J, coefficient)


def run():
    checks = 0
    for a in [3, 5]:
        for args in [
            (6, 6, 6, 6),
            (8, 9, 8, 9),
            (8, 9, 9, 9),
            (8, 9, 10, 10),
            (12, 11, 15, 14),
            (16, 19, 20, 23),
            (24, 24, 30, 30),
        ]:
            actual = det3(source_basis(*args, a))
            expected = determinant_formula(*args, a)
            require(
                actual == expected and actual,
                'Exact obligation: actual == expected and actual',
            )
            checks += 1
        for h, m, d in [(3, 12, -1), (4, 16, 0), (6, 22, -2), (6, 22, 2)]:
            ff = [forms(h, m, d + j, a) for j in range(3)]
            actual = det3([[f[0], *f[2]] for f in ff])
            expected = adjacent_formula(h, m, d, a)
            require(
                actual == expected and actual,
                'Exact obligation: actual == expected and actual',
            )
            checks += 1
        for args in [(12, 11, 15, 14), (16, 19, 20, 23)]:
            q = monomial(26, a)
            zs = [monomial(295, a**11), monomial(275, a**10)]
            old = det3(source_basis(*args, a))
            w = [mul(power(q, -(args[2 + s] + 1)), inv(zs[s])) for s in range(2)]
            for s in range(2):
                new = list(args)
                new[s] -= 1
                u = mul(power(q, -args[s]), inv(zs[s]))
                factor = -mul(u, mul(u - w[0], u - w[1]))
                require(
                    det3(source_basis(*new, a)) == mul(old, factor),
                    'Exact obligation: det3(source_basis(*new, a)) == mul(old, factor)',
                )
                checks += 1
    print(
        json.dumps(
            dict(stage='determinant_identities', checks=checks, multipliers=[3, 5])
        ),
        flush=True,
    )


if __name__ == '__main__':
    run()
