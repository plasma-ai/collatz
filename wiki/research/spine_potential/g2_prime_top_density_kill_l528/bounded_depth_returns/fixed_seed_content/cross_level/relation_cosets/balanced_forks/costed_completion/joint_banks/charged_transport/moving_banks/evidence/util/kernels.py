"""Saturated integer kernels and complete original-prefix square transport."""

from math import gcd
from functools import reduce
from itertools import combinations
from sympy import Matrix
import arithmetic as mb


def check(b, s):
    if not b:
        raise AssertionError(s)


def coeff(e, z, beta=1):
    n = e['a'] * z + e['b']
    c1 = -n - beta * e['b'] * e['y']
    return (n + e['b'] - c1, c1)


def rows(z, bank, H, j, beta=1):
    return [
        tuple(
            (
                sum((c * H[e['T'] + j + h][k] for h, c in enumerate(coeff(e, z, beta))))
                for k in (1, 2)
            )
        )
        for e in bank
    ]


def mix(w, R):
    return tuple((sum((wi * ri[k] for wi, ri in zip(w, R))) for k in (0, 1)))


def val(F, z):
    return F[0] * z + F[1]


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)))


def rat(q):
    return [q.numerator, q.denominator]


def content(F):
    return gcd(*F)


def price(w, z, bank, beta=1):
    return sum((sum(map(abs, coeff(e, z, beta))) * abs(wi) for wi, e in zip(w, bank)))


def matmul(A, B):
    return [[sum((x * y for x, y in zip(row, col))) for col in zip(*B)] for row in A]


def kernel_Z(C):
    """Full-rank integer row matrix. Return a saturated kernel basis (columns).
    Column Bezout operations form a unimodular U with C U = [H 0].
    """
    m, n = (len(C), len(C[0]))
    A = [list(row) for row in C]
    U = [[int(i == j) for j in range(n)] for i in range(n)]
    for i in range(m):
        pivot = next((j for j in range(i, n) if A[i][j]), None)
        check(pivot is not None, 'full row rank')
        if pivot != i:
            for row in A + U:
                row[i], row[pivot] = (row[pivot], row[i])
        for j in range(i + 1, n):
            if not A[i][j]:
                continue
            a, b = (A[i][i], A[i][j])
            g, s, t = mb.egcd(a, b)
            for row in A + U:
                x, y = (row[i], row[j])
                row[i] = s * x + t * y
                row[j] = -(b // g) * x + a // g * y
        if A[i][i] < 0:
            for row in A + U:
                row[i] = -row[i]
    check(matmul(C, U) == A, 'column transform')
    check(
        all((A[i][j] == 0 for i in range(m) for j in range(m, n))), 'zero free columns'
    )
    check(abs(int(Matrix(U).det())) == 1, 'unimodular transformation')
    basis = [tuple((row[j] for row in U)) for j in range(m, n)]
    for w in basis:
        check(all((dot(row, w) == 0 for row in C)), 'exact kernel')
    delta = 1
    for i in range(m):
        delta *= A[i][i]
    return (basis, delta, U)


def divisor(C):
    m, n = (len(C), len(C[0]))
    return reduce(
        gcd,
        (
            int(Matrix([[row[j] for j in js] for row in C]).det())
            for js in combinations(range(n), m)
        ),
        0,
    )


def maximal_kernel(C):
    m, n = (len(C), len(C[0]))
    check(n == m + 1, 'codimension one')
    minors = [
        (-1) ** i
        * int(Matrix([[row[j] for j in range(n) if j != i] for row in C]).det())
        for i in range(n)
    ]
    g = reduce(gcd, minors)
    check(g != 0, 'full row rank')
    return (tuple((v // g for v in minors)), g, minors)


def double_kernel(z, bank):
    aa = [e['a'] for e in bank]
    nn = [e['a'] * z + e['b'] for e in bank]
    W = lambda i, j: aa[i] * nn[j] - aa[j] * nn[i]
    raw = (nn[1] * nn[2] * W(1, 2), -nn[0] * nn[2] * W(0, 2), nn[0] * nn[1] * W(0, 1))
    h = reduce(gcd, raw)
    check(h != 0, 'nondegenerate double root')
    w = tuple((t // h for t in raw))
    A = sum((t * a * a for t, a in zip(w, aa)))
    check(A * h == W(0, 1) * W(0, 2) * W(1, 2), 'Vandermonde multiplier')
    check(dot(w, [n * n for n in nn]) == 0, 'square zero')
    check(dot(w, [a * n for a, n in zip(aa, nn)]) == 0, 'derivative zero')
    check(A != 0, 'genuine double-root linearization')
    return (w, A, h)


def generalized_history(z, length, alpha=3, beta=1, stop=True):
    H = [(z, 1, 0, 0)]
    for t in range(length):
        y, a, e, o = H[-1]
        H.append(
            (alpha * y // 2, alpha * a, alpha * e, o + 1)
            if y % 2 == 0
            else ((y + beta) // 2, a, e + beta * 2**t, o)
        )
        check(
            2 ** (t + 1) * H[-1][0] == H[-1][1] * z + H[-1][2],
            'general prefix identity',
        )
        if stop and H[-1][0] in (2, 3) and (t > 4) and (alpha == 3) and (beta == 1):
            break
    return H


def generalized_exits(z, H, beta=1):
    out = []
    for T in range(1, len(H) - 1):
        y, a, E, O = H[T]
        if y % 2 and H[T - 1][0] % 2 == 0:
            b = E - beta * 2**T
            n = a * z + b
            if not n:
                continue
            u = mb.v2(n)
            out.append(dict(T=T, y=y, a=a, b=b, u=u, q=n // 2**u, O=O))
    return out
