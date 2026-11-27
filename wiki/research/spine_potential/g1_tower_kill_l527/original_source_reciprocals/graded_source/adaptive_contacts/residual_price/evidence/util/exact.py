"""Complete integral contact kernels, original images, odd saturation and lifts.

Exact integer/rational checks; guards remain active under Python -O.
"""

from itertools import combinations
from math import gcd, lcm
from flint import fmpz_mat


def v2(x):
    x = abs(int(x))
    if x == 0:
        return 10**9
    return (x & -x).bit_length() - 1


def odd(x):
    x = abs(int(x))
    return x >> v2(x) if x else 0


def powers(c, T):
    """[F^0,...,F^4] truncated below T, F = sum c_l z^l."""
    c = list(c[:T]) + [0] * max(0, T - len(c))
    P = [[1] + [0] * (T - 1)]
    for j in range(4):
        prev = P[-1]
        nxt = [0] * T
        for i, a in enumerate(prev):
            if a:
                for k in range(T - i):
                    if c[k]:
                        nxt[i + k] += a * c[k]
        P.append(nxt)
    return P


def source(x, length, a=3, eta=1):
    """Literal even-letter source for x -> (a x + eta)/2 (odd), x/2 (even)."""
    c = [0] * length
    E = l = 0
    for _ in range(10**6):
        if l >= length:
            return c
        if x % 2:
            x = (a * x + eta) // 2
            l += 1
        else:
            r = 0
            while x % 2 == 0:
                if x == 0:
                    raise ValueError('zero state outside the source domain')
                x //= 2
                r += 1
            c[l] = 2**E * (2**r - 1)
            E += r
    raise RuntimeError('source too short')


def cols_of(bands):
    return [(j, a) for j in range(5) for a in range(bands[j] + 1)]


def matrix(P, cols, N):
    return [[P[j][l - a] if l >= a else 0 for j, a in cols] for l in range(N)]


def Acoef(v, cols, D, p):
    A = [0] * 5
    for x, (j, a) in zip(v, cols):
        if x:
            A[j] += x * 2**a * p ** (D - a)
    return A


def kernel(M, weights=None):
    A = fmpz_mat(M).transpose()
    H, U = A.hnf(transform=True)
    if not (U * A == H and abs(int(U.det())) == 1):
        raise ArithmeticError(
            'Failed exact obligation: U * A == H and abs(int(U.det())) == 1'
        )
    inds = [i for i in range(H.nrows()) if not any((H[i, j] for j in range(H.ncols())))]
    K = [[int(U[i, j]) for j in range(U.ncols())] for i in inds]
    if not len(K) == A.nrows() - A.rank():
        raise ArithmeticError('Failed exact obligation: len(K) == A.nrows() - A.rank()')
    if weights and K:
        B = fmpz_mat([[x * w for x, w in zip(row, weights)] for row in K])
        L, T = B.lll(transform=True)
        if not (T * B == L and abs(int(T.det())) == 1):
            raise ArithmeticError(
                'Failed exact obligation: T * B == L and abs(int(T.det())) == 1'
            )
        K = [
            [int(L[i, j]) // weights[j] for j in range(L.ncols())]
            for i in range(L.nrows())
        ]
        if not all(
            (
                int(L[i, j]) % weights[j] == 0
                for i in range(L.nrows())
                for j in range(L.ncols())
            )
        ):
            raise ArithmeticError(
                'Failed exact obligation: all((int(L[i, j]) % weights[j] == 0 for i in range(L.nrows()) for j in range(L.ncols())))'
            )
    if not all((sum((x * y for x, y in zip(v, r))) == 0 for v in K for r in M)):
        raise ArithmeticError(
            'Failed exact obligation: all((sum((x * y for x, y in zip(v, r))) == 0 for v in K for r in M))'
        )
    return K


def basis(rows):
    H = fmpz_mat(rows).hnf()
    return [
        [int(H[i, j]) for j in range(H.ncols())]
        for i in range(H.nrows())
        if any((H[i, j] for j in range(H.ncols())))
    ]


def coordinates(row, B):
    r = len(B)
    for ix in combinations(range(len(row)), r):
        M = fmpz_mat([[b[i] for i in ix] for b in B])
        if M.det():
            z = fmpz_mat([[row[i] for i in ix]]) * M.inv()
            if not z * fmpz_mat(B) == fmpz_mat([row]):
                raise ArithmeticError(
                    'Failed exact obligation: z * fmpz_mat(B) == fmpz_mat([row])'
                )
            return z
    raise AssertionError('dependent basis')


def odd_sat(rows):
    B = basis(rows)
    if len(B) == 5:
        e = v2(int(fmpz_mat(B).det()))
        return basis(B + [[2**e if i == j else 0 for j in range(5)] for i in range(5)])
    perp = kernel(B)
    span = basis(kernel(perp))
    if not len(span) == len(B):
        raise ArithmeticError('Failed exact obligation: len(span) == len(B)')
    Z = []
    for b in B:
        z = coordinates(b, span)
        if not all((z[0, i].denominator == 1 for i in range(len(B)))):
            raise ArithmeticError(
                'Failed exact obligation: all((z[0, i].denominator == 1 for i in range(len(B))))'
            )
        Z.append([int(z[0, i]) for i in range(len(B))])
    e = v2(int(fmpz_mat(Z).det()))
    R = basis(
        Z + [[2**e if i == j else 0 for j in range(len(B))] for i in range(len(B))]
    )
    return basis(
        [[sum((r[i] * span[i][j] for i in range(len(B)))) for j in range(5)] for r in R]
    )


def contact_image(c, bands, N, p):
    D = max(bands)
    cols = cols_of(bands)
    M = matrix(powers(c, N), cols, N)
    q0 = bands[0] + 1
    if not q0 < N:
        raise ArithmeticError('Failed exact obligation: q0 < N')
    rest = kernel([row[q0:] for row in M[q0:]], [1] * (len(cols) - q0))
    K = [
        [-sum((x * y for x, y in zip(row[q0:], v))) for row in M[:q0]] + v for v in rest
    ]
    if not len(K) == len(cols) - fmpz_mat(M).rank():
        raise ArithmeticError(
            'Failed exact obligation: len(K) == len(cols) - fmpz_mat(M).rank()'
        )
    raw = [[(-1) ** j * a for j, a in enumerate(Acoef(v, cols, D, p))] for v in K]
    H, U = fmpz_mat(raw).hnf(transform=True)
    if not (U * fmpz_mat(raw) == H and abs(int(U.det())) == 1):
        raise ArithmeticError(
            'Failed exact obligation: U * fmpz_mat(raw) == H and abs(int(U.det())) == 1'
        )
    ix = [i for i in range(H.nrows()) if any((H[i, j] for j in range(5)))]
    B = [[int(H[i, j]) for j in range(5)] for i in ix]
    lifts = [
        [sum((int(U[i, l]) * K[l][a] for l in range(len(K)))) for a in range(len(cols))]
        for i in ix
    ]
    for b, v in zip(B, lifts):
        if not b == [(-1) ** j * a for j, a in enumerate(Acoef(v, cols, D, p))]:
            raise ArithmeticError(
                'Failed exact obligation: b == [(-1) ** j * a for j, a in enumerate(Acoef(v, cols, D, p))]'
            )
        if not all((sum((x * y for x, y in zip(row, v))) == 0 for row in M)):
            raise ArithmeticError(
                'Failed exact obligation: all((sum((x * y for x, y in zip(row, v))) == 0 for row in M))'
            )
    return (B, lifts, cols, M)


def lift_polynomial(a, B, lifts, cols, M, D, p):
    z = coordinates(a, B)
    den = lcm(*(int(z[0, i].denominator) for i in range(len(B))))
    if not den % 2:
        raise ArithmeticError('Failed exact obligation: den % 2')
    zz = [int(z[0, i] * den) for i in range(len(B))]
    v = [sum((zz[i] * lifts[i][j] for i in range(len(B)))) for j in range(len(cols))]
    if not [(-1) ** j * t for j, t in enumerate(Acoef(v, cols, D, p))] == [
        den * x for x in a
    ]:
        raise ArithmeticError(
            'Failed exact obligation: [(-1) ** j * t for j, t in enumerate(Acoef(v, cols, D, p))] == [den * x for x in a]'
        )
    if not all((sum((x * y for x, y in zip(row, v))) == 0 for row in M)):
        raise ArithmeticError(
            'Failed exact obligation: all((sum((x * y for x, y in zip(row, v))) == 0 for row in M))'
        )
    return dict(
        odd_denominator=den,
        original_polynomial=[den * x for x in a],
        full_gcd=gcd(*(den * x for x in a)),
        contact=[(j, a0, t) for t, (j, a0) in zip(v, cols) if t],
    )
