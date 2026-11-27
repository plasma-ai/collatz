"""First test of the short-spanning criterion (S) and evaluation corank (N).

For a power series F, V(D,L) = {(P,Q): deg<=D, QF-P=O(X^L)}.  delta = dim V(D,L)-dim V(D-1,L)
is the rank of evaluation at ANY nonzero point.  (S): the integer kernel has a basis of
coefficient size <= 2^D.  (N)+(S) give short evaluated rank delta.
Reports exact ranks, LLL basis bit lengths (upper bound for lambda_r), log2 det, sparsity.
"""

import sys, json, math
from flint import fmpz_mat


def coeffs(n):
    cs = [0] * (n + 1)
    k = 0
    while k * k + 2 * k <= n:
        cs[k * k + 2 * k] += 9 * 6**k
        if k * k + 3 * k + 1 <= n:
            cs[k * k + 3 * k + 1] += 8 * 6**k
        k += 1
    return cs


def carry(n):
    v = -2187
    cs = []
    for _ in range(n + 1):
        d = v % 256
        cs.append(d)
        v = 6561 * ((v - d) // 256)
    return cs


def toeplitz_rank(cs, D, L):
    M = fmpz_mat(
        [
            [cs[n - j] if n - j >= 0 else 0 for j in range(D + 1)]
            for n in range(D + 1, L)
        ]
    )
    return (M.rank(), D + 1)


def kernel(cs, D, L):
    T = fmpz_mat([[cs[n - j] for n in range(D + 1, L)] for j in range(D + 1)])
    hh, tt = T.hnf(transform=True)
    keep = [i for i in range(D + 1) if all((hh[i, c] == 0 for c in range(hh.ncols())))]
    q = [[int(tt[i, j]) for j in range(D + 1)] for i in keep]
    p = [
        [sum((r[j] * cs[k - j] for j in range(k + 1))) for k in range(D + 1)] for r in q
    ]
    return [a + b for a, b in zip(p, q)]


def run(D, control, num=9, den=5):
    L = D * num // den + 1
    cs = (carry if control else coeffs)(L + 5)
    r1, n1 = toeplitz_rank(cs, D, L)
    r0, n0 = toeplitz_rank(cs, D - 1, L)
    dimV, dimV1 = (n1 - r1, n0 - r0)
    rows = kernel(cs, D, L)
    check('len(rows) == dimV', len(rows) == dimV)
    J = fmpz_mat(rows).lll()
    R = [[int(J[i, j]) for j in range(J.ncols())] for i in range(J.nrows())]
    bits = sorted((max((abs(x) for x in v)).bit_length() for v in R))
    G = fmpz_mat(R) * fmpz_mat(R).transpose()
    ld = math.log2(int(G.det())) / 2
    nnz = sorted((sum((1 for x in v[D + 1 :] if x)) for v in R))
    return dict(
        D=D,
        L=L,
        control=control,
        dimV=dimV,
        delta=dimV - dimV1,
        lll_bits=[bits[0], bits[len(bits) // 2], bits[-1]],
        log2det=round(ld, 1),
        gm_bits=round(ld / dimV, 1),
        cap=D,
        q_nnz=[nnz[0], nnz[-1]],
    )


CHECKER = None


def check(label, condition):
    if CHECKER is None:
        raise RuntimeError('evidence checker not initialized')
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)
