"""Weighted coefficient-kernel test with a proved global precision floor."""

import json, math
from flint import fmpz_mat
from .windows import tape, series, v2


def kernel_matrix(A):
    n = A.nrows()
    B = fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])
    for a in range(0, A.ncols(), 8):
        C = fmpz_mat(
            [[A[i, j] for j in range(a, min(a + 8, A.ncols()))] for i in range(n)]
        )
        H, U = (B * C).hnf(transform=True)
        T = U * B
        keep = [
            i for i in range(H.nrows()) if all((H[i, j] == 0 for j in range(H.ncols())))
        ]
        B = fmpz_mat([[T[i, j] for j in range(n)] for i in keep]).lll()
    return B


def run(s, D, num, den, t):
    L = int(t * D) + 1
    ds, gs = tape(8 * L)
    cs = series(ds, gs, s, 4 * L)
    w = lambda k: num * k // den
    first = next((k for k in range(L, len(cs)) if cs[k]))
    K = max(0, max((w(min(k, L)) - v2(cs[k]) for k in range(first + 1) if cs[k])))
    Amax = max(0, max((abs(cs[k]).bit_length() - w(k) for k in range(L) if cs[k])))

    def a(i, j):
        c = cs[i - j] if i >= j else 0
        power = K + 1 + w(j) - w(i)
        if power >= 0:
            return c << power
        check('c % (1 << -power) == 0', c % (1 << -power) == 0)
        return c >> -power

    T = fmpz_mat([[a(i, j) for i in range(D + 1, L)] for j in range(D + 1)])
    B = kernel_matrix(T)
    raw = []
    for b in B.tolist():
        p = [sum((a(i, j) * int(b[j]) for j in range(i + 1))) for i in range(D + 1)]
        q = [int(c) << K + 1 for c in b]
        raw.append(p + q)
    R = fmpz_mat(raw).lll()
    normbits = max((abs(int(v)).bit_length() for row in R.tolist() for v in row))
    actual = []
    for row in R.tolist():
        actual.append([int(v) << w(i % (D + 1)) for i, v in enumerate(row)])
    bits = max((abs(v).bit_length() for row in actual for v in row))
    ev = fmpz_mat([[sum(row[: D + 1]), sum(row[D + 1 :])] for row in actual])
    e = 10**9
    for row in actual:
        q = row[D + 1 :]
        best = 10**9
        for i in range(L, 4 * L - D):
            if i >= best:
                break
            c = sum((q[j] * cs[i - j] for j in range(D + 1)))
            if c:
                best = min(best, i + v2(c))
        check('best <= 4 * L - D', best <= 4 * L - D)
        e = min(e, best)
    e0 = L + w(L)
    check('e >= e0', e >= e0)
    check('bits <= normbits + w(D)', bits <= normbits + w(D))
    return dict(
        s=s,
        D=D,
        L=L,
        sigma=f'{num}/{den}',
        K=K,
        normalized_coefficient_bits=Amax,
        rank=R.nrows(),
        evaluation_rank=ev.rank(),
        normalized_basis_bits=normbits,
        mapped_bits=bits,
        precision_floor=e0,
        precision_exact=e,
        direct_margin=round(e - D * math.log2(3) - bits - math.log2(3), 3),
    )


CHECKER = None


def check(label, condition):
    if CHECKER is None:
        raise RuntimeError('evidence checker not initialized')
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)
