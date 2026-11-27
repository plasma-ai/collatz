"""Exact arithmetic for literal original-source relations."""

from fractions import Fraction as F
from functools import reduce
from itertools import combinations_with_replacement
from math import gcd

from flint import fmpz_mat
from sympy import Matrix


def need(condition, message):
    if not condition:
        raise ValueError(message)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def orbit(m, blocks, multiplier=3):
    X, p, b, O = [m], [], [], [0]
    x = m
    for _ in range(blocks):
        power, carry, den, count = 1, 0, 1, 0
        for _ in range(4):
            if x % 2:
                x = (multiplier * x + 1) // 2
                power *= multiplier
                carry = multiplier * carry + den
                count += 1
            else:
                x //= 2
            den *= 2
        need(16 * x == power * X[-1] + carry, 'literal affine block')
        X.append(x)
        p.append(power)
        b.append(carry)
        O.append(O[-1] + count)
    return X, p, b, O


def clear(rows):
    contents = [abs(reduce(gcd, row, 0)) for row in rows]
    return [
        [t // d if d else t for t in row] for row, d in zip(rows, contents)
    ], contents


def rows(b, O, h, K, a=3):
    return clear(
        [
            [b[i + j] * a ** (O[i + K + 1] + O[j] - O[i + j + 1]) for j in range(K + 1)]
            for i in range(h)
        ]
    )


def rank(A):
    return int(fmpz_mat(A).rank())


def kernel(A):
    h, n = len(A), len(A[0])
    M = [
        [A[i][j] for i in range(h)] + [int(j == k) for k in range(n)] for j in range(n)
    ]
    H = fmpz_mat(M).hnf().tolist()
    B = [[int(t) for t in row[h:]] for row in H if not any(row[:h])]
    need(len(B) == n - rank(A), 'complete saturated kernel rank')
    need(all(dot(row, c) == 0 for row in A for c in B), 'kernel equations')
    return B


def image(B, x):
    return abs(reduce(gcd, (dot(x, c) for c in B), 0))


def matmul(T, B):
    return [
        [sum(t * B[i][j] for i, t in enumerate(row)) for j in range(len(B[0]))]
        for row in T
    ]


def zero_basis(B, x):
    return matmul(kernel([[dot(x, c) for c in B]]), B)


def gram(B):
    return [[dot(c, d) for d in B] for c in B]


def determinant(A):
    return int(fmpz_mat(A).det()) if A else 1


def divisor(A):
    S = fmpz_mat(A).snf()
    values = [abs(int(S[i, i])) for i in range(min(S.nrows(), S.ncols()))]
    need(all(values), 'determinantal divisor requires full rank')
    out = 1
    for value in values:
        out *= value
    return out


def projection2(B, x):
    if not B:
        return F(0)
    f = Matrix([dot(x, c) for c in B])
    return F((f.T * Matrix(gram(B)).inv() * f)[0, 0])


def saturated_basis(A, B):
    reference = kernel(A)
    need(len(B) == len(reference) and rank(B) == len(B), 'retained full basis rank')
    need(fmpz_mat(B).hnf() == fmpz_mat(reference).hnf(), 'retained saturated lattice')


def linear_value(c, X, O, i, a=3):
    return sum(F(t * X[i + j], a ** O[i + j]) * a ** O[j] for j, t in enumerate(c))


def linear_check(m, h, K, c, a=3):
    need(len(c) == K + 1, 'complete linear support')
    X, p, b, O = orbit(m, h + K, a)
    A, _ = rows(b, O, h, K, a)
    S = dot(X, c)
    need(all(dot(row, c) == 0 for row in A), 'all original carry rows')
    need(S % 16**h == 0, 'complete original binary divisibility')
    for i in range(h + 1):
        need(
            linear_value(c, X, O, i, a) == F(S, 16**i), 'all linear transport endpoints'
        )
    return X, p, b, O, A, S


def quadratic_rows(X, p, b, O, h, K, a=3):
    pairs = list(combinations_with_replacement(range(K + 1), 2))
    raw = []
    for i in range(h):
        row = []
        for j, k in pairs:
            exponent = 2 * O[i + K + 1] + O[j] + O[k] - O[i + j + 1] - O[i + k + 1]
            need(exponent >= 0, 'quadratic odd denominator clearing')
            cross = (
                p[i + j] * X[i + j] * b[i + k]
                + p[i + k] * X[i + k] * b[i + j]
                + b[i + j] * b[i + k]
            )
            row.append(cross * a**exponent)
        raw.append(row)
    A, contents = clear(raw)
    return pairs, A, contents


def quadratic_value(c, pairs, X, O, i, a=3):
    return sum(
        F(t * X[i + j] * X[i + k]) * F(a) ** (O[j] + O[k] - O[i + j] - O[i + k])
        for t, (j, k) in zip(c, pairs)
    )


def derivative_rows(pairs, ageom):
    return [
        [
            2 * ageom[j]
            if k == l == j
            else ageom[l]
            if k == j and k != l
            else ageom[k]
            if l == j and k != l
            else 0
            for k, l in pairs
        ]
        for j in range(len(ageom))
    ]


def gram_schmidt(B):
    U, norms = [], []
    for c in B:
        v = list(map(F, c))
        for u, norm in zip(U, norms):
            q = dot(c, u) / norm
            v = [x - q * y for x, y in zip(v, u)]
        norm = dot(v, v)
        need(norm > 0, 'independent Gram--Schmidt basis')
        U.append(v)
        norms.append(norm)
    return U, norms


def weight(O, K, a=3):
    return [a ** O[j] * 17**j * 256 ** (K - j) for j in range(K + 1)]


def norm(c, O, a=3, r=F(17, 256)):
    return sum(abs(t) * a ** O[j] * r**j for j, t in enumerate(c))


def valuation(n, p=2):
    need(n != 0, 'valuation of a nonzero integer')
    v = 0
    n = abs(n)
    while n % p == 0:
        n //= p
        v += 1
    return v


def formal_word(N):
    O = [0]
    bits = []
    for n in range(1, N + 1):
        k = O[-1]
        while 16 * 3**k < 16**n * (n + 4) ** 2:
            k += 1
        need(
            16 * 3 ** (k - 1) < 16**n * (n + 4) ** 2 <= 16 * 3**k,
            'least formal exponent',
        )
        a = k - O[-1]
        need(a in (2, 3), 'formal block has two or three odd steps')
        O.append(k)
        bits.extend([1] * a + [0] * (4 - a))
    b = [5 if O[i + 1] - O[i] == 2 else 19 for i in range(N)]
    g = [F(b[i], 3 ** O[i + 1]) for i in range(N)]
    Y = [F(1)]
    for v in g:
        Y.append((Y[-1] + v) / 16)
    return O, b, g, Y, bits
