"""Value-zero variable normal classes and their exact Abel price.

All computations use native actual shortcut paths, their complete primitive
contact kernels, q=0, and endpoint increments.  The full determinant factors
are checked before all row-content divisions.  No infinite price bound is
asserted by these finite tests.
"""

from checks import require
import json
from fractions import Fraction as Q
from math import gcd, log2
from flint import fmpz_mat, fmpq_mat, fmpq
from arithmetic import kernel_lattice, rows, dot
from arithmetic import path


def ratdet(mat):
    a = fmpq_mat([[fmpq(Q(v).numerator, Q(v).denominator) for v in row] for row in mat])
    x = a.det()
    return Q(int(x.p), int(x.q))


def test(y0, g, sign, h, K):
    ys, par, e, O = path(y0, g, sign, h + K + 4)
    t = [h + 1 - i for i in range(h + 1)]
    weights = [2**i * g ** O[n] for i, n in enumerate(t)]
    W = [1] * (h + 1)
    D = []
    for j in range(K):
        W = [z * (1 if par[n + j] else g) for z, n in zip(W, t)]
        D.append([z * e[n + j] for z, n in zip(W, t)])
    raw = [weights] + D
    contents = [gcd(*row) for row in raw]
    primitive = [[x // c for x in row] if c else row for row, c in zip(raw, contents)]
    L = rows(fmpz_mat(kernel_lattice(primitive, h + 1)).lll())
    require(
        "all((all((dot(row, z) == 0 for row in raw)) for z in L))",
        all((all((dot(row, z) == 0 for row in raw)) for z in L)),
    )
    X = [Q(2**j * y, g ** O[j]) for j, y in enumerate(ys)]
    s = [ys[n] for n in t]
    normal = None
    full = None
    if K == h - 1:
        H = [[X[i + j + 2] - X[i + j + 1] for j in range(h)] for i in range(h)]
        detH = ratdet(H)
        actual = int(fmpz_mat([weights, s] + D).det())
        factor = Q(
            (-1) ** (h * (h + 1) // 2) * g ** (h * (h - 1) // 2 + sum(O[1 : h + 2])),
            2 ** (h * h - h + 1),
        )
        require("actual == factor * detH", actual == factor * detH)
        normal = bool(detH)
        if normal:
            require(
                "len(L) == 1 and dot(L[0], s) != 0", len(L) == 1 and dot(L[0], s) != 0
            )
            cof = [
                (-1) ** i * int(fmpz_mat([row[:i] + row[i + 1 :] for row in raw]).det())
                for i in range(h + 1)
            ]
            full = gcd(*cof)
            cof = [z // full for z in cof]
            require(
                "L[0] == cof or L[0] == [-z for z in cof]",
                L[0] == cof or L[0] == [-z for z in cof],
            )
    records = []
    for beta in L:
        require("gcd(*beta) == 1", gcd(*beta) == 1)
        S = dot(beta, s)
        require("S % 2 ** K == 0", S % 2**K == 0)
        if not S:
            continue
        charge = Q(S, 2**K)
        gamma = list(reversed([z * v for z, v in zip(beta, weights)]))
        require("sum(gamma) == 0", sum(gamma) == 0)
        R = [sum(gamma[t:]) for t in range(1, h + 1)]
        increments = [X[K + t + 1] - X[K + t] for t in range(1, h + 1)]
        exact = sum((r * d for r, d in zip(R, increments))) / 2 ** (h + K + 1)
        require("exact == charge", exact == charge)
        terms = [abs(r * d) / 2 ** (h + K + 1) for r, d in zip(R, increments)]
        price = sum(terms)
        lo, hi = (min((X[n + K] for n in t)), max((X[n + K] for n in t)))
        old = (hi - lo) * sum(map(abs, gamma)) / 2 ** (h + K + 2)
        require(
            "price >= abs(charge) and price <= old",
            price >= abs(charge) and price <= old,
        )
        records.append(
            dict(
                charge=str(charge),
                abel_price=str(price),
                old_price=str(old),
                gain=float(old / price),
                log2_price=log2(price.numerator) - log2(price.denominator),
                primitive_beta=beta,
                weighted_prefix_l1=str(sum(map(abs, R))),
            )
        )
    records.sort(key=lambda x: Q(x["abel_price"]))
    return dict(
        source=y0,
        g=g,
        sign=sign,
        h=h,
        K=K,
        normal=normal,
        kernel_rank=len(L),
        source_nonzero_rows=len(records),
        row_contents=contents,
        full_cofactor_gcd=full,
        best=records[0] if records else None,
    )


def main():
    paths = [
        (3, 3, 1),
        (7, 3, 1),
        (27, 3, 1),
        (77031, 3, 1),
        (1, 3, 1),
        (5, 3, -1),
        (1, 5, 1),
        (14743768, 5, 1),
    ]
    for y, g, s in paths:
        for h in range(1, 15):
            print(json.dumps(test(y, g, s, h, h - 1)), flush=True)
    for arg in (
        (27, 3, 1, 20, 12),
        (77031, 3, 1, 40, 30),
        (5, 3, -1, 12, 6),
        (1, 5, 1, 12, 6),
        (14743768, 5, 1, 24, 12),
    ):
        print(json.dumps(test(*arg)), flush=True)


if __name__ == "__main__":
    main()
