# ruff: noqa: E402
"""Exact common-kernel dyadic repair, retaining one original source.

All dyadic branches use the SAME convolution and thus the SAME leading
coefficient. This tests the repair of multiplying separate denominators.
It makes no claim about every coupled or morphic construction.
"""

from __future__ import annotations

import math

import csk
from guards import require

Q = csk.Q


def price_exact(B, A, s, bits, label):
    out = csk.price(B, A, s, bits, label)
    pair = [27 * B, 19 * B + 16 * (B + csk.C7 * A)]
    den = math.lcm(*(int(x.q) for x in pair))
    ints = [int(x * den) for x in pair]
    g = math.gcd(*ints)
    ints = [x // g for x in ints]
    norm = sum((abs(x) for x in ints))
    out.update(
        polynomial_degree=1,
        primitive_norm_bit_length=norm.bit_length(),
        exact_gain_negative=norm > 1 << out['prefix_H'],
    )
    require(math.gcd(*ints) == 1, 'math.gcd(*ints) == 1')
    return out


def fast_setup(count, multiplier=3, eta=1):
    """Closed grouped terms, cross-checked against the complete ordinary word.

    Compose whole runs and powers of 11010 exactly. This avoids computing
    every huge rational moment and is independent of the Gaussian grouping.
    """
    params = csk.mt.parameters(multiplier=multiplier)
    q, zs, cs = (params['q'], params['zs'], params['coeff'])
    R = Q(2, multiplier)
    comps, E = ([], 0)
    for i in range(count):
        E += csk.tm(i)
        comps.append(
            [R**E * c * q ** (i * (i - 1) // 2) * z**i for c, z in zip(cs, zs)]
        )
    f = [sum(row) for row in comps]
    bits = 7 + csk.pc.qh.jm.v2q(f[-1])
    mod = 1 << bits
    ca = multiplier**2 + 2 * multiplier + 8
    wa = multiplier**3
    A, C, t = (1, 0, 0)
    for i in range(count):
        d, N = (7 + 5 * i + csk.tm(i), 5 + i)
        deep_a = multiplier**d
        deep_c = (deep_a - 2**d) // (multiplier - 2)
        shallow_a = wa**N
        shallow_c = ca * (32**N - shallow_a) // (32 - wa)
        block_a = shallow_a * deep_a
        block_c = shallow_a * deep_c + 2 ** (d + 1) * shallow_c
        C = (block_a * C + eta * (1 << min(t, bits)) * block_c) % mod
        A = A * block_a % mod
        t += d + 1 + 5 * N
    require(t >= bits, 't >= bits')
    s = -C * pow(A, -1, mod) % mod
    grouped = -eta * (1 + R**7 * sum(f)) / (multiplier - 2)
    require(
        int(grouped.p) * pow(int(grouped.q), -1, mod) % mod == s,
        'int(grouped.p) * pow(int(grouped.q), -1, mod) % mod == s',
    )
    return (f, comps, s, bits)


def common(order, n, data):
    D = 2 * order * n
    M = 2 * D
    f, comps, s, bits = data
    rows = [
        [comps[order * (k - j) + rho][u] for j in range(D + 1)]
        for rho in range(order)
        for u in range(2)
        for k in range(M + 1, M + n + 1)
    ]
    b = csk.kernel(rows)
    require(
        all((sum((x * y for x, y in zip(row, b))) == 0 for row in rows)),
        'all((sum((x * y for x, y in zip(row, b))) == 0 for row in rows))',
    )
    heads = [sum(f[: order * (M - j + 1)]) for j in range(D + 1)]
    B = sum(b)
    A = sum((x * y for x, y in zip(b, heads)))
    ans = price_exact(B, A, s, bits, f'common m{order} n{n}')
    bc = math.lcm(*(int(x.q) for x in b))
    bi = [int(x * bc) for x in b]
    bg = math.gcd(*bi)
    ans['coefficient_gcd_after_division'] = math.gcd(*(x // bg for x in bi))
    require(
        ans['coefficient_gcd_after_division'] == 1,
        "ans['coefficient_gcd_after_division'] == 1",
    )
    ans.update(order=order, n=n, D=D, cut=order * (M + 1) - 1)
    ans['normalized_gain'] = ans['prefix_gain'] / ans['prefix_H']
    ans['first_residuals'] = [
        str(sum((b[j] * f[order * (M + n + 1 - j) + rho] for j in range(D + 1))))
        for rho in range(order)
    ]
    return ans
