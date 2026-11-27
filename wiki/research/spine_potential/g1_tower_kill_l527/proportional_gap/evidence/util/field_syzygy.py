"""Exact zero-image syzygies, normal forms, and actual cyclic controls."""

from __future__ import annotations

import itertools
import math

from flint import fmpq

from .core import vp
from .exact import require
from .field_descent import ONE, ZERO, inv, monomial, mul, power, project


def product_roots(nodes):
    out = [ONE]
    for node in nodes:
        nxt = [ZERO] * (len(out) + 1)
        for j, c in enumerate(out):
            nxt[j] -= mul(c, node)
            nxt[j + 1] += c
        out = nxt
    return out


def metrics(poly):
    den = math.lcm(*(int(c.q) for v in poly for c in v))
    raw = [[int(v[k] * den) for k in range(20)] for v in poly]
    content = math.gcd(*(c for row in raw for c in row))
    prim = [[c // content for c in row] for row in raw]
    return dict(
        denominator_v2=vp(den, 2),
        denominator_bits=den.bit_length(),
        content_bits=content.bit_length(),
        primitive_norm_bits=sum(abs(c) for row in prim for c in row).bit_length(),
    )


def run(h, L, a=3, eta=1):
    N = 2 * h
    m = 5 * h + 2 * L
    require(m >= N + L, 'Exact obligation: m >= N + L')
    r = monomial(26, a)
    c = monomial(295, a**11)
    z = [c, c * fmpq(a, 2)]
    sourceh = fmpq(a, 2) ** 10
    node = lambda k, s: mul(power(r, -k), inv(z[s]))
    H = product_roots([node(k, s) for s in range(2) for k in range(m + 1, m + h + 1)])
    low = product_roots([node(m, s) for s in range(2)])
    high = product_roots([node(m + h + 1, s) for s in range(2)])
    partial = []
    for s in range(2):
        ss = [ZERO]
        for k in range(m + 1):
            ss.append(ss[-1] + mul(power(r, k * (k - 1) // 2), power(z[s], k)))
        partial.append(ss)
    data = []
    for j in range(L + 1):
        av = [mul(hc, power(r, -(i + j) * (i + j + 1) // 2)) for i, hc in enumerate(H)]
        A = sum(av, ZERO)
        B = [
            sum((mul(ac, partial[s][m - i - j + 1]) for i, ac in enumerate(av)), ZERO)
            for s in range(2)
        ]
        C = (B[0] - sourceh * B[1] + sourceh * A) * fmpq(eta, a**10)
        data.append((A, B[0], B[1], C))
    det = ZERO
    for permutation in itertools.permutations(range(3)):
        sign = (-1) ** sum(
            permutation[i] > permutation[j] for i in range(3) for j in range(i + 1, 3)
        )
        term = ONE
        for component in range(3):
            term = mul(term, data[permutation[component]][component])
        det += sign * term
    alpha2 = (N + 2) * (N + 3) // 2
    beta00 = N * (m + 11) - m * (m + 21) // 2
    beta11 = (N + 1) * (m + 10) - m * (m + 19) // 2
    det_order = min(vp(v.p, a) - vp(v.q, a) for v in det if v)
    require(
        det_order == alpha2 + beta00 + beta11,
        'Exact obligation: det_order == alpha2 + beta00 + beta11',
    )
    syzygies = []
    for j in range(L - 2):
        U = [ZERO] * (j + 4)
        for k in range(3):
            U[j + k] += low[k]
            U[j + k + 1] -= mul(power(r, N + j + 3), high[k])
        for component in range(4):
            require(
                not sum((mul(uc, data[k][component]) for k, uc in enumerate(U)), ZERO),
                'Exact obligation: not sum((mul(uc, data[k][component]) for k, uc in enumerate(U)), ZERO)',
            )
        syzygies.append(U)
    remainder_metrics = []
    for degree in range(3, L + 1):
        U = [ZERO] * degree + [ONE]
        for d in range(degree, 2, -1):
            if not U[d]:
                continue
            syz = syzygies[d - 3]
            factor = mul(U[d], inv(syz[d]))
            for k in range(d + 1):
                U[k] -= mul(factor, syz[k])
        require(
            all(not v for v in U[3:]), 'Exact obligation: all((not v for v in U[3:]))'
        )
        for component in range(4):
            require(
                sum((mul(U[k], data[k][component]) for k in range(3)), ZERO)
                == data[degree][component],
                'Exact obligation: sum((mul(U[k], data[k][component]) for k in range(3)), ZERO) == data[degree][component]',
            )
        den = math.lcm(*(int(c.q) for v in U[:3] for c in v))
        require(den & den - 1 == 0, 'Exact obligation: den & den - 1 == 0')
        remainder_metrics.append(dict(degree=degree, **metrics(U[:3])))
    rec = dict(
        h=h,
        L=L,
        m=m,
        a=a,
        eta=eta,
        syzygy_count=len(syzygies),
        source_rank=3,
        source_determinant_a_order=det_order,
        first_syzygy=metrics(syzygies[0]),
        last_syzygy=metrics(syzygies[-1]),
        remainders=remainder_metrics,
    )
    return rec


def controls():
    out = []
    for a, eta, d, g in ((3, -1, 2, 1), (5, 1, 2, 3)):
        q = fmpq(2) ** (d + g) / a**d
        reset = 1 / q
        require(
            eta * (1 - fmpq(2) ** (-g)) == 4 * (1 - reset),
            'Exact obligation: eta * (1 - fmpq(2) ** (-g)) == 4 * (1 - reset)',
        )
        H = [-1 / q, fmpq(1)]
        m = 12
        for j in range(4):
            A = sum(H)
            B = sum(
                H[i] * sum((1 - q) * q**k for k in range(m - i - j + 1))
                for i in range(2)
            )
            require(A == B, 'Exact obligation: A == B')
            for e in range(20):
                require(
                    project(monomial(e) * A) == project(monomial(e) * B),
                    'Exact obligation: project(monomial(e) * A) == project(monomial(e) * B)',
                )
        out.append(dict(a=a, eta=eta, bank=1, rank=1, root_escape=False))
