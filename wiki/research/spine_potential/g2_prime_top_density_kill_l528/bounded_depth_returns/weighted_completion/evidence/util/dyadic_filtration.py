"""Integral dyadic value fibers with full pair and coefficient costs.

Finite checks do not assert an infinite integer realization or an H2 supplier.
"""

from __future__ import annotations

from itertools import combinations
from math import gcd, log2

from flint import fmpz_mat
from util.literal_banks import int_kernel, primitive_report, v2


def need(c, msg):
    if not c:
        raise ArithmeticError(msg)


def free(n):
    n = abs(n)
    need(n != 0, 'nonzero coefficient')
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def run_bank(ob, meta):
    starts, hh, m = (meta['starts'], meta['refinements'], meta['m'])
    n = len(starts)
    T = max(starts) + m
    rows = [[1] * n] + [
        [ob.column(t, h, s)[2] for t, h in zip(starts, hh)] for s in range(m)
    ]
    K = int_kernel(rows, n)
    values = [ob.pair(starts, hh, g, m, T)[2] for g in K]
    columns = []
    for i in range(n):
        unit = [int(i == j) for j in range(n)]
        columns.append(ob.pair(starts, hh, unit, m, T))
    out = dict(
        starts=starts,
        refinements=hh,
        m=m,
        T=T,
        x0=str(ob.z0 - 1),
        period_row_bits=max(rows[1]).bit_length(),
        cases=[],
    )
    for L in (0, 8, 16, 32, 64, 128):
        coeff = int_kernel([values + [-(2**L)]], len(K) + 1)
        quotient_index = abs(int(fmpz_mat([c[:-1] for c in coeff]).det()))
        need(
            quotient_index == 2 ** max(0, L - v2(gcd(*values))),
            'exact dyadic filtration index',
        )
        basis = [
            [sum(w[k] * K[k][j] for k in range(len(K))) for j in range(n)]
            for w in coeff
        ]
        need(len(basis) == len(K), 'full congruence rank')
        for g in basis:
            need(
                all(sum((x * y for x, y in zip(g, r))) == 0 for r in rows),
                'all exact rows',
            )
            need(ob.pair(starts, hh, g, m, T)[2] % 2**L == 0, 'congruence')
        R = fmpz_mat(basis).lll()
        short = [[int(R[i, j]) for j in range(n)] for i in range(R.nrows())]
        candidates = short[:]
        for i, j in combinations(range(len(short)), 2):
            for sg in (-1, 1):
                candidates.append([x + sg * y for x, y in zip(short[i], short[j])])
        images = [list(ob.pair(starts, hh, g, m, T)[:2]) for g in basis]
        H = fmpz_mat(images).hnf()
        need(fmpz_mat(images).rank() == 2, 'rank two complete congruence image')
        determinant = abs(int(H[0, 0]) * int(H[1, 1]))
        need(determinant % 2 ** (T + L) == 0, 'contained in original precision lattice')
        image_index = determinant // 2 ** (T + L)
        rec = dict(
            L=L,
            candidate_count=len(candidates),
            image_dyadic_index_bits=v2(image_index),
            coefficient_lattice_index_bits=v2(quotient_index),
            zero_values=0,
            source_zero=0,
        )
        best = None
        cheapest = None
        for gamma in candidates:
            A, B, N = ob.pair(starts, hh, gamma, m, T)
            if not N:
                rec['zero_values'] += 1
                continue
            if not A:
                rec['source_zero'] += 1
                continue
            report = primitive_report(A, B, N, ob.z0, T)
            odd_g = gcd(A, B) // 2 ** v2(gcd(A, B))
            odd_N = abs(N) // 2 ** v2(N)
            need(odd_N % odd_g == 0, 'full odd cofactor divides terminal value')
            raw_triangle = sum(
                (abs(c) * (abs(col[0]) + abs(col[1])) for c, col in zip(gamma, columns))
            )
            need(abs(A) + abs(B) <= raw_triangle, 'full weighted column height')
            report.update(
                gamma=list(map(str, gamma)),
                value=str(N),
                value_v2=v2(N),
                coefficient_gcd=str(gcd(*gamma)),
                coefficient_l1_bits=log2(sum(map(abs, gamma))),
                coefficient_exterior_upper_bits=sum(log2(free(g)) for g in gamma if g),
                pair_dyadic_content_bits=v2(gcd(A, B)),
                pair_odd_content=str(odd_g),
                primitive_odd_value=str(odd_N // odd_g),
                weighted_triangle_surplus=T + v2(N) + log2(odd_g) - log2(raw_triangle),
                cancellation_bits=log2(raw_triangle) - log2(abs(A) + abs(B)),
            )
            if best is None or report['surplus'] > best['surplus']:
                best = report
            if (
                cheapest is None
                or report['coefficient_l1_bits'] < cheapest['coefficient_l1_bits']
            ):
                cheapest = report
        rec['best_attained'] = best
        rec['least_coefficient_attained'] = cheapest
        out['cases'].append(rec)
    return out
