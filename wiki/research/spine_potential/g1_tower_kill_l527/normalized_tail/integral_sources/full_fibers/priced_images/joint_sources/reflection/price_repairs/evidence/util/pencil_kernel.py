"""A common left kernel of both coefficients certifies full-pencil content."""

from __future__ import annotations

import json
from math import gcd

from flint import fmpz_mat

from .checks import require


def run(n):
    J = 4 * (n - 1)
    lead, const = ([], [])
    p = 0
    total = 0
    for j in range(J + 1):
        a = (-1) ** (p % 2)
        total += (1 << j) * a
        lead.append(a)
        const.append(-a * total)
        p += 6 + j + j.bit_count() % 2
    M = [[seq[i + 3 * j] for i in range(n)] for seq in (lead, const) for j in range(n)]
    kernel, nullity = fmpz_mat(M).nullspace()
    basis = []
    for j in range(nullity):
        vec = [int(kernel[i, j]) for i in range(n)]
        common = gcd(*vec)
        vec = [x // common for x in vec]
        basis.append([[i, x] for i, x in enumerate(vec) if x])
    print(json.dumps(dict(n=n, nullity=nullity, basis=basis)), flush=True)


def pencil_kernel(n, maxdegree=3):
    J = 4 * (n - 1)
    lead, const = ([], [])
    p = total = 0
    for j in range(J + 1):
        a = (-1) ** (p % 2)
        total += (1 << j) * a
        lead.append(a)
        const.append(-a * total)
        p += 6 + j + j.bit_count() % 2
    for degree in range(1, maxdegree + 1):
        rows = []
        for ell in range(degree + 2):
            for j in range(n):
                row = [0] * ((degree + 1) * n)
                if ell <= degree:
                    row[ell * n : (ell + 1) * n] = [const[i + 3 * j] for i in range(n)]
                if ell > 0:
                    row[(ell - 1) * n : ell * n] = [lead[i + 3 * j] for i in range(n)]
                rows.append(row)
        ker, nullity = fmpz_mat(rows).nullspace()
        if nullity:
            vec = [int(ker[i, 0]) for i in range((degree + 1) * n)]
            common = gcd(*vec)
            vec = [x // common for x in vec]
            require(
                'pencil_kernel: all((sum((x * y for x, y in zip(row, vec))) == 0 for row in rows))',
                all((sum((x * y for x, y in zip(row, vec))) == 0 for row in rows)),
            )
            print(
                json.dumps(
                    dict(
                        kind='pencil_kernel',
                        n=n,
                        degree=degree,
                        nullity=nullity,
                        coefficients=[
                            vec[k * n : (k + 1) * n] for k in range(degree + 1)
                        ],
                    )
                ),
                flush=True,
            )
            return
    print(
        json.dumps(
            dict(kind='pencil_kernel', n=n, through_degree=maxdegree, nullity=0)
        ),
        flush=True,
    )
