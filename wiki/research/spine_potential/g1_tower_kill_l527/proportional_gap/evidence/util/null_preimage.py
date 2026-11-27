"""Compare the true zero-output sublattice with the descent lattice."""

from __future__ import annotations

import json
import math
import time

from flint import fmpz_mat

from .exact import require
from .weighted_source import build


def run(h):
    start = time.monotonic()
    S, Out, D, K = build(h, 4 * h + 4)
    images = S * Out
    H, T = images.hnf(transform=True)
    require(
        T * images == H and abs(int(T.det())) == 1,
        'Exact obligation: T * images == H and abs(int(T.det())) == 1',
    )
    relations = fmpz_mat(
        [
            [int(T[i, j]) for j in range(T.ncols())]
            for i in range(T.nrows())
            if not any(H[i, j] for j in range(H.ncols()))
        ]
    )
    basis = relations * S
    Z, transform = basis.lll(transform=True)
    require(
        transform * basis == Z and abs(int(transform.det())) == 1,
        'Exact obligation: transform * basis == Z and abs(int(transform.det())) == 1',
    )
    require(
        Z * Out == fmpz_mat(Z.nrows(), 2),
        'Exact obligation: Z * Out == fmpz_mat(Z.nrows(), 2)',
    )
    gram = Z * Z.transpose()
    cov = math.log2(abs(int(gram.det()))) / 2
    norms = [
        max(abs(int(Z[i, j])) for j in range(Z.ncols())).bit_length()
        for i in range(Z.nrows())
    ]
    rec = dict(
        h=h,
        rank=Z.nrows(),
        log2covol=round(cov, 2),
        mean_bits=round(cov / Z.nrows(), 2),
        min_lll_bits=min(norms),
        max_lll_bits=max(norms),
        seconds=round(time.monotonic() - start, 2),
    )
    print(json.dumps(rec), flush=True)
    return rec
