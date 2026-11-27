"""Exact binary branch identities and full-price terminal truncation tests."""

from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd

from .checks import require


def tau(j):
    return j.bit_count() % 2


def run():
    for R in range(1, 7):
        L = 1 << R
        for n in range(8 * L):
            m, r = divmod(n, L)
            require('branch: tau(n) == tau(m) ^ tau(r)', tau(n) == tau(m) ^ tau(r))
            require(
                'branch: n * n == L * L * m * m + 2 * L * r * m + r * r',
                n * n == L * L * m * m + 2 * L * r * m + r * r,
            )
        p = [0]
        for j in range(L):
            p.append(p[-1] + 6 + j + tau(j))
        exponent = p[L - 1]
        denominator = 3**exponent
        numerator = sum(((1 << j + p[j]) * 3 ** (exponent - p[j]) for j in range(L)))
        require(
            'branch: (numerator - denominator) % 128 == 0',
            (numerator - denominator) % 128 == 0,
        )
        u = denominator
        v = (numerator - denominator) // 128
        require(
            'branch: gcd(u, v) == 1 and u > 0 and (v > 0)',
            gcd(u, v) == 1 and u > 0 and (v > 0),
        )
        V = p[L] + L - 7
        H = (u + v).bit_length()
        require('branch: p[L] == L * L // 2 + 6 * L', p[L] == L * L // 2 + 6 * L)
        require(
            'branch: p[L - 1] == L * L // 2 + 5 * L - 5 - R % 2',
            p[L - 1] == L * L // 2 + 5 * L - 5 - R % 2,
        )
        print(
            json.dumps(
                dict(
                    kind='terminal_truncation',
                    R=R,
                    L=L,
                    V=V,
                    H=H,
                    margin=V - H,
                    p_last=exponent,
                )
            ),
            flush=True,
        )
    q = F(2, 3)
    for m in range(50):
        p_even = 2 * m * m + 12 * m
        p_odd = 2 * m * m + 14 * m + 6 + tau(m)
        require(
            'branch: p_even == sum((6 + j + tau(j) for j in range(2 * m)))',
            p_even == sum((6 + j + tau(j) for j in range(2 * m))),
        )
        require(
            'branch: p_odd == sum((6 + j + tau(j) for j in range(2 * m + 1)))',
            p_odd == sum((6 + j + tau(j) for j in range(2 * m + 1))),
        )
        require(
            'branch: 2 * q ** (6 + tau(m)) == q ** 6 * (1 + q + (1 - q) * (-1) ** tau(m))',
            2 * q ** (6 + tau(m)) == q**6 * (1 + q + (1 - q) * (-1) ** tau(m)),
        )
    print(json.dumps(dict(kind='parity_decomposition', cases=50)), flush=True)
