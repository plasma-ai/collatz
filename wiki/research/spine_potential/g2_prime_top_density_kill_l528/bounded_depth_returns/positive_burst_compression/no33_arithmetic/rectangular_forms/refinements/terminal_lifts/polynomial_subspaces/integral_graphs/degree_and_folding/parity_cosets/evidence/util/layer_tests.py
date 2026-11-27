"""Test the constant-image drop and the proposed short-torsion first test."""

from __future__ import annotations

import math

import flint

from .audit_lattice import gs_squares, logq
from .gelfond import sat_kernel, setup


def run(n, name, L):
    c, cols, U = setup(n, name)
    B, k = sat_kernel(U, L)
    B = B.lll()
    f = len(cols) - n
    constants = flint.fmpz_mat(
        k, f, [B[i, (n + a) * (L + 1)] for i in range(k) for a in range(f)]
    )
    HC = constants.hnf()
    rows = [row for row in HC.tolist() if any(row)]
    index = abs(int(flint.fmpz_mat(rows).det())) if len(rows) == f else None
    G = flint.fmpq_mat(B * B.transpose())
    lower_sq = min(gs_squares(G))
    h = 2 ** (n * n // 4)
    no_short_exact = lower_sq**2 > B.ncols() ** 2 * 2 ** (n * n)
    return dict(
        n=n,
        word=name,
        L=L,
        rank=k,
        const_rank=len(rows),
        const_index=str(index) if index is not None else None,
        const_index_bits=index.bit_length() if index else None,
        odd_exists=any(int(B[i, n * (L + 1)]) % 2 for i in range(k)),
        lower_sup_log2=(logq(lower_sq) - math.log2(B.ncols())) / 2,
        proposed_log2_h=n * n / 4,
        no_vectors_at_proposed_height=bool(no_short_exact),
        all_basis_euclidean_below_cutoff=bool(
            max(G[i, i] for i in range(k)) ** 2 <= 2 ** (n * n)
        ),
        short_LLL_rows=sum(max(abs(int(x)) for x in row) <= h for row in B.tolist()),
    )


def require(condition, message):
    if not condition:
        raise AssertionError(message)
