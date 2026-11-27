"""Primitive integer kernel via bounded-column HNF and intermediate LLL."""

import json, math, time
from flint import fmpz_mat
from .kernel import coeffs, kernel


def batched_kernel(cs, D, L, batch=8):
    B = fmpz_mat([[int(i == j) for j in range(D + 1)] for i in range(D + 1)])
    for start in range(D + 1, L, batch):
        stop = min(L, start + batch)
        A = fmpz_mat([[cs[k - j] for k in range(start, stop)] for j in range(D + 1)])
        H, U = (B * A).hnf(transform=True)
        keep = [
            i for i in range(H.nrows()) if all((H[i, j] == 0 for j in range(H.ncols())))
        ]
        C = U * B
        B = fmpz_mat([[C[i, j] for j in range(C.ncols())] for i in keep]).lll()
    rows = []
    for row in B.tolist():
        q = list(map(int, row))
        p = [sum((q[j] * cs[k - j] for j in range(k + 1))) for k in range(D + 1)]
        rows.append(p + q)
    return rows


CHECKER = None


def check(label, condition):
    if CHECKER is None:
        raise RuntimeError('evidence checker not initialized')
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)
