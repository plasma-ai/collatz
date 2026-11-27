"""Exact first tests of the scalar determinant-content upper bound."""

from __future__ import annotations

import json
import math
import time

from util.scalar_profiles import Q, fmpq, fmpz_mat, scale


def strip(n, ps):
    n = abs(n)
    for p in ps:
        while n % p == 0:
            n //= p
    return n


def examine(h, a):
    st = time.monotonic()
    r = h - h // 6
    q = Q.monomial(26, a)
    beta = fmpq(a, 2)
    J = Q.ONE
    for n in (r, r - 1):
        for j in range(1, n + 1):
            J = Q.mul(J, a**j * Q.ONE - Q.monomial(26 * j))
    for k in range(1 - r, r + 1):
        J = Q.mul(J, Q.ONE - beta * Q.power(q, k))
    den = math.lcm(*(int(c.q) for c in Q.coords(J)))
    if not strip(den, (2, a)) == 1:
        raise ValueError('exact scalar obligation: strip(den, (2, a)) == 1')
    ci = math.gcd(*(int(c * den) for c in Q.coords(J)))
    ci = strip(ci, (2, a, 5))
    P = 1
    for n in (r // 10, (r - 1) // 10):
        for j in range(1, n + 1):
            P *= a ** (10 * j) - 2 ** (13 * j)
    mix = a - 2
    for j in range(1, r // 10 + 1):
        mix *= a ** (10 * j - 1) - 2 ** (13 * j - 1)
    for j in range(1, (r - 1) // 10 + 1):
        mix *= a ** (10 * j + 1) - 2 ** (13 * j + 1)
    G = 1
    for L in range(1, 2 * r + 1):
        G *= math.gcd(a ** (30 * L) - 1, 2 ** (3 * L) - 1) ** (2 * r // L)
    upper = P * mix * math.factorial(2 * r) ** 4 * G**4
    if not upper % ci == 0:
        raise ValueError('exact scalar obligation: upper % ci == 0')
    print(
        json.dumps(
            dict(
                h=h,
                a=a,
                r=r,
                content_bits=ci.bit_length(),
                content=str(ci),
                all_prime_divisibility=True,
                seconds=time.monotonic() - st,
            )
        ),
        flush=True,
    )


def multiplier_test(h, a):
    m = 18 * h // 5
    L = m - 2 * h
    K = L * (L + 21) // 2 + 10
    A, C, _, _ = Q.forms(h, m, 0, a)
    sc = scale(h, m, 0, a)
    A *= sc
    C *= sc
    AA = A / fmpq(a) ** K
    Z = Q.mul(C, Q.inv(AA))
    expected = Q.mul(Q.monomial(13 * L * L + 282 * L), Q.ONE - Q.monomial(-6))
    for c in Q.coords(Z - expected):
        if not (int(c.q) % a and int(c.p) % a == 0):
            raise ValueError(
                'exact scalar obligation: int(c.q) % a and int(c.p) % a == 0'
            )
    P = fmpz_mat(
        [[int(Q.project(Q.monomial(i + j))) for j in range(20)] for i in range(20)]
    )
    if not int(P.det()) % a:
        raise ValueError('exact scalar obligation: int(P.det()) % a')
    if not (13 * L * L + 282 * L - 6) % 20 not in (0, 3, 8, 11, 15, 16):
        raise ValueError(
            'exact scalar obligation: (13 * L * L + 282 * L - 6) % 20 not in (0, 3, 8, 11, 15, 16)'
        )
    print(
        json.dumps(
            dict(
                h=h,
                a=a,
                central_ratio_mod_a=True,
                pairing_determinant=str(P.det()),
                vertical_a_unit=True,
            )
        ),
        flush=True,
    )
