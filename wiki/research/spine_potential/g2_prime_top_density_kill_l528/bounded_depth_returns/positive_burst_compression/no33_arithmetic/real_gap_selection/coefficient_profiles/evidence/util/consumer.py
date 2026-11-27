"""Separate rational-prefix and finite-tail reproduction of the consumer."""

from fractions import Fraction as F
from flint import fmpz_mat
from core import require, degree
from periodic import construct, original_columns, prefix_data


def valuation2(x):
    if x == 0:
        return None
    a = abs(x.numerator)
    b = x.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def check():
    out = []
    for n, period in ((1, (0, 0, 1)), (2, (0, 1, 1)), (3, (1, 0, 1))):
        M = 18 * n
        d = 3 * n
        q = F(8, 9)
        z = F(128, 243)
        t = q**M * z
        bits, c, rows = construct(n, period, M)
        E, V, Acol, Bcol = original_columns(n, M, d, bits)
        more = [period[j % 3] for j in range(M + n + 6)]
        c = prefix_data(more)
        sums = []
        v = F(0)
        for j in range(M + n + 5):
            v += q ** (j * (j - 1) // 2 + c[j]) * z**j
            sums.append(v)
        pairs = []
        vchecks = []
        for R in rows:
            D = degree(R)
            rv = [
                sum((int(f[j]) * 8**j * 9 ** (D - j) for j in range(f.degree() + 1)))
                for f in R
            ]
            A = 3**E * sum((rv[k] * t**k * sums[M - k] for k in range(d + 1)), F(0))
            B = 3**E * sum((rv[k] * t**k for k in range(d + 1)), F(0))
            require(
                A.denominator == B.denominator == 1,
                "A.denominator == B.denominator == 1",
            )
            require(
                A == sum((rv[k] * Acol[k] for k in range(d + 1))),
                "A == sum((rv[k] * Acol[k] for k in range(d + 1)))",
            )
            require(
                B == sum((rv[k] * Bcol[k] for k in range(d + 1))),
                "B == sum((rv[k] * Bcol[k] for k in range(d + 1)))",
            )
            vv = [valuation2(B * sums[J] - A) for J in range(M + n + 1, M + n + 5)]
            require(
                all((x is None or x >= V for x in vv)),
                "all((x is None or x >= V for x in vv))",
            )
            vchecks.append(vv)
            pairs.append([int(A), int(B)])
        require(fmpz_mat(pairs).rank() == 2, "fmpz_mat(pairs).rank() == 2")
        out.append(
            dict(
                n=n,
                period=period,
                M=M,
                d=d,
                E=E,
                V=V,
                point_rows=len(rows),
                original_pair_rank=2,
                finite_prefix_valuations=vchecks,
            )
        )
    return out
