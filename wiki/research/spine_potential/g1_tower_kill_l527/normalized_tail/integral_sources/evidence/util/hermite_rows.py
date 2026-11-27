"""Degree-ordered integral HNF is exact but does not repair the paid height."""

from checks import require
import json
from pathlib import Path
from flint import fmpz_mat
from source import reset_source, pair_record


def run(D):
    L = 19 * D // 10 + 1
    c = reset_source('ramp', 4, 1, L + 2 * D + 100)
    M = fmpz_mat([[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)])
    H, U = M.transpose().hnf(transform=True)
    K = fmpz_mat(
        [
            [int(U[i, j]) for j in range(D + 1)]
            for i in range(D + 1)
            if not any((H[i, j] for j in range(H.ncols())))
        ]
    )
    Z = K.hnf()
    rows = [
        pair_record([int(Z[i, j]) for j in range(D + 1)], c, D, L, 1)
        for i in range(Z.nrows())
    ]
    chars = [r for r in rows if not r['zero_image'] and r['A'][D] % 3]
    return dict(
        D=D,
        hnf_bits=max((abs(int(x)).bit_length() for x in Z)),
        char_margin=max((r['paid_margin'] for r in chars), default=None),
        pivot_entries=[
            str(next((Z[i, j] for j in range(Z.ncols()) if Z[i, j])))
            for i in range(Z.nrows())
        ],
    )
