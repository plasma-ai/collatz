"""Exact rational tail certificate and source identities."""

from __future__ import annotations

from flint import fmpq

from .centered import extension
from .exact import require


def real_certificate():
    a, eta = (3, 1)
    q = fmpq(a, 2)
    nu = q**10 / 8
    A, B = extension(-41, 41, a, eta)

    def g(i):
        return (3 * (i + 11) + 9) // 10

    def f(i):
        return q ** (i + 10) * fmpq(2) ** (-g(i))

    require(nu > 1, 'exact obligation: nu > 1')
    require(
        all((f(i) >= 2 for i in range(30, 40))),
        'exact obligation: all((f(i) >= 2 for i in range(30, 40)))',
    )
    right_tail = 2 / A[31]
    require(
        B[30] / A[30] + right_tail < fmpq(1, 1024),
        'exact obligation: B[30] / A[30] + right_tail < fmpq(1, 1024)',
    )
    require(B[30] / A[30] >= 0, 'exact obligation: B[30] / A[30] >= 0')
    require(
        all((q * f(i - 1) <= fmpq(1, 2) for i in range(-40, -30))),
        'exact obligation: all((q * f(i - 1) <= fmpq(1, 2) for i in range(-40, -30)))',
    )
    left_tail = 2 * q**21 / A[-31]
    left_center = B[-30] / A[-30]
    require(
        left_center - left_tail > -fmpq(3, 8),
        'exact obligation: left_center - left_tail > -fmpq(3, 8)',
    )
    require(
        left_center + left_tail < 0, 'exact obligation: left_center + left_tail < 0'
    )
    for i in range(-30, 31):
        c = B[i] / A[i]
        require(
            -fmpq(3, 8) < c < fmpq(1, 1024),
            'exact obligation: -fmpq(3, 8) < c < fmpq(1, 1024)',
        )
    require(
        nu > fmpq(64, 9) and nu > 7, 'exact obligation: nu > fmpq(64, 9) and nu > 7'
    )
    tau = fmpq(19, 24)
    dd_gap_at_2 = 2 - fmpq(3, 8) - (2 + fmpq(1, 1024)) * tau
    require(dd_gap_at_2 > 0, 'exact obligation: dd_gap_at_2 > 0')
    radius = fmpq(3, 8) * (1 + tau) / (1 - tau)
    require(radius < 4, 'exact obligation: radius < 4')
    for sign in [-1, 1]:
        for m in range(1, 5):
            require(
                (3**10 * m + sign * (2**4 - 1)) % 2**15 != 0,
                'exact obligation: (3 ** 10 * m + sign * (2 ** 4 - 1)) % 2 ** 15 != 0',
            )
    return radius


def multiply(p, q):
    r = [fmpq(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def operator_certificate():
    count = 0
    for a in [3, 5]:
        for eta in [-1, 1]:
            q = fmpq(a, 2)
            nu = q**10 / 8
            A, B = extension(-100, 100, a, eta)

            def F(k):
                z = nu**k
                return [fmpq(1), -fmpq(9, 8) * z, z * z / 8]

            def U(l):
                p = [fmpq(1)]
                for k in range(l):
                    p = multiply(p, F(k))
                return p

            def at(p, seq, m):
                return sum((c * seq[m - 10 * j] for j, c in enumerate(p)))

            for l in [1, 2, 3]:
                for m in [-15, 0, 17, 47]:
                    g = (3 * (m + 10) + 9) // 10
                    h = q ** (m + 9) * fmpq(2) ** (-g)
                    for seq in [A, B]:
                        require(
                            at(U(l), seq, m)
                            == h * at(multiply(F(-1), U(l - 1)), seq, m - 1),
                            'exact obligation: at(U(l), seq, m) == h * at(multiply(F(-1), U(l - 1)), seq, m - 1)',
                        )
                        count += 1
            for s in [-18, 0, 11]:
                for i in range(4):
                    g = (3 * (s + i + 11) + 9) // 10
                    h = q ** (s + i + 10) * fmpq(2) ** (-g)
                    for j in range(5):
                        m = s + i + 10 * j
                        require(
                            A[m + 1] == h * nu**j * A[m],
                            'exact obligation: A[m + 1] == h * nu ** j * A[m]',
                        )
                        require(
                            B[m + 1]
                            == h * nu**j * B[m]
                            + eta
                            - eta * fmpq(2) ** (-g) * fmpq(8) ** (-j),
                            'exact obligation: B[m + 1] == h * nu ** j * B[m] + eta - eta * fmpq(2) ** (-g) * fmpq(8) ** (-j)',
                        )
                        count += 2
    return count
