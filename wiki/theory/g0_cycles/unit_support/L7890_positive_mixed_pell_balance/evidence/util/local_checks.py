"""Literal Chebyshev identities and exact formal opposite-sign tests."""

from fractions import Fraction as Q
from itertools import product
from gmpy2 import mpz, iroot
from sympy import Matrix
from .junction_exact import uv, w, v, check


def chebyshev(j, x):
    a, b = mpz(1), mpz(x)
    if j == 0:
        return a
    for _ in range(j - 1):
        a, b = b, 2 * x * b - a
    return b


def valuation(n, p):
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def run():
    identities = matched = 0
    for u in range(1, 400, 2):
        if u % 3 == 0:
            continue
        a = valuation(3 * u + 1, 2)
        successor = (3 * u + 1) // 2**a
        X = 6 * u + 1
        for j in range(5, 41, 2):
            if j % 3 == 0:
                continue
            W, Z = w(j, X), v(j, X)
            n, next_n = u * W * W, successor * Z * Z
            check(3 * n + 1 == 2**a * next_n, ('literal lift', u, j))
            check(6 * n + 1 == chebyshev(j, X), ('Chebyshev lift', u, j))
            check(W * Z == uv(j - 1, X)[1], ('factor product', u, j))
            h = (j - 1) // 2
            check((W - j) % (X - 1) == 0 and (W - (-1) ** h) % (X + 1) == 0, (u, j))
            check((Z - 1) % (X - 1) == 0 and (Z - (-1) ** h * j) % (X + 1) == 0, (u, j))
            check(W > (2 * X - 1) ** h and Z >= (2 * X - 2) ** h, (u, j))
            for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
                if u % p == 0:
                    check(valuation(W, p) == valuation(j, p), (u, j, p))
                if successor % p == 0:
                    check(valuation(Z, p) == valuation(j, p), (successor, j, p))
            identities += 1
        if u < 5:
            continue
        for j in range(5, 62, 2):
            if j % 3 == 0:
                continue
            W = w(j, 6 * u + 1)
            for ap in range(1, 8):
                Z = v(j, 2 ** (ap + 1) * u - 1)
                check((Z < W) if ap == 1 else (Z > W), (u, j, ap))
                matched += 1
    opposite = 0
    minimum_ratio = None
    for N in product(range(1, 6), repeat=3):
        if not any(e % 2 for e in N):
            continue
        vectors = [
            U
            for U in product(*(range(e % 2, e + 1, 2) for e in N))
            if min(U) == 0 and any(U)
        ]
        for U in vectors:
            for V in vectors:
                null = Matrix(
                    [[vp, -up, -np] for np, up, vp in zip(N, U, V)]
                ).nullspace()
                if not null:
                    continue
                check(len(null) == 1, ('relation dimension', N, U, V))
                L, R, K = map(Q, null[0])
                if L < 0:
                    L, R, K = -L, -R, -K
                if L == 0 or R >= 0:
                    continue
                B = -R
                x, y = K / L, K / B
                check(0 < x <= 1 and 0 < y <= 1, ('formal sign', N, U, V))

                def least_index(vals):
                    value = 1
                    for p, e in zip((5, 7, 11), vals):
                        value *= p**e
                    return value if value >= 5 else 5

                j = least_index([(n - u) // 2 if u else 0 for n, u in zip(N, U)])
                J = least_index([(n - z) // 2 if z else 0 for n, z in zip(N, V)])
                ratio = x * y * (j - 1) * (J - 1)
                check(ratio >= 1, ('growth excludes formal witness', N, U, V))
                minimum_ratio = (
                    ratio if minimum_ratio is None else min(minimum_ratio, ratio)
                )
                opposite += 1
    return dict(
        literal_lifts=identities,
        equal_index_checks=matched,
        opposite_sign_pairs=opposite,
        minimum_exclusion_ratio=minimum_ratio,
    )


def double_junctions(umax, jmax):
    hits = []
    tested = 0
    for u in range(1, umax + 1, 2):
        if u % 3 == 0:
            continue
        a = valuation(3 * u + 1, 2)
        successor = (3 * u + 1) // 2**a
        X = 6 * u + 1
        for J in range(5, jmax + 1, 2):
            if J % 3 == 0:
                continue
            Z = v(J, X)
            n2 = successor * Z * Z
            target = 6 * n2 + 1
            for j in range(5, target.bit_length() + 1, 2):
                if j % 3 == 0:
                    continue
                root = iroot(2 * target, j)[0]
                # (2y-1)^j < 2*T_j(y) < (2y)^j for y>=7,j>=2.
                # These four integers include the unique possible even 2y.
                for y2 in (root - 1, root, root + 1, root + 2):
                    if y2 % 2:
                        continue
                    y = y2 // 2
                    if y < 7 or y % 6 != 1 or n2 % ((y - 1) // 6):
                        continue
                    tested += 1
                    if chebyshev(j, y) == target:
                        hits.append(dict(u=u, J=J, j=j, y=int(y)))
    return dict(umax=umax, jmax=jmax, exact_tests=tested, hits=hits)


def planted_double_checks():
    total = 0
    for u in range(1, 300, 2):
        if u % 3 == 0:
            continue
        for j in (5, 7, 11, 13, 17):
            y = 6 * u + 1
            target = chebyshev(j, y)
            root = iroot(2 * target, j)[0]
            check(root == 2 * y - 1, ('exact Chebyshev inverse', u, j))
            total += 1
    return total
