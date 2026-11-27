"""Exact degree-residue decomposition and an index-one coset plateau.

The dilated matrices are diagnostic monomial matrices, not binary windows.
"""

from __future__ import annotations

import json

import flint

from .gelfond import eqmat, sat_kernel, setup
from .persistence import embed


def run():
    n, s, ell = (6, 3, 47)
    _, cols, U = setup(n, 'tm')
    m = len(cols)
    bases = {}
    for L in (ell - 1, ell):
        B, k = sat_kernel(U, L)
        B = B.lll()
        H = B.transpose().hnf()
        require(
            all(abs(int(H[j, j])) == 1 for j in range(k)),
            'all((abs(int(H[j, j])) == 1 for j in range(k)))',
        )
        bases[L] = B
    previous = None
    for rem in range(s):
        L = s * ell + rem
        rows = []
        for phase in range(s):
            degree = (L - phase) // s
            for row in bases[degree].tolist():
                r = [0] * (m * (L + 1))
                for j in range(m):
                    for e in range(degree + 1):
                        r[j * (L + 1) + s * e + phase] = row[j * (degree + 1) + e]
                rows.append(r)
        B = flint.fmpz_mat(rows)
        E = eqmat([[s * u for u in row] for row in U], L)
        require((E * B.transpose()).is_zero(), '(E * B.transpose()).is_zero()')
        k = B.nrows()
        require(
            flint.nmod_mat(E.tolist(), 2147483647).rank() == E.ncols() - k,
            'flint.nmod_mat(E.tolist(), 2147483647).rank() == E.ncols() - k',
        )
        H = B.transpose().hnf()
        require(
            all(abs(int(H[j, j])) == 1 for j in range(k)),
            'all((abs(int(H[j, j])) == 1 for j in range(k)))',
        )
        G = flint.fmpq_mat(B * B.transpose())
        Gi = G.inv()
        target = n * (L + 1)
        odd = [i for i in range(k) if int(B[i, target]) % 2]
        min_odd_norm = min(G[i, i] for i in odd)
        base = bases[ell]
        base_odd = [i for i in range(base.nrows()) if int(base[i, n * (ell + 1)]) % 2]
        require(
            min_odd_norm
            == min(sum(int(x) ** 2 for x in base.tolist()[i]) for i in base_odd),
            'min_odd_norm == min((sum((int(x) ** 2 for x in base.tolist()[i])) for i in base_odd))',
        )
        idx = None
        if previous is not None:
            oldL, oldB = previous
            S = flint.fmpz_mat(
                [
                    embed(row, m, oldL, L, shift)
                    for shift in (0, 1)
                    for row in oldB.tolist()
                ]
            )
            C = flint.fmpq_mat(S * B.transpose()) * Gi
            require(
                all(x.q == 1 for row in C.tolist() for x in row),
                'all((x.q == 1 for row in C.tolist() for x in row))',
            )
            HC = flint.fmpz_mat([[int(x) for x in row] for row in C.tolist()]).hnf()
            nz = [row for row in HC.tolist() if any(row)]
            idx = abs(int(flint.fmpz_mat(nz).det()))
            require(idx == 1, 'idx == 1')
        f = m - n
        constants = flint.fmpz_mat(
            k, f, [B[i, (n + j) * (L + 1)] for i in range(k) for j in range(f)]
        )
        HC = constants.hnf()
        nz = [row for row in HC.tolist() if any(row)]
        constant_index = abs(int(flint.fmpz_mat(nz).det()))
        require(constant_index == 1, 'constant_index == 1')
        print(
            json.dumps(
                dict(
                    n=n,
                    original_word='tm',
                    dilation=s,
                    L=L,
                    source_degree=ell,
                    rank=k,
                    saturated=True,
                    two_sided_index=idx,
                    constant_index=constant_index,
                    odd_basis_min_norm_squared=str(min_odd_norm),
                    not_a_binary_window=True,
                )
            ),
            flush=True,
        )
        previous = (L, B)


def require(condition, message):
    if not condition:
        raise AssertionError(message)
