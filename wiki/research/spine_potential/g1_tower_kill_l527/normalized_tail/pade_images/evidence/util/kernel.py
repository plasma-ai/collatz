"""Short exact partial-Pade kernel, with complete original-bank pullback.

The integer kernel is saturated by a checked unimodular HNF transform;
LLL certifies short rows, not globally shortest rows. This is a finite
first test of freeing coefficients after the monic exact Pade height fails.
"""

from checks import require
from math import gcd, lcm
from flint import fmpq, fmpz, fmpz_mat
from pade import phi, pullback


def exact_det(matrix):
    """Fraction-free determinant avoids modular reconstruction of huge U."""
    n = matrix.nrows()
    require(matrix.ncols() == n, 'kernel:18: matrix.ncols() == n')
    if not n:
        return fmpz(1)
    aa = [[matrix[i, j] for j in range(n)] for i in range(n)]
    prev, sign = (fmpz(1), 1)
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if aa[i][k]), None)
        if pivot is None:
            return fmpz(0)
        if pivot != k:
            aa[k], aa[pivot] = (aa[pivot], aa[k])
            sign = -sign
        p = aa[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = p * aa[i][j] - aa[i][k] * aa[k][j]
                val, rem = divmod(numerator, prev)
                require(not rem, 'kernel:35: not rem')
                aa[i][j] = val
            aa[i][k] = fmpz(0)
        prev = p
    return sign * aa[-1][-1]


def make_kernel(h, n, r, c=3):
    q = fmpq(c, 2)
    aa = [q ** (-phi(j, h)) for j in range(n + r + 1)]
    rows = []
    for j in range(n + 1, n + r + 1):
        row = [aa[j - i] for i in range(n + 1)]
        den = lcm(*(int(v.denominator) for v in row))
        zz = [int(v * den) for v in row]
        common = gcd(*zz)
        rows.append([x // common for x in zz])
    a = fmpz_mat(rows)
    hn, u = a.transpose().hnf(transform=True)
    require(
        u * a.transpose() == hn and abs(exact_det(u)) == 1,
        'kernel:54: u * a.transpose() == hn and abs(exact_det(u)) == 1',
    )
    kernel = []
    for i in range(n + 1):
        if not any((hn[i, j] for j in range(r))):
            kernel.append([int(u[i, j]) for j in range(n + 1)])
    k = fmpz_mat(kernel)
    require(k.nrows() == n + 1 - r, 'kernel:60: k.nrows() == n + 1 - r')
    red, t = k.lll(transform=True)
    require(
        red == t * k and abs(exact_det(t)) == 1 and (not any(red * a.transpose())),
        'kernel:62: red == t * k and abs(exact_det(t)) == 1 and (not any(red * a.transpose()))',
    )
    return [[int(red[i, j]) for j in range(n + 1)] for i in range(red.nrows())]


def run(h, n, r):
    q = fmpq(3, 2)
    kernels = make_kernel(h, n, r)
    bests = []
    for ix, Q0 in enumerate(kernels):
        Q = list(map(fmpq, Q0))
        P = [
            sum((Q[i] * q ** (-phi(j - i, h)) for i in range(j + 1)))
            for j in range(n + 1)
        ]
        require(
            all(
                (
                    not sum((Q[i] * q ** (-phi(j - i, h)) for i in range(n + 1)))
                    for j in range(n + 1, n + r + 1)
                )
            ),
            'kernel:73: all((not sum((Q[i] * q ** (-phi(j - i, h)) for i in range(n + 1))) for j in range(n + 1, n + r + 1)))',
        )
        records = [pullback(P, Q, k, h) for k in range(n - r + h + 2)]
        best = max(records, key=lambda z: z['margin'])
        bests.append(
            dict(ix=ix, Q_height=sum((abs(x) for x in Q0)).bit_length(), **best)
        )
    return dict(
        h=h,
        n=n,
        r=r,
        dimension=len(kernels),
        best=max(bests, key=lambda z: z['margin']),
        rows=bests,
    )
