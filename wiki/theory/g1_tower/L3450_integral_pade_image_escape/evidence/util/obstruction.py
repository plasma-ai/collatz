import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

sys.set_int_max_str_digits(0)

CHECKER = None


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def image(cs, D, L):
    mat = fmpz_mat([[cs[n - j] for n in range(D + 1, L)] for j in range(D + 1)])
    hh, tt = mat.hnf(transform=True)
    ids = [
        i for i in range(hh.nrows()) if not any((hh[i, j] for j in range(hh.ncols())))
    ]
    weights = [2**j * 3 ** (D - j) for j in range(D + 1)]
    pe = [sum((cs[n - j] * weights[n] for n in range(j, D + 1))) for j in range(D + 1)]
    vals = fmpz_mat(
        [
            [
                sum((int(tt[i, j]) * pe[j] for j in range(D + 1))),
                sum((int(tt[i, j]) * weights[j] for j in range(D + 1))),
            ]
            for i in ids
        ]
    )
    hh = vals.hnf()
    b = [
        [int(hh[i, j]) for j in range(2)]
        for i in range(hh.nrows())
        if any((hh[i, j] for j in range(2)))
    ]
    if len(b) != 2:
        return dict(rank=len(b))
    det = abs(b[0][0] * b[1][1] - b[1][0] * b[0][1])
    e = (det & -det).bit_length() - 1
    return dict(rank=2, odd=str(det // 2**e), exponent=e, basis=b)
