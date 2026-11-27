"""Full-prefix affine normalization of the automatic block rectangle."""

from .checks import require
import json
import math
from flint import fmpz_mat


def prefix(J):
    p, N = ([0], [1])
    for j in range(J):
        d = 6 + j + (j.bit_count() & 1)
        p.append(p[-1] + d)
        N.append(3**d * N[-1] + 2 ** (j + 1 + p[-1]))
    return (p, N)


def val2(x):
    require(x, 'x')
    return (abs(x) & -abs(x)).bit_length() - 1


def source(K):
    J, p, N = (0, 0, 1)
    while True:
        d = 6 + J + (J.bit_count() & 1)
        if J + 1 + p + d >= K:
            break
        J += 1
        p += d
        N = N * 3**d + 2 ** (J + p)
    modulus = 1 << K
    return (N * pow(3**p, -1, modulus) % modulus, J + 1 + p + d)


def run(n, L):
    require(L >= 2, 'L >= 2')
    J = (L + 1) * (n - 1)
    p, N = prefix(J + 1)

    def determinant(X):
        return int(
            fmpz_mat(
                [
                    [
                        (X * 3 ** p[a + L * b] - N[a + L * b])
                        * 3 ** (p[n - 1 + L * b] - p[a + L * b])
                        for b in range(n)
                    ]
                    for a in range(n)
                ]
            ).det()
        )

    B = determinant(0)
    A = determinant(1) - B
    require(determinant(7) == 7 * A + B, 'determinant(7) == 7 * A + B')
    t = lambda j: j + 1 + p[j + 1]
    raw = sum((t(a + L * (n - 1 - a)) for a in range(n)))
    cofactor = sum((t(a + L * (n - 2 - a)) for a in range(n - 1)))
    require(val2(A) == val2(B) == cofactor, 'val2(A) == val2(B) == cofactor')
    c = math.gcd(A, B)
    A //= c
    B //= c
    require(math.gcd(A, B) == 1, 'math.gcd(A, B) == 1')
    V = raw - val2(c)
    H = (abs(A) + abs(B)).bit_length()
    K = max(raw + 32, H + 64)
    S, tail = source(K)
    residual = (A * S + B) % (1 << K)
    require(val2(residual) == V, 'val2(residual) == V')
    U, Z = (-128 * A, A + B)
    cb = math.gcd(U, Z)
    bankV = V - val2(cb)
    U //= cb
    Z //= cb
    require(cb == 1 << val2(cb), 'cb == 1 << val2(cb)')
    return dict(
        n=n,
        L=L,
        raw_V=raw,
        cofactor_V=cofactor,
        V=V,
        H=H,
        source_margin=V - H,
        bank_V=bankV,
        bank_H=(abs(U) + abs(Z)).bit_length(),
        bank_margin=bankV - (abs(U) + abs(Z)).bit_length(),
        odd_content_bits=(c >> val2(c)).bit_length(),
        signs=(U > 0, Z > 0),
        tail=tail,
        K=K,
    )
