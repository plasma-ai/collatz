"""A complete one-slot cap exchange with all source values available."""
from .common import need, ASSETS, OUTPUT
from fractions import Fraction as Q
import math
from flint import fmpz_mat
from .lattice import Source, RHO, I_value, combo, integer_kernel, integer_source, wnorm

def cap_basis(src, caps, N):
    d0, d1, d2 = caps
    need(d0 < N, 'd0 < N')
    width = max(caps) + 1
    cols = [(j, a) for j, d in [(1, d1), (2, d2)] for a in range(d + 1)]
    rows = [[(src.c if j == 1 else src.s)[k - a] if k >= a else 0 for j, a in cols] for k in range(d0 + 1, N)]
    kernel = integer_kernel(rows, len(cols))
    out = []
    for vector in kernel:
        A = [[0] * width for _ in range(3)]
        for (j, a), v in zip(cols, vector):
            A[j][a] = v
        for k, v in enumerate(src.series(A, d0 + 1)):
            A[0][k] = -v
        need(not any(src.series(A, N)), 'not any(src.series(A, N))')
        out.append(A)
    return out

def hnf_rows(basis, width):
    rows = [[v for p in A for v in p + [0] * (width - len(p))] for A in basis]
    H = fmpz_mat(rows).hnf()
    return [[int(H[i, j]) for j in range(H.ncols())] for i in range(H.nrows()) if any((H[i, j] for j in range(H.ncols())))]

def check_exchange(src, caps, N, common, j, a):
    basis = cap_basis(src, caps, N)
    heads = fmpz_mat([[A[j][a]] for A in basis])
    H, U = heads.hnf(transform=True)
    need(U * heads == H and abs(int(U.det())) == 1, 'U * heads == H and abs(int(U.det())) == 1')
    forms = [combo(basis, [int(U[i, k]) for k in range(len(basis))]) for i in range(len(basis))]
    zeros = []
    for A in forms:
        t = A[j][a]
        B = [p[:] for p in A]
        B[j][a] = 0
        f = [1] + [0] * N if j == 0 else src.s
        need(src.series(B, N) == [-t * f[k - a] if k >= a else 0 for k in range(N)], 'src.series(B, N) == [-t * f[k - a] if k >= a else 0 for k in range(N)]')
        need(wnorm(A) == wnorm(B) + abs(t) * RHO ** a, 'wnorm(A) == wnorm(B) + abs(t) * RHO ** a')
        D = max(caps)
        need(I_value(A, src.C, D + 1) == I_value(B, src.C, D + 1) + t * (-src.C) ** j * 2 ** a * 3 ** (D - a), 'I_value(A, src.C, D + 1) == I_value(B, src.C, D + 1) + t * (-src.C) ** j * 2 ** a * 3 ** (D - a)')
        if not t:
            zeros.append(A)
    need(hnf_rows(zeros, max(caps) + 1) == hnf_rows(common, max(caps) + 1), 'hnf_rows(zeros, max(caps) + 1) == hnf_rows(common, max(caps) + 1)')
    D = max(caps)
    g = math.gcd(*(I_value(A, src.C, D + 1) for A in basis))
    return (Q(g, 3 ** D), [int(H[i, 0]) for i in range(H.nrows()) if H[i, 0]])

def main():
    c, C, _ = integer_source(230, 12)
    src = Source(c, C)
    common = cap_basis(src, (2, 1, 0), 4)
    old, old_heads = check_exchange(src, (3, 1, 0), 4, common, 0, 3)
    new, new_heads = check_exchange(src, (2, 1, 1), 4, common, 2, 1)
    g = math.gcd(*(I_value(A, C, 3) for A in common))
    need(old == Q(64, 27) and new == Q(64, 3), 'old == Q(64, 27) and new == Q(64, 3)')
    print('source', C, 'old rational value ideal', old, 'new', new, 'common', Q(g, 9))
    print('old top ideal', old_heads, 'new top ideal', new_heads)
if __name__ == '__main__':
    main()
