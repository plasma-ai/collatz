"""Type-II simultaneous contact on the R=1 Thue theta decomposition.

q=2/3, z=4*q^12; S=Theta(q^2,z)+q^6(1+q)Theta(q^2,q^2*z)
 +q^6(1-q)F(q^2,q^2*z); original bank rho=(1-S)/128.
All heights include the full pullback and actual evaluated gcd.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd, lcm

from flint import fmpz_mat

from .checks import require


def tau(n):
    return n.bit_count() % 2


def v2(n):
    return (abs(n) & -abs(n)).bit_length() - 1 if n else None


def evaluate(coeffs, z):
    out = F(0)
    for c in reversed(coeffs):
        out = out * z + c
    return out


def source(cap):
    modulus = 1 << cap
    q = 2 * pow(3, -1, modulus) % modulus
    out = 0
    p = 0
    j = 0
    while p + j < cap:
        out = (out + pow(2, j, modulus) * pow(q, p, modulus)) % modulus
        p += 6 + j + tau(j)
        j += 1
    return out


def run(k, n):
    m = 3 * k
    contact = n + k + 1
    q = F(2, 3)
    z = 4 * q**12
    coefficients = [
        [q ** (2 * j * j) for j in range(contact + 1)],
        [q ** (2 * j * j + 2 * j) for j in range(contact + 1)],
        [(-1) ** tau(j) * q ** (2 * j * j + 2 * j) for j in range(contact + 1)],
    ]
    rows = []
    for seq in coefficients:
        for ell in range(n + 1, contact):
            row = [seq[ell - j] if ell >= j else F(0) for j in range(m + 1)]
            den = lcm(*(c.denominator for c in row))
            ir = [int(c * den) for c in row]
            common = gcd(*ir)
            rows.append([x // common for x in ir])
    matrix = fmpz_mat(rows)
    ker, nullity = matrix.nullspace()
    require('simultaneous: nullity >= 1', nullity >= 1)
    outcomes = []
    for t in range(nullity):
        B = [int(ker[j, t]) for j in range(m + 1)]
        common = gcd(*B)
        B = [x // common for x in B]
        require(
            'simultaneous: all((sum((x * y for x, y in zip(row, B))) == 0 for row in rows))',
            all((sum((x * y for x, y in zip(row, B))) == 0 for row in rows)),
        )
        As = [
            [
                sum((B[j] * seq[ell - j] for j in range(min(m, ell) + 1)))
                for ell in range(n + 1)
            ]
            for seq in coefficients
        ]
        be = evaluate(B, z)
        ac = sum(
            (
                c * evaluate(A, z)
                for c, A in zip((1, q**6 * (1 + q), q**6 * (1 - q)), As)
            )
        )
        u0, v0 = (-128 * be, be - ac)
        den = lcm(u0.denominator, v0.denominator)
        u, v = (int(u0 * den), int(v0 * den))
        common = gcd(u, v)
        require('simultaneous: common', common)
        u, v = (u // common, v // common)
        H = (abs(u) + abs(v)).bit_length()
        cap = max(4 * H + 128, 512)
        modulus = 1 << cap
        smod = source(cap + 7)
        require('simultaneous: (1 - smod) % 128 == 0', (1 - smod) % 128 == 0)
        rho = (1 - smod) // 128 % modulus
        residual = (u * rho + v) % modulus
        V = v2(residual)
        require('simultaneous: V is not None and V < cap', V is not None and V < cap)
        outcomes.append(
            dict(
                V=V,
                H=H,
                margin=V - H,
                positive=u * v >= 0,
                content_v2=v2(common),
                den_bits=den.bit_length(),
            )
        )
    print(
        json.dumps(
            dict(k=k, n=n, m=m, contact=contact, nullity=nullity, rows=outcomes)
        ),
        flush=True,
    )
