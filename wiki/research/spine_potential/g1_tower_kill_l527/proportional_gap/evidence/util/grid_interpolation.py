"""Exact, denominator-paid interpolation of the mixed A-dependent graph.

Rebuilds finite source values; no cached output or external inputs are used.
"""

import json
import math
import sys
import time

from flint import fmpq, fmpq_mat, fmpz_mat
from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    forms,
    inv,
    log2int,
    monomial,
    mul,
    power,
    require,
)
from util.covolume_dual import logq
from util.mixed_congruences import awayden, shift, short_U


def lognorm(x):
    mat = fmpq_mat([coords(mul(monomial(e), x)) for e in range(20)])
    return logq(abs(mat.det()))


def cheight(x):
    den = math.lcm(*(int(c.q) for c in coords(x)))
    nums = [int(c * den) for c in coords(x)]
    return log2int(max([den, *map(abs, nums)]))


def clearing_index(xs, a):
    # Dual of {v in Z^20: v M in Z^(20 len(xs))} is Z^20 + M Z^k.
    maps = [fmpq_mat([coords(mul(monomial(e), x)) for e in range(20)]) for x in xs]
    den = math.lcm(*(int(c.q) for M in maps for c in M.entries()))
    rows = [[den * int(i == j) for j in range(20)] for i in range(20)]
    rows += [[int(M[i, j] * den) for i in range(20)] for M in maps for j in range(20)]
    HH = fmpz_mat(rows).hnf()
    H = fmpz_mat([[HH[i, j] for j in range(20)] for i in range(20)])
    index = den**20 // abs(int(H.det()))
    require(index * abs(int(H.det())) == den**20, 'exact denominator lattice index')
    away = index
    for p in (2, a):
        while away % p == 0:
            away //= p
    return log2int(away)


def interpolate(nodes, values, beta):
    ds = list(values)
    coefficients = [ds[0]]
    for order in range(1, len(nodes)):
        ds = [
            mul(ds[j + 1] - ds[j], inv(nodes[j + order] - nodes[j]))
            for j in range(len(ds) - 1)
        ]
        coefficients.append(ds[0])
    out = coefficients[-1]
    for j in range(len(nodes) - 2, -1, -1):
        out = coefficients[j] + mul(beta - nodes[j], out)
    return out, coefficients


def run(h, a):
    start = time.monotonic()
    m = 18 * h // 5
    D = h // 6
    r = h - D
    q = monomial(26, a)
    z = monomial(295, a**11)
    beta = ONE * fmpq(a, 2)
    ks = list(range(1 - r, r + 1))
    nodes = [power(q, -k) for k in ks]
    cs, us = zip(*(shift(k, q, z) for k in ks))
    C, cc = interpolate(nodes, cs, beta)
    U, uc = interpolate(nodes, us, beta)
    den = ONE
    for j in range(1, len(ks)):
        den = mul(den, ONE - power(q, j))
    NC = mul(den, C)
    NU = mul(den, U)
    for v in [NC, NU, *[mul(den, x) for x in cc], *[mul(den, x) for x in uc]]:
        require(
            awayden(v, a) == 1, 'one grid factorial clears every Newton coefficient'
        )
    product = ONE
    for k in ks:
        product = mul(product, ONE - mul(beta, power(q, k)))
    pi = inv(product)
    checks = 0
    for delta in range(-D, D + 2):
        A, _, (B0, B1), _ = forms(h, m, delta, a)
        value = mul(den, B1) - mul(NC, B0) - mul(NU, A)
        require(
            awayden(mul(value, pi), a) == 1,
            'global mixed product with all multiplicities',
        )
        checks += 1
    print(
        json.dumps(
            dict(
                h=h,
                a=a,
                r=r,
                checks=checks,
                factorial_away_log=lognorm(den)
                + 20 * sum(j for j in range(1, len(ks))) * math.log2(a),
                exact_common_denominator_away_log=clearing_index([C, U], a),
                C_height=cheight(C),
                U_height=cheight(U),
                numerator_C_height=cheight(NC),
                numerator_U_height=cheight(NU),
                denominator_height=cheight(den),
                common_product_away_denominator=awayden(product, a),
                seconds=time.monotonic() - start,
            )
        ),
        flush=True,
    )


def compressed_run(h, a, step):
    start = time.monotonic()
    m = 18 * h // 5
    D = h // 6
    r = h - D
    q = monomial(26, a)
    z = monomial(295, a**11)
    beta = ONE * fmpq(a, 2)
    fs = [forms(h, m, delta, a) for delta in range(-D, D + 2)]
    for residue in range(step):
        ks = [k for k in range(1 - r, r + 1) if k % step == residue]
        cs = []
        us = []
        for k in ks:
            char = ONE if k % 2 == 0 else mul(monomial(3), power(q, (k - 1) // 2))
            cs.append(mul(power(beta, 2 * k - 12), char))
            us.append(short_U(k, q, z, beta, cs[-1]))
        C, cc = interpolate([power(q, -k) for k in ks], cs, beta)
        U, uc = interpolate([power(q, -k) for k in ks], us, beta)
        den = ONE
        for j in range(1, len(ks)):
            den = mul(den, ONE - power(q, step * j))
        NC = mul(den, C)
        NU = mul(den, U)
        require(
            awayden(NC, a) == awayden(NU, a) == 1,
            'compressed paid interpolation is integral away 2a',
        )
        prod = ONE
        for k in ks:
            prod = mul(prod, ONE - mul(beta, power(q, k)))
        pi = inv(prod)
        for A, _, (B0, B1), _ in fs:
            require(
                awayden(mul(mul(den, B1) - mul(NC, B0) - mul(NU, A), pi), a) == 1,
                'compressed full-product congruence retains every multiplicity',
            )
        print(
            json.dumps(
                dict(
                    stage='compressed',
                    h=h,
                    a=a,
                    step=step,
                    residue=residue,
                    nodes=len(ks),
                    factorial_away_log=lognorm(den)
                    + 20 * step * sum(range(1, len(ks))) * math.log2(a),
                    exact_common_denominator_away_log=clearing_index([C, U], a),
                    C_height=cheight(C),
                    U_height=cheight(U),
                    numerator_C_height=cheight(NC),
                    numerator_U_height=cheight(NU),
                    denominator_height=cheight(den),
                    seconds=time.monotonic() - start,
                )
            ),
            flush=True,
        )


if __name__ == '__main__':
    h = int(sys.argv[1])
    a = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    run(h, a)
    compressed_run(h, a, 1)
    compressed_run(h, a, 2)
