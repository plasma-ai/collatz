"""Exact finite checks for the coefficient lattice and its dual.

The LLL first vector gives an upper bound, not the dual minimum.  The
least Gram--Schmidt squared length gives a valid lower bound.  Run one
window at a time under the campaign memory wrapper.
"""

from __future__ import annotations

import math
import time

import flint

from .gelfond import eqmat, sat_kernel, setup


def gs_squares(gram):
    """Exact LDL diagonal; a nonzero lattice vector has norm >= min(diag)."""
    k = gram.nrows()
    lower = [[flint.fmpq(0) for _ in range(k)] for _ in range(k)]
    diag = []
    for i in range(k):
        for j in range(i):
            lower[i][j] = (
                gram[i, j] - sum(lower[i][t] * lower[j][t] * diag[t] for t in range(j))
            ) / diag[j]
        diag.append(gram[i, i] - sum(lower[i][t] ** 2 * diag[t] for t in range(i)))
        require(diag[-1] > 0, 'diag[-1] > 0')
    return diag


def logq(q):
    return math.log2(int(q.p)) - math.log2(int(q.q))


def audit(n, name, L, flag=False, cheap=False):
    t0 = time.time()
    c, cols, U = setup(n, name)
    Z, k = sat_kernel(U, L)
    B = Z.lll()
    E = eqmat(U, L)
    require((E * B.transpose()).is_zero(), '(E * B.transpose()).is_zero()')
    require(B.rank() == k, 'B.rank() == k')
    H = B.transpose().hnf()
    require(
        all(abs(int(H[i, i])) == 1 for i in range(k)),
        'all((abs(int(H[i, i])) == 1 for i in range(k)))',
    )
    del E, H, Z
    G = flint.fmpq_mat(B * B.transpose())
    cheap_lower = 1 / max(G[i, i] for i in range(k))
    if cheap:
        result = dict(
            n=n,
            word=name,
            L=L,
            rank=k,
            saturated=True,
            dual_lower_log2=logq(cheap_lower) / 2,
            bulk_log2=-n * math.log2(len(cols)) / 2,
            certifies_bulk=bool(cheap_lower >= flint.fmpq(1, len(cols) ** n)),
            odd_count=sum(int(B[i, n * (L + 1)]) % 2 for i in range(k)),
            primal_max_squared=str(max(G[i, i] for i in range(k))),
            seconds=round(time.time() - t0, 2),
        )
        return result
    Gi = G.inv()
    D = Gi * flint.fmpq_mat(B)
    den = math.lcm(*(int(x.q) for row in D.tolist() for x in row))
    Di = flint.fmpz_mat(
        k, B.ncols(), [int(D[i, j] * den) for i in range(k) for j in range(B.ncols())]
    ).lll()
    require(Di.rank() == k, 'Di.rank() == k')
    gd = flint.fmpq_mat(Di * Di.transpose()) / (den * den)
    sq = gs_squares(gd)
    lower = min(sq)
    upper = min(gd[i, i] for i in range(k))
    require(lower <= upper, 'lower <= upper')
    bulk_sq = flint.fmpq(1, len(cols) ** n)
    be = flint.fmpq_mat(k, 1, [B[i, n * (L + 1)] for i in range(k)])
    parity_proj = (be.transpose() * Gi * be)[0, 0]
    odd_rows = [i for i in range(k) if int(B[i, n * (L + 1)]) % 2]
    allowance = 9 ** (n * n + 1) * 2 ** (16 * n * n)
    best = None
    for i in odd_rows:
        r = [int(B[i, j]) for j in range(B.ncols())]
        price = max(
            abs(sum(r[a * (L + 1) + e] * 8**e * 9 ** (L - e) for e in range(L + 1)))
            for a in range(len(cols))
        )
        if best is None or price < best:
            best = price
    result = dict(
        n=n,
        word=name,
        L=L,
        rank=k,
        saturated=True,
        dual_lower_log2=logq(lower) / 2,
        dual_upper_log2=logq(upper) / 2,
        bulk_log2=-n * math.log2(len(cols)) / 2,
        certifies_bulk=bool(lower >= bulk_sq),
        parity_projection_log2=logq(parity_proj) / 2 if parity_proj else None,
        odd_count=len(odd_rows),
        best_price_bits=best.bit_length() if best else None,
        paid=bool(best is not None and best < allowance),
        lower_squared=[str(lower.p), str(lower.q)],
    )
    if flag:
        Prev, kp = sat_kernel(U, L - 1)
        rows = []
        for shift in [0, 1]:
            for r in Prev.tolist():
                out = [0] * B.ncols()
                for a in range(len(cols)):
                    for e in range(L):
                        out[a * (L + 1) + e + shift] = int(r[a * L + e])
                rows.append(out)
        F = flint.fmpz_mat(rows).hnf()
        frows = [r for r in F.tolist() if any(r)]
        hf = flint.fmpz_mat(frows).transpose().hnf()
        index = math.prod(abs(int(hf[i, i])) for i in range(len(frows)))
        result.update(
            flag_rank=len(frows),
            flag_codim=k - len(frows),
            flag_index=index if len(frows) == k else None,
        )
    result['seconds'] = round(time.time() - t0, 2)
    return result


def require(condition, message):
    if not condition:
        raise AssertionError(message)
