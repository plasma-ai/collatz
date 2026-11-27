"""Saturated integer kernels with bounded blocks of constraints.

Canonicalizing between blocks prevents intermediate unimodular transforms
from growing far beyond the actual kernel's coefficient sizes.
"""
from flint import fmpz_mat

def saturated_kernel(M, block_size=8):
    n = M.nrows()
    r = M.ncols()
    K = fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])
    for first in range(0, r, block_size):
        last = min(r, first + block_size)
        C = fmpz_mat([[int(M[i, j]) for j in range(first, last)] for i in range(n)])
        W = K * C
        H, U = W.hnf(transform=True)
        if not U * W == H:
            raise ValueError('Exact arithmetic obligation failed: U * W == H')
        rank = sum((any((H[i, j] for j in range(last - first))) for i in range(K.nrows())))
        if rank:
            Z = fmpz_mat([[int(U[i, j]) for j in range(K.nrows())] for i in range(rank, K.nrows())])
            K = (Z * K).hnf()
    if not K * M == fmpz_mat(K.nrows(), r):
        raise ValueError('Exact arithmetic obligation failed: K * M == fmpz_mat(K.nrows(), r)')
    return K

def chain_control(r=32, free=12):
    n = r + 1 + free
    M = fmpz_mat([[int(i == j + 1) + 2 * int(i == j) for j in range(r)] for i in range(n)])
    K = saturated_kernel(M)
    if not K.nrows() == 1 + free:
        raise ValueError('Exact arithmetic obligation failed: K.nrows() == 1 + free')
    if not any((K[i, 0] for i in range(K.nrows()))):
        raise ValueError('Exact arithmetic obligation failed: any((K[i, 0] for i in range(K.nrows())))')
    for i in range(K.nrows()):
        for j in range(r + 1):
            if not K[i, j] == (-2) ** j * K[i, 0]:
                raise ValueError('Exact arithmetic obligation failed: K[i, j] == (-2) ** j * K[i, 0]')
    if not max((abs(int(K[i, j])) for i in range(K.nrows()) for j in range(n))) >= 2 ** r:
        raise ValueError('Exact arithmetic obligation failed: max((abs(int(K[i, j])) for i in range(K.nrows()) for j in range(n))) >= 2 ** r')
    H, T = M.hnf(transform=True)
    if not H == T * M:
        raise ValueError('Exact arithmetic obligation failed: H == T * M')
    if not all((H[i, i] == 1 for i in range(r))):
        raise ValueError('Exact arithmetic obligation failed: all((H[i, i] == 1 for i in range(r)))')
    return dict(constraints=r, free=free, unit_pivots=True, minimum_height_if_constant_nonzero=2 ** r)
