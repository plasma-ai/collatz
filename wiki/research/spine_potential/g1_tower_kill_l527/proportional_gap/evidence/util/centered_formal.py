"""First test: dyadically safe source-polynomial reductions across centers."""

from __future__ import annotations

import itertools

from flint import fmpq, fmpq_poly

from .exact import require
from .formal import mul_bank


def generators(n, shifts):
    a = fmpq_poly([0, 1])
    scale = a**45
    lo = min(0, *shifts)
    hi = max(0, max(shifts) + n - 1 + 10 * (2 * n - 1))
    A, B = ({0: 1024 * scale}, {0: fmpq_poly()})
    for i in range(hi):
        d = 10 + i
        g = (3 * (11 + i) + 9) // 10
        factor = a**d * fmpq(2) ** (-d - g)
        A[i + 1] = factor * A[i]
        B[i + 1] = factor * B[i] + scale * (1 - fmpq(2) ** (-g))
    for i in range(-1, lo - 1, -1):
        d = 10 + i
        g = (3 * (11 + i) + 9) // 10
        aa = A[i + 1] * fmpq(2) ** (d + g)
        bb = (B[i + 1] - scale * (1 - fmpq(2) ** (-g))) * fmpq(2) ** (d + g)
        if d >= 0:
            aa, ra = divmod(aa, a**d)
            bb, rb = divmod(bb, a**d)
            require(not ra and (not rb), 'exact obligation: not ra and (not rb)')
        else:
            aa *= a ** (-d)
            bb *= a ** (-d)
        A[i], B[i] = (aa, bb)
    rows = []
    labels = []
    for shift in shifts:
        for J in itertools.combinations(range(2 * n), n):
            row = [fmpq_poly() for _ in range(n + 1)]
            for perm in itertools.permutations(range(n)):
                sign = (-1) ** sum(
                    (perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
                )
                term = [fmpq_poly([sign])]
                for i in range(n):
                    ix = shift + i + 10 * J[perm[i]]
                    term = mul_bank(term, [B[ix], A[ix]])
                row = [x + y for x, y in zip(row, term)]
            common = fmpq_poly()
            for x in row:
                common = common.gcd(x)
            row = [x // common for x in row]
            rows.append(row)
            labels.append(dict(shift=shift, J=J))
    return (rows, labels)
