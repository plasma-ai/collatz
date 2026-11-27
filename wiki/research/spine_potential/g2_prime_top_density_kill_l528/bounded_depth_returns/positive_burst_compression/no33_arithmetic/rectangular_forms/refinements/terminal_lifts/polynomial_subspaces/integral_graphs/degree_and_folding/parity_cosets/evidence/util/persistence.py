"""Degree persistence: exact primal witnesses and exact half-coset certificates.

The half-coset certificate is an upper bound, not a closest-vector answer.
The reciprocal odd-witness norm is a certified lower bound.
"""

from __future__ import annotations

import time

import flint

from .audit_lattice import logq
from .gelfond import eqmat, sat_kernel, setup
from .odd_dual import run as odd_run


def embed(row, m, old, new, shift=0):
    out = [0] * (m * (new + 1))
    for j in range(m):
        for e in range(old + 1):
            out[j * (new + 1) + e + shift] = row[j * (old + 1) + e]
    return out


def run(n, name, L, previous=None):
    started = time.monotonic()
    _, cols, U = setup(n, name)
    m = len(cols)
    B, k = sat_kernel(U, L)
    B = B.lll()
    E = eqmat(U, L)
    require((E * B.transpose()).is_zero(), '(E * B.transpose()).is_zero()')
    H = B.transpose().hnf()
    require(
        all(abs(int(H[j, j])) == 1 for j in range(k)),
        'all((abs(int(H[j, j])) == 1 for j in range(k)))',
    )
    del H
    G = flint.fmpq_mat(B * B.transpose())
    Gi = G.inv()
    target = n * (L + 1)
    odds = [i for i in range(k) if int(B[i, target]) % 2]
    r2 = min((G[i, i] for i in odds), default=None)
    col = flint.fmpq_mat(k, 1, [B[i, target] for i in range(k)])
    real2 = (col.transpose() * Gi * col)[0, 0]
    out = dict(
        n=n,
        word=name,
        L=L,
        rank=k,
        original_equations_verified=True,
        saturated=True,
        odd_exists=bool(odds),
        real_e_projection_log2=logq(real2) / 2 if real2 else None,
    )
    if r2:
        out['coset_lower_log2'] = -1 - logq(r2) / 2
        out['odd_witness_norm_squared'] = str(r2)
    if previous is not None:
        oldL, oldB = previous
        require(oldL == L - 1, 'oldL == L - 1')
        S = flint.fmpz_mat(
            [embed(row, m, oldL, L, shift) for shift in (0, 1) for row in oldB.tolist()]
        )
        require((E * S.transpose()).is_zero(), '(E * S.transpose()).is_zero()')
        coeff = flint.fmpq_mat(S * B.transpose()) * Gi
        require(
            coeff * flint.fmpq_mat(B) == flint.fmpq_mat(S),
            'coeff * flint.fmpq_mat(B) == flint.fmpq_mat(S)',
        )
        require(
            all(x.q == 1 for row in coeff.tolist() for x in row),
            'all((x.q == 1 for row in coeff.tolist() for x in row))',
        )
        H = flint.fmpz_mat([[int(x) for x in row] for row in coeff.tolist()]).hnf()
        nz = [row for row in H.tolist() if any(row)]
        index = abs(int(flint.fmpz_mat(nz).det())) if len(nz) == k else None
        out['two_sided_index'] = str(index) if index else None
        out['two_sided_codimension'] = k - len(nz)
    del E
    cert = odd_run(n, name, L)
    if odds:
        out['coset_upper_log2'] = cert['dual_half_coset_log2_norm']
        out['coset_certificate_squared'] = cert['certificate_norm_squared']
        require(
            out['coset_lower_log2'] <= out['coset_upper_log2'] + 1e-10,
            "out['coset_lower_log2'] <= out['coset_upper_log2'] + 1e-10",
        )
    out['seconds'] = round(time.monotonic() - started, 2)
    return (out, (L, B))


def require(condition, message):
    if not condition:
        raise AssertionError(message)
