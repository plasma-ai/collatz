from __future__ import annotations

from math import gcd

from .core import det
from .harness import check
from .tails import data, raw_matrices


def run():
    rows = []
    d = [1 + (j + 2) // 3 for j in range(160)]
    g = [1] * 159
    S, T, E = data(d, g)
    for s in (1, 3, 10, 30):
        ds = d[s:]
        gs = g[s:]
        ss, tt, ee = data(ds, gs)
        for n in (2, 3, 4, 6, 8, 10):
            ids = [3 * j for j in range(2 * n - 1)]
            B = det(raw_matrices(ss, ee, ids, n, 3, 0))
            A = det(raw_matrices(ss, ee, ids, n, 3, 1)) - B
            c = gcd(A, B)
            A //= c
            B //= c
            D = sum(ss[ids[2 * i]] for i in range(n))
            check(
                all(
                    ss[ids[j + 1]] - ss[ids[j]] > ss[ids[j]] - ss[ids[j - 1]]
                    for j in range(1, len(ids) - 1)
                ),
                'convex odd-denominator clock',
            )
            check(A % 3 != 0 and B % 3 == 0, 'distinct 3-adic coefficient valuations')
            AA = A * 3 ** S[s]
            BB = A * E[s] + B * 2 ** T[s]
            check(gcd(AA, BB) == 1, 'primitive original-prefix pullback')
            shifted = [s + i for i in ids]
            b0 = det(raw_matrices(S, E, shifted, n, 3, 0))
            a0 = det(raw_matrices(S, E, shifted, n, 3, 1)) - b0
            gg = gcd(a0, b0)
            check(
                (a0 // gg, b0 // gg) == (AA, BB) or (a0 // gg, b0 // gg) == (-AA, -BB),
                'direct global determinant matches prefix pullback',
            )
            vl = n * tt[ids[n - 1]] - (n - 1) * tt[ids[n - 2]]
            V = n * T[shifted[n - 1]] - (n - 1) * T[shifted[n - 2]]
            check(T[s] + vl == V, 'prefix precision')
            rows.append(
                {
                    'start': s,
                    'n': n,
                    'local_V': vl,
                    'local_H': (abs(A) + abs(B)).bit_length(),
                    'global_V': V,
                    'global_H': (abs(AA) + abs(BB)).bit_length(),
                    'prefix_odd_gcd': gcd(AA, BB),
                }
            )
    return rows
