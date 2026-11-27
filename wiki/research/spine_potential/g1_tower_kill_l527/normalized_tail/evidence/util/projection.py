from __future__ import annotations

from functools import reduce
from math import gcd

from .core import data, det
from .harness import check
from .sampling import sampled_cert


def run():
    rows = []
    for family, step in [('h3', 3), ('irregular', 2)]:
        d = [
            1 + (j + 2) // 3 if family == 'h3' else 2 + j + (j.bit_count() % 2)
            for j in range(100)
        ]
        S, T, E = data(d, [1] * 99)
        for n in (2, 3, 4, 6, 8, 10):
            ids = [step * j for j in range(2 * n - 1)]
            D = 3 ** S[ids[-1]]
            Z = [
                [E[ids[i + j]] * 3 ** (S[ids[-1]] - S[ids[i + j]]) for j in range(n)]
                for i in range(n)
            ]
            N = [[Z[i][j] - Z[i][0] for j in range(1, n)] for i in range(n)]
            c = [
                (-1) ** i * det([r[:] for j, r in enumerate(N) if j != i])
                for i in range(n)
            ]
            k = reduce(gcd, c, 0)
            z = [x // k for x in c]
            for j in range(n - 1):
                check(sum(z[i] * N[i][j] for i in range(n)) == 0, 'cofactor kernel')
            A = D * sum(z)
            B = sum(z[i] * Z[i][0] for i in range(n))
            h = gcd(A, B)
            A //= h
            B //= h
            old = sampled_cert(S, T, E, ids)
            pair = (int(old['A']), int(old['B']))
            check(pair == (A, B) or pair == (-A, -B), 'primitive cofactor projection')
            rows.append(
                {
                    'family': family,
                    'n': n,
                    'kernel_height_bits': max(abs(x) for x in z).bit_length(),
                    'projection_gcd_bits': h.bit_length(),
                    'primitive_H': old['H'],
                    'V': old['V'],
                }
            )
    return rows
