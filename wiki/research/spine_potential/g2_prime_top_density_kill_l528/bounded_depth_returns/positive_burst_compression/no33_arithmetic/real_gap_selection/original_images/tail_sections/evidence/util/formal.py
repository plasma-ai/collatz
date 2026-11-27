"""Formal first jets and exact long-jet scalar ideals."""

from __future__ import annotations

import math
from arithmetic import fmpz_mat, mask_bits, phi_bits, require
from lattice import construct


def exponents(n, bits):
    ph = phi_bits(n, bits)
    o = [n * n - k * k // 4 for k in range(2 * n + 1)]
    ex = [
        [o[k] + ph[i - k] - o[2 * i] - ph[-i] for k in range(2 * n + 1)]
        for i in range(1, n + 1)
    ]
    require(all(v >= 0 for row in ex for v in row), 'normalized exponents')
    return ph, o, ex


def inverse_bottom(n, ex):
    A0 = fmpz_mat([[int(row[2 * j] == 0) for j in range(1, n + 1)] for row in ex])
    require(A0.det() == 1, 'unimodular bottom chart')
    iq = A0.inv()
    require(all(v.denominator == 1 for v in iq.entries()), 'integral bottom inverse')
    return fmpz_mat([[int(iq[i, j]) for j in range(n)] for i in range(n)])


def identity_checks():
    counts = []
    for n in (2, 3, 4):
        count = 0
        for mask in range(1 << (3 * n - 1)):
            bits = mask_bits(n, mask)
            ph, o, ex = exponents(n, bits)
            inverse = inverse_bottom(n, ex)
            A1 = fmpz_mat(
                [[int(row[2 * j] == 1) for j in range(1, n + 1)] for row in ex]
            )
            a, b = bits[7 * n], bits[7 * n + 1]
            level = ph[1 - n] + a
            column = 2 * n if not a else (2 * n - 1 if b else 2 * n - 2)
            sign = 1 if not a else -1
            chars = []
            for free in [0] + list(range(1, 2 * n, 2)):
                C0 = fmpz_mat([[int(row[free] == 0)] for row in ex])
                C1 = fmpz_mat([[int(row[free] == 1)] for row in ex])
                for shift in (0, 1):
                    U0 = -inverse * C0 if not shift else fmpz_mat(n, 1)
                    U1 = -inverse * (C1 + A1 * U0) if not shift else -inverse * C0
                    jet = [[0, 0] for _ in range(2 * n + 1)]
                    jet[free][shift] = 1
                    for j in range(n):
                        jet[2 * j + 2] = [int(U0[j, 0]), int(U1[j, 0])]
                    for row in ex:
                        for e in (0, 1):
                            require(
                                sum(jet[k][e - v] for k, v in enumerate(row) if v <= e)
                                == 0,
                                'every formal equation through order one',
                            )
                    for k in range(2 * n + 1):
                        for e in (0, 1):
                            require(
                                not jet[k][e] or o[k] + e + ph[n + 1 - k] >= level,
                                'formal termwise tail order',
                            )
                    actual = 0
                    for k in range(2 * n + 1):
                        e = level - o[k] - ph[n + 1 - k]
                        if 0 <= e <= 1:
                            actual += jet[k][e]
                    chi = sign * jet[column][0]
                    require(actual == chi, 'character on full formal first-jet basis')
                    chars.append(chi)
                    if free == 2 * n - 1 and shift == 0:
                        require(
                            abs(chi) == 1
                            and max(sum(map(abs, j)) for j in jet) <= 3 * n + 1,
                            'primitive near-terminal formal section and height',
                        )
                    count += 1
            require(any(abs(c) == 1 for c in chars), 'primitive formal character')
        counts.append(count)
    require(counts == [192, 2048, 20480], 'complete formal enumeration')


def long_jet(n, bits, K, free=0):
    _, _, ex = exponents(n, bits)
    inverse = inverse_bottom(n, ex)
    jets = [[0] * (K + 1) for _ in range(2 * n + 1)]
    jets[free][0] = 1
    for e in range(K + 1):
        rhs = [
            -int(row[free] == e)
            - sum(
                jets[2 * j][e - row[2 * j]]
                for j in range(1, n + 1)
                if 0 < row[2 * j] <= e
            )
            for row in ex
        ]
        for j in range(n):
            jets[2 * j + 2][e] = sum(int(inverse[j, i]) * rhs[i] for i in range(n))
    return jets


def scalar_ideal(n, mask, t):
    bits = mask_bits(n, mask)
    jets = long_jet(n, bits, 2 * n)
    rows, _ = construct(n, bits, t)
    if not rows:
        return 0
    heads = [int(R[0][n * n]) for R in rows]
    E = fmpz_mat(
        [
            [
                int(R[k][n * n - k * k // 4 + e]) - heads[j] * jets[k][e]
                for k in range(2 * n + 1)
                for e in range(2 * n + 1)
            ]
            for j, R in enumerate(rows)
        ]
    )
    H, U = E.hnf(transform=True)
    require(
        U * E == H and abs(int(U.det())) == 1, 'complete integral jet constraint HNF'
    )
    zero = [i for i in range(H.nrows()) if all(H[i, j] == 0 for j in range(H.ncols()))]
    scalars = [sum(int(U[i, j]) * heads[j] for j in range(len(rows))) for i in zero]
    return math.gcd(*scalars)


def scalar_checks(quick=False):
    for mask, t, g in (
        (1, 12, 0),
        (1, 13, 1),
        (1024, 13, 0),
        (1024, 14, 1),
        (1025, 12, 0),
        (1025, 13, 1),
        (1171, 12, 3),
        (1171, 13, 1),
    ):
        require(
            scalar_ideal(4, mask, t) == g, 'specified long-jet obstruction or repair'
        )
    if not quick:
        values = [scalar_ideal(4, mask, 12) for mask in range(2048)]
        require(
            values.count(0) == 6 and values.count(3) == 5 and values.count(1) == 2037,
            'complete order-four scalar-ideal census',
        )
