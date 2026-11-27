"""Exact type-I cofactor/type-II identity; all arithmetic rational."""

from __future__ import annotations

from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise ValueError(message)


def conv(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def sub(a, b):
    z = [
        (a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    ]
    while z and (not z[-1]):
        z.pop()
    return z


def hp(deg, q, tau):
    m, n1, n2 = deg
    N = m + n1 + n2 + 2
    xs = [F(1) * q ** (-j) for j in range(n1 + 1)] + [
        tau * q ** (-j) for j in range(n2 + 1)
    ]
    aa = [[], []]
    for s, n in enumerate([n1, n2]):
        w = F(1) if s == 0 else tau
        for j in range(n + 1):
            x = w * q ** (-j)
            pd = F(1)
            for y in xs:
                if x != y:
                    pd *= x - y
            aa[s].append(w**j * q ** (-j * (j + 1) // 2) / (x ** (m + 1) * pd))
    A0 = [
        -sum(
            (
                aa[s][j]
                * q ** ((k - j) * (k - j - 1) // 2)
                * (F(1) if s == 0 else tau) ** (k - j)
                for s in range(2)
                for j in range(min(k, len(aa[s]) - 1) + 1)
            )
        )
        for k in range(m + 1)
    ]
    A = [A0] + aa

    def coeff(k):
        return (A0[k] if k <= m else 0) + sum(
            (
                aa[s][j]
                * q ** ((k - j) * (k - j - 1) // 2)
                * (F(1) if s == 0 else tau) ** (k - j)
                for s in range(2)
                for j in range(min(k, len(aa[s]) - 1) + 1)
            )
        )

    require(
        all((coeff(k) == 0 for k in range(N))), 'all((coeff(k) == 0 for k in range(N)))'
    )
    require(coeff(N) == q ** (N * (N - 1) // 2), 'coeff(N) == q ** (N * (N - 1) // 2)')
    return A


def check(m, n1, n2, q, tau, axis=0):
    A = hp((m, n1, n2), q, tau)
    dd = [m, n1, n2]
    dd[axis] += 1
    B = hp(dd, q, tau)
    Q = sub(conv(A[1], B[2]), conv(A[2], B[1]))
    P1 = sub(conv(A[2], B[0]), conv(A[0], B[2]))
    P2 = sub(conv(A[0], B[1]), conv(A[1], B[0]))
    N = m + n1 + n2 + 2
    H = [F(1)]
    for s, nn in enumerate([n1 + (axis == 1), n2 + (axis == 2)]):
        z = F(1) if s == 0 else tau
        for k in range(N - nn, N):
            H = conv(H, [-(q ** (-k)) / z, F(1)])
    Q2 = [h * q ** (-j * (j + 1) // 2) for j, h in enumerate(H)]
    scalar = Q[-1] / Q2[-1]
    require(Q == [scalar * x for x in Q2], (m, n1, n2))
    for s, P in enumerate([P1, P2]):
        z = F(1) if s == 0 else tau
        cutoff = m + [n2, n1][s] + 1 - (axis == s + 1)
        Pexp = [
            sum(
                (
                    Q[j] * q ** ((k - j) * (k - j - 1) // 2) * z ** (k - j)
                    for j in range(min(k, len(Q) - 1) + 1)
                )
            )
            for k in range(cutoff + 1)
        ]
        while Pexp and (not Pexp[-1]):
            Pexp.pop()
        require(P == Pexp, 'P == Pexp')
    return [[v / scalar for v in poly] for poly in [Q, P1, P2]]


def replay():
    count = 0
    for q, tau in [(F(2**13, 3**10), F(8)), (F(2**13, 5**10), F(8)), (F(3, 7), F(2))]:
        for n1, n2 in [(1, 1), (2, 1), (1, 2), (2, 2), (3, 2)]:
            for m in [n1 + n2, n1 + n2 + 1]:
                forms = [check(m, n1, n2, q, tau, axis) for axis in range(3)]
                x0 = q ** (-(m + n2 + 1))
                x1 = q ** (-(m + n1 + 1)) / tau
                for cc in range(3):
                    require(
                        not sub(
                            sub(forms[1][cc], forms[2][cc]),
                            [(x1 - x0) * v for v in forms[0][cc]],
                        ),
                        'not sub(sub(forms[1][cc], forms[2][cc]), [(x1 - x0) * v for v in forms[0][cc]])',
                    )
                count += 3
    return count
