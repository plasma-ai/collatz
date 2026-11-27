"""Exact arithmetic helpers; every certificate obligation is checked under Python -O."""

from math import comb, isqrt
from flint import fmpz_mat, fmpq_mat


def v2(x):
    x = abs(int(x))
    return 10**9 if x == 0 else (x & -x).bit_length() - 1


def source(x, length, a=3, eta=1):
    c = [0] * length
    E = l = 0
    while l < length:
        if x % 2:
            x = (a * x + eta) // 2
            l += 1
        else:
            r = 0
            while x % 2 == 0:
                x //= 2
                r += 1
            c[l] = 2**E * (2**r - 1)
            E += r
    return c


def pmul(a, b, N):
    out = [0] * N
    for i, x in enumerate(a[:N]):
        if x:
            for j, y in enumerate(b[: N - i]):
                if y:
                    out[i + j] += x * y
    return out


def ppow(V, d, N):
    P = [[1] + [0] * (N - 1)]
    for _ in range(d):
        P.append(pmul(P[-1], V, N))
    return P


def kernel(M, ncols=None):
    """Full integer kernel {v : M v = 0} with a checked unimodular transform."""
    if not M:
        return [[int(i == j) for j in range(ncols)] for i in range(ncols)]
    A = fmpz_mat(M).transpose()
    H, U = A.hnf(transform=True)
    if not (U * A == H and abs(int(U.det())) == 1):
        raise ArithmeticError(
            'Exact obligation failed: U * A == H and abs(int(U.det())) == 1'
        )
    K = [
        [int(U[i, j]) for j in range(U.ncols())]
        for i in range(H.nrows())
        if not any((H[i, j] for j in range(H.ncols())))
    ]
    if not len(K) == A.nrows() - A.rank():
        raise ArithmeticError('Exact obligation failed: len(K) == A.nrows() - A.rank()')
    if not all((sum((x * y for x, y in zip(v, r))) == 0 for v in K for r in M)):
        raise ArithmeticError(
            'Exact obligation failed: all((sum((x * y for x, y in zip(v, r))) == 0 for v in K for r in M))'
        )
    return K


def hnf_rows(rows):
    if not rows:
        return []
    H = fmpz_mat(rows).hnf()
    return [
        [int(H[i, j]) for j in range(H.ncols())]
        for i in range(H.nrows())
        if any((H[i, j] for j in range(H.ncols())))
    ]


def apply(rows, vecs):
    return [[sum((x * y for x, y in zip(r, v))) for r in rows] for v in vecs]


class Module:
    """Complete integral capped contact module K_N and its original image."""

    def __init__(self, kind, c, p, d, caps, C):
        self.kind, self.c, self.p, self.d, self.caps, self.C = (kind, c, p, d, caps, C)
        self.cols = [(j, h) for j in range(d + 1) for h in range(caps[j] + 1)]
        self.D = max(caps)
        if kind == 'G':
            self.V = [0] * len(c)
            t = 1
            for i, x in enumerate(c):
                t += x
                self.V[i] = t
        else:
            self.V = c

    def rows(self, n0, n1):
        P = ppow(self.V, self.d, n1)
        return [
            [P[j][l - h] if l >= h else 0 for j, h in self.cols] for l in range(n0, n1)
        ]

    def E(self, v):
        d, p = (self.d, self.p)
        out = [0] * (d + 1)
        if self.kind == 'F':
            for x, (j, h) in zip(v, self.cols):
                out[j] += (-1) ** j * x * 2**h * p ** (self.D - h)
        else:
            s = self.caps[0]
            for x, (j, h) in zip(v, self.cols):
                val = x * 2**h * p ** (s + j - h)
                for k in range(j + 1):
                    out[k] += (-1) ** k * comb(j, k) * val
        return out

    def weights(self):
        """Complete coefficient price weights: |J coefficients| C^k <= sum w|v|."""
        C, p = (abs(self.C), self.p)
        if self.kind == 'F':
            return [2**h * p ** (self.D - h) * C**j for j, h in self.cols]
        s = self.caps[0]
        return [2**h * p ** (s + j - h) * (C + 1) ** j for j, h in self.cols]

    def kernel_at(self, N):
        return kernel(self.rows(0, N), len(self.cols))


def split(mod, K):
    """Image basis, integral lifts and the zero-image lattice of K."""
    raw = [mod.E(v) for v in K]
    H, U = fmpz_mat(raw).hnf(transform=True)
    if not (U * fmpz_mat(raw) == H and abs(int(U.det())) == 1):
        raise ArithmeticError('Exact obligation failed: U * fmpz_mat(raw) == H')
    keep = [i for i in range(H.nrows()) if any((H[i, j] for j in range(H.ncols())))]
    trans = [
        [
            sum((int(U[i, l]) * K[l][a] for l in range(len(K))))
            for a in range(len(mod.cols))
        ]
        for i in range(len(K))
    ]
    B = [[int(H[i, j]) for j in range(H.ncols())] for i in keep]
    lifts = [trans[i] for i in keep]
    Z = [trans[i] for i in range(len(K)) if i not in keep]
    if not all((mod.E(z) == [0] * (mod.d + 1) for z in Z)):
        raise ArithmeticError(
            'Exact obligation failed: all((mod.E(z) == [0] * (mod.d + 1) for z in Z))'
        )
    if not all((mod.E(v) == b for v, b in zip(lifts, B))):
        raise ArithmeticError(
            'Exact obligation failed: all((mod.E(v) == b for v, b in zip(lifts, B)))'
        )
    return (B, lifts, Z)


def ev(J, C):
    return sum((a * C**i for i, a in enumerate(J)))


def norm_C(J, C):
    return sum((abs(a) * abs(C) ** i for i, a in enumerate(J)))


def odd_sat(B):
    """Odd saturation of a full-rank or deficient image lattice (rational span)."""
    n = len(B[0])
    r = len(B)
    perp = kernel(B, n)
    span = (
        hnf_rows(kernel(perp, n))
        if perp
        else [[int(i == j) for j in range(n)] for i in range(n)]
    )
    if not len(span) == r:
        raise ArithmeticError('Exact obligation failed: len(span) == r')
    S = fmpq_mat(span)
    Mt = fmpq_mat(B)
    X = Mt * S.transpose() * (S * S.transpose()).inv()
    if not X * S == Mt:
        raise ArithmeticError('Exact obligation failed: X * S == Mt')
    Zc = [[int(X[i, j]) for j in range(r)] for i in range(r)]
    if not all((X[i, j].denominator == 1 for i in range(r) for j in range(r))):
        raise ArithmeticError(
            'Exact obligation failed: all((X[i, j].denominator == 1 for i in range(r) for j in range(r)))'
        )
    e = v2(int(fmpz_mat(Zc).det()))
    R = hnf_rows(Zc + [[2**e * int(i == j) for j in range(r)] for i in range(r)])
    return hnf_rows(
        [[sum((t[i] * span[i][k] for i in range(r))) for k in range(n)] for t in R]
    )


def index_bits(B):
    """log2 of the binary part of the index of B in its saturated span."""
    n = len(B[0])
    perp = kernel(B, n)
    span = (
        hnf_rows(kernel(perp, n))
        if perp
        else [[int(i == j) for j in range(n)] for i in range(n)]
    )
    g1 = int((fmpz_mat(B) * fmpz_mat(B).transpose()).det())
    g0 = int((fmpz_mat(span) * fmpz_mat(span).transpose()).det())
    q = g1 // g0
    if not (q * g0 == g1 and isqrt(q) ** 2 == q):
        raise ArithmeticError(
            'Exact obligation failed: q * g0 == g1 and isqrt(q) ** 2 == q'
        )
    return (v2(isqrt(q)), isqrt(q))
