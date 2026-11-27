"""Exact guarded paths, complete integer kernels and full prices."""

from checks import require
from fractions import Fraction as F
from flint import fmpz_mat


def orbit(y0, a, b, M, n):
    ys, es, y = ([y0], [], y0)
    for _ in range(n):
        e = next((e for e in (0, 1) if (a * y + M * e) % b == 0), None)
        if e is None:
            break
        es.append(e)
        y = (a * y + M * e) // b
        ys.append(y)
    return (ys, es)


def rows(m):
    return [[int(m[i, j]) for j in range(m.ncols())] for i in range(m.nrows())]


def dot(u, v):
    return sum((x * y for x, y in zip(u, v)))


class Case:
    def __init__(self, name, e, ys, a, b, M, xi):
        self.name, self.e, self.ys, self.a, self.b, self.M, self.xi = (
            name,
            e,
            ys,
            a,
            b,
            M,
            xi,
        )

    def contact(self, h, K):
        return [[self.e[k - i] for i in range(h + 1)] for k in range(h + 1, h + K + 1)]

    def src(self, h):
        return [self.ys[h + 1 - i] for i in range(h + 1)]

    def q(self, beta, h):
        a, b = (self.a, self.b)
        return sum((z * a ** (h - i) * b**i for i, z in enumerate(beta)))

    def price(self, beta, h, K):
        a, b, M = (self.a, self.b, self.M)
        qv = self.q(beta, h)
        Q = max(sum((z for z in beta if z > 0)), -sum((z for z in beta if z < 0)))
        value = self.xi * a * abs(qv) / F(b) ** (h + K + 1)
        tail = F(M * Q, (a - b) * a**K)
        return (value + tail, value, tail)

    def weighted(self, L, h, K):
        a, b, M = (self.a, self.b, self.M)
        ratio = self.xi * (a - b) * F(a) ** (K + 1) / (M * F(b) ** (h + K + 1))
        den, num = (ratio.denominator, ratio.numerator)
        lifted = [[den * z for z in beta] + [num * self.q(beta, h)] for beta in L]
        red = rows(fmpz_mat(lifted).lll())
        out = []
        for row in red:
            require(
                "all((z % den == 0 for z in row[:-1]))",
                all((z % den == 0 for z in row[:-1])),
            )
            out.append([z // den for z in row[:-1]])
        require("fmpz_mat(out).rank() == len(L)", fmpz_mat(out).rank() == len(L))
        return out


def trace_word(m=7, poly=131):

    def mul(x, y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x & 1 << m:
                x ^= poly
        return z

    P = (1 << m) - 1
    els, x = ([], 1)
    for _ in range(P):
        els.append(x)
        x = mul(x, 2)
    word = []
    for u in els:
        z, t = (0, u)
        for _ in range(m):
            z ^= t
            t = mul(t, t)
        word.append(z)
    return word


def kernel_lattice(A, n):
    if not A:
        return [[int(i == j) for j in range(n)] for i in range(n)]
    AT = fmpz_mat(A).transpose()
    H, T = AT.hnf(transform=True)
    require("H == T * AT", H == T * AT)
    return [
        [int(T[i, j]) for j in range(n)]
        for i in range(n)
        if all((H[i, k] == 0 for k in range(H.ncols())))
    ]


def path(y0, g, sign, length):
    y = y0
    ys = [y]
    par = []
    es = []
    O = [0]
    for j in range(length):
        odd = y % 2
        par.append(odd)
        e = sign * odd
        es.append(e)
        y = (g * y + sign) // 2 if odd else y // 2
        require("y > 0", y > 0)
        ys.append(y)
        O.append(O[-1] + odd)
    return (ys, par, es, O)
