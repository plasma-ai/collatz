# ruff: noqa: E402
"""Exact replacements for floating cyclotomic tests; finite operator probes.

Cyclotomic ranks use Q[X]/Phi_d with exact rational polynomial arithmetic.
Modular operator ranks certify nonzero rational minors when full column rank.
Fixed-operator limitations are scoped on the linked research page.
"""

from __future__ import annotations

from flint import fmpq as Q, fmpq_poly as Poly
from guards import require


def phi(d):
    p = Poly([-1] + [0] * (d - 1) + [1])
    for e in range(1, d):
        if d % e == 0:
            p, rem = divmod(p, phi(e))
            require(not rem, 'not rem')
    return p


def inv(p, modulus):
    r0, r1, s0, s1 = (modulus, p % modulus, Poly([]), Poly([1]))
    while r1:
        q, rem = divmod(r0, r1)
        r0, r1, s0, s1 = (r1, rem, s1, s0 - q * s1)
    require(r0.degree() == 0, 'r0.degree() == 0')
    return s0 / r0[0] % modulus


def rank_field(rows, modulus):
    rows = [[x % modulus for x in row] for row in rows]
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[pivot], rows[rank] = (rows[rank], rows[pivot])
        unit = inv(rows[rank][col], modulus)
        rows[rank] = [x * unit % modulus for x in rows[rank]]
        for i in range(rank + 1, len(rows)):
            a = rows[i][col]
            if a:
                rows[i] = [(x - a * y) % modulus for x, y in zip(rows[i], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


def rank_mod(rows, p):
    rows = [[x % p for x in row] for row in rows]
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[pivot], rows[rank] = (rows[rank], rows[pivot])
        unit = pow(rows[rank][col], -1, p)
        rows[rank] = [x * unit % p for x in rows[rank]]
        for i in range(rank + 1, len(rows)):
            a = rows[i][col]
            if a:
                rows[i] = [(x - a * y) % p for x, y in zip(rows[i], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


def tm(n):
    return n.bit_count() % 2


def cyclotomic(n, m, defect):
    E = [0]
    for k in range(1, m + n + 1):
        E.append(E[-1] + tm(k))
    out = {}
    X = Poly([0, 1])
    for d in range(2, n + 1):
        modulus = phi(d)
        rows = [
            [
                X ** (k * j) * (Q(2, 3) ** E[k - j] if defect else 1) % modulus
                for j in range(n + 1)
            ]
            for k in range(m + 1, m + n + 1)
        ]
        out[d] = rank_field(rows, modulus)
    return dict(n=n, m=m, defect=defect, ranks=out)


def operators(J, K, noisy, p=1000000007):
    q = pow(2, 40, p) * pow(pow(3, 32, p), -1, p) % p
    r = 2 * pow(3, -1, p) % p
    columns = [(j, k) for j in range(J + 1) for k in range(K + 1)]
    length = max(3 * J, len(columns) + 2 * J)
    rows = [
        [
            pow(q, (k - j) * n + j * (j + 1) // 2, p)
            * (pow(r, tm(n - j), p) if noisy else 1)
            % p
            for j, k in columns
        ]
        for n in range(J, J + length)
    ]
    return dict(
        J=J,
        K=K,
        noisy=noisy,
        columns=len(columns),
        rows=length,
        modulus=p,
        rank=rank_mod(rows, p),
    )
