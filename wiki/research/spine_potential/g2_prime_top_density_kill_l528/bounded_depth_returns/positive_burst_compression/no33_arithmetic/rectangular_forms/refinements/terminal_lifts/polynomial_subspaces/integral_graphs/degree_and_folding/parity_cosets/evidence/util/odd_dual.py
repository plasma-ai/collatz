"""Certified lower bounds for every odd vector from a dual half-coset.

This is only a certificate in the lower-bound direction.  Babai produces
an element of the coset, never a claim of its exact minimum.
"""

from __future__ import annotations

import math

import flint

from .audit_lattice import logq
from .gelfond import eqmat, sat_kernel, setup


def nearest(q):
    return (2 * int(q.p) + int(q.q)) // (2 * int(q.q))


def run(n, name, L, representative=False):
    _, cols, U = setup(n, name)
    B, k = sat_kernel(U, L)
    B = B.lll()
    G = flint.fmpq_mat(B * B.transpose())
    parity = [int(B[i, n * (L + 1)]) % 2 for i in range(k)]
    if not any(parity):
        E = eqmat(U, L)
        require((E * B.transpose()).is_zero(), '(E * B.transpose()).is_zero()')
        HH = B.transpose().hnf()
        require(
            all(abs(int(HH[i, i])) == 1 for i in range(k)),
            'all((abs(int(HH[i, i])) == 1 for i in range(k)))',
        )
        return dict(
            n=n,
            word=name,
            L=L,
            rank=k,
            odd_exists=False,
            dual_half_coset_minimum=0,
            saturated=True,
        )
    D = G.inv() * flint.fmpq_mat(B)
    den = math.lcm(*(int(x.q) for row in D.tolist() for x in row))
    Di = flint.fmpz_mat(k, B.ncols(), [int(x * den) for row in D.tolist() for x in row])
    Dr, T = Di.lll(transform=True)
    require(T * Di == Dr and abs(T.det()) == 1, 'T * Di == Dr and abs(T.det()) == 1')
    a = (
        flint.fmpq_mat(1, k, [flint.fmpq(p, 2) for p in parity])
        * flint.fmpq_mat(T).inv()
    )
    ar = [a[0, i] for i in range(k)]
    gram = flint.fmpq_mat(Dr * Dr.transpose()) / (den * den)
    mu = [[flint.fmpq(0) for _ in range(k)] for _ in range(k)]
    diag = []
    for i in range(k):
        for j in range(i):
            mu[i][j] = (
                gram[i, j] - sum(mu[i][t] * mu[j][t] * diag[t] for t in range(j))
            ) / diag[j]
        diag.append(gram[i, i] - sum(mu[i][t] ** 2 * diag[t] for t in range(i)))
    for i in reversed(range(k)):
        v = ar[i] + sum(ar[j] * mu[j][i] for j in range(i + 1, k))
        ar[i] -= nearest(v)
    aa = flint.fmpq_mat(1, k, ar)
    pair = 2 * aa * flint.fmpq_mat(Dr) * flint.fmpq_mat(B.transpose()) / den
    require(
        all(pair[0, i].q == 1 and int(pair[0, i]) % 2 == parity[i] for i in range(k)),
        'all((pair[0, i].q == 1 and int(pair[0, i]) % 2 == parity[i] for i in range(k)))',
    )
    norm_sq = (aa * gram * aa.transpose())[0, 0]
    require(norm_sq > 0, 'norm_sq > 0')
    odd_upper_sq = min(
        (
            sum((int(x) ** 2 for x in row))
            for i, row in enumerate(B.tolist())
            if parity[i]
        )
    )
    pair_product_sq = norm_sq * odd_upper_sq
    result = dict(
        n=n,
        word=name,
        L=L,
        rank=k,
        dual_half_coset_log2_norm=logq(norm_sq) / 2,
        certified_odd_sup_log2_lower=-1 - (logq(norm_sq) + math.log2(B.ncols())) / 2,
        certificate_norm_squared=[str(norm_sq.p), str(norm_sq.q)],
        odd_witness_norm_log2=math.log2(odd_upper_sq) / 2,
        paired_witness_product_log2=logq(pair_product_sq) / 2,
        paired_witness_product_le_rank=bool(pair_product_sq <= k * k),
        paired_parity_verified=True,
        is_coset_minimum_claimed=False,
    )
    if representative:
        E = eqmat(U, L)
        N = B.ncols()
        HH, V = B.transpose().hnf(transform=True)
        C = flint.fmpz_mat(k, N, [V[i, j] for i in range(k) for j in range(N)])
        require(
            C * B.transpose()
            == flint.fmpz_mat([[int(i == j) for j in range(k)] for i in range(k)]),
            'C * B.transpose() == flint.fmpz_mat([[int(i == j) for j in range(k)] for i in range(k)])',
        )
        target = n * (L + 1)
        b = flint.fmpq_mat(1, k, [flint.fmpq(B[i, target], 2) for i in range(k)])
        dc = aa * flint.fmpq_mat(T) - b
        require(
            all(x.q == 1 for row in dc.tolist() for x in row),
            'all((x.q == 1 for row in dc.tolist() for x in row))',
        )
        a0 = dc * flint.fmpq_mat(C)
        a0[0, target] += flint.fmpq(1, 2)
        tt = aa * flint.fmpq_mat(Dr) / den
        w = a0 - tt
        RR, rank = flint.nmod_mat(E.transpose().tolist(), 2147483647).rref()
        require(rank == N - k, 'rank == N - k')
        ridx = [next(j for j in range(RR.ncols()) if RR[i, j]) for i in range(rank)]
        F = flint.fmpz_mat([[E[i, j] for j in range(N)] for i in ridx])
        CC, rr = flint.nmod_mat(F.tolist(), 2147483647).rref()
        require(rr == rank, 'rr == rank')
        cidx = [next(j for j in range(N) if CC[i, j]) for i in range(rank)]
        Fc = flint.fmpq_mat([[F[i, j] for j in cidx] for i in range(rank)])
        wc = flint.fmpq_mat(1, rank, [w[0, j] for j in cidx])
        coeff = wc * Fc.inv()
        require(coeff * flint.fmpq_mat(F) == w, 'coeff * flint.fmpq_mat(F) == w')
        rounded = flint.fmpq_mat(1, rank, [nearest(coeff[0, i]) for i in range(rank)])
        bounded = 2 * (a0 - rounded * flint.fmpq_mat(F))
        p = [int(bounded[0, j]) for j in range(N)]
        require(
            all(bounded[0, j].q == 1 for j in range(N)),
            'all((bounded[0, j].q == 1 for j in range(N)))',
        )
        require(
            all((x % 2 == int(j == target) for j, x in enumerate(p))),
            'all((x % 2 == int(j == target) for j, x in enumerate(p)))',
        )
        proj = (
            flint.fmpq_mat([p])
            * flint.fmpq_mat(B.transpose())
            * G.inv()
            * flint.fmpq_mat(B)
        )
        require(proj == 2 * tt, 'proj == 2 * tt')
        require(max(map(abs, p)) <= n + 1, 'max(map(abs, p)) <= n + 1')
        result['bounded_representative'] = p
        result['bounded_height'] = max(map(abs, p))
        result['bounded_parity_verified'] = True
        result['bounded_projection_log2_norm'] = 1 + logq(norm_sq) / 2
    return result


def require(condition, message):
    if not condition:
        raise AssertionError(message)
