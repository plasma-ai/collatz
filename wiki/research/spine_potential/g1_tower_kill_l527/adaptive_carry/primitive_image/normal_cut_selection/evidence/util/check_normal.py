"""Direct small matrix checks of the normal-cut full-kernel identification."""

from __future__ import annotations

import carry_span as c
import combine
from common import require
from flint import fmpq_mat


def check():
    count = 0
    dimension_checks = 0
    profiles = []
    state = 12039
    for family in range(16):
        f = {}
        for j in range(32):
            state = (1103515245 * state + 12345) % (1 << 31)
            value = (state >> 16) % 9 - 4
            if family % 4 == 0:
                value = int(j in (4, 9, 16, 25)) * (1 << ((j + 1) // 4))
            elif family % 4 == 1:
                value = (1 << j) if j else 0
            elif family % 4 == 2:
                value = int(value == 0) * (1 << (j // 3))
            if value:
                f[j] = value
        normals = []
        for N in range(4, 31, 2):
            basis = c.module(f, N)
            n = N // 2
            matrix = fmpq_mat(
                [[f.get(k - i, 0) for i in range(n + 1)] for k in range(n + 1, N)]
            )
            nullity = n + 1 - matrix.rank()
            degrees = [c.degree(row) for row in basis]
            # Predictable degree gives the whole dimension, including defects.
            expected = sum(max(0, n - degree + 1) for degree in degrees)
            require(nullity == expected, 'nullity==expected')
            dimension_checks += 1
            if degrees != [n, n]:
                continue
            require(nullity == 2, 'nullity==2')
            polys = [[int(row[0][i]) for i in range(n + 1)] for row in basis]
            require(fmpq_mat(polys).rank() == 2, 'fmpq_mat(polys).rank()==2')
            for p in polys:
                require(
                    all(
                        sum(p[i] * f.get(k - i, 0) for i in range(n + 1)) == 0
                        for k in range(n + 1, N)
                    ),
                    'all(sum(p[i]*f.get(k-i,0) for i in range(n+1))==0 for k in range(n+1,N))',
                )
            weights = [2**i * 3 ** (n - i) for i in range(n + 1)]
            images = []
            for (P, B), p in zip(basis, polys):
                a = sum(x * w for x, w in zip(p, weights))
                b = sum(int(B[i]) * weights[i] for i in range(n + 1)) + a
                images.append((a, b))
            require(combine.det(*images) != 0, 'combine.det(*images)!=0')
            normals.append(n)
            count += 1
        profiles.append(dict(family=family, normal_degrees=normals))
    result = dict(
        direct_dimension_checks=dimension_checks,
        normal_full_kernel_checks=count,
        profiles=profiles,
    )
    return result
