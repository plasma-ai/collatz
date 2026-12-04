"""Certified centered 5/3 price and exact root corrections, same source panels."""

from __future__ import annotations

from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache

from .exit_partitions import require
from .fractional_price import S, T, cp, power, root3


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def sub(x, y):
    return (x[0] - y[1], x[1] - y[0])


def scale(x, c):
    return (x[0] * c, x[1] * c) if c >= 0 else (x[1] * c, x[0] * c)


def mul(x, y):
    v = [a * b for a in x for b in y]
    return (min(v), max(v))


@lru_cache(None)
def cube_fraction(x):
    num = x.numerator * S**3
    den = x.denominator
    r = root3(num // den)
    require(
        r**3 * den <= num < (r + 1) ** 3 * den,
        'r ** 3 * den <= num < (r + 1) ** 3 * den',
    )
    return (F(r, S), F(r + (r**3 * den != num), S))


def label(records, done, n, B):
    k = bisect_left(records[n], B)
    if k < len(records[n]):
        return records[n][k]
    require(done[n], 'done[n]')
    return 0


def solve(q, c):
    records, done, cycles, peak = cp.trajectories(q, c)
    top = 2**22 if q == 5 else 1 << peak.bit_length()
    alpha = sub(cube_fraction(F(243, 32)), (F(1), F(1)))
    beta = scale(cube_fraction(F(9, 4)), F(5, 6))
    rows = []
    for A in [256, 512, 1024, 2048]:
        roots = [n for n in range(1, 2 * A) if n % 2 and (q * n + c) // 2 >= 2 * A]
        C = Cd = Cr = Z = D = Lpow = (F(0), F(0))
        Zhat = (F(0), F(0))
        J = (2 * (A.bit_length() - 1) + 2) // 3
        B = 2 * A
        j = 0
        while top >= B:
            old = cp.at_height(records, done, B, 1, A)
            new = cp.at_height(records, done, B, A, 2 * A)
            rc = Counter(label(records, done, n, B) for n in roots)
            rc.pop(0, None)
            residue = Counter(
                label(records, done, n, B)
                for n in range(1, 2 * A)
                if (2 * n - c) % q == 0
                and 0 < (2 * n - c) // q < 2 * A
                and (2 * n - c) // q % 2
            )
            residue.pop(0, None)
            for f in old + new:
                L, N = (old[f], new[f])
                u = 2 * N - L
                delta = u - 3 * rc[f]
                require(residue[f] + rc[f] == N, 'N == residue[f] + rc[f]')
                require(
                    delta == 3 * residue[f] - L - N, 'delta == 3 * residue[f] - L - N'
                )
                lp = cube_fraction(F(L * L))
                C = add(C, scale(lp, T**j * u))
                Cd = add(Cd, scale(lp, T**j * delta))
                Cr = add(Cr, scale(lp, T**j * rc[f]))
                Z = add(Z, scale(power(abs(u)), T**j))
                if j < J:
                    Zhat = add(Zhat, scale(power(abs(u)), T**j))
                D = add(D, scale(sub(power(L + N), power(L)), T**j))
                Lpow = add(Lpow, scale(power(L), T**j))
            j += 1
            B *= 2
        require(
            C[0] <= Cd[1] + 3 * Cr[1] and C[1] >= Cd[0] + 3 * Cr[0],
            'C[0] <= Cd[1] + 3 * Cr[1] and C[1] >= Cd[0] + 3 * Cr[0]',
        )
        remainder = sub(D, add(mul(alpha, Lpow), mul(beta, C)))
        price = mul(cube_fraction(F(1, 32)), Z)
        require(
            remainder[1] >= 0 and remainder[0] <= price[1],
            'remainder[1] >= 0 and remainder[0] <= price[1]',
        )
        require(remainder[1] < price[0], 'remainder[1] < price[0]')
        ztail = T**j / (1 - T) * power(sum(old.values()) + 2 * sum(new.values()))[1]
        full_z = (Z[0], Z[1] + ztail)
        require(full_z[1] <= Zhat[1] + 12 * A, 'full_z[1] <= Zhat[1] + 12 * A')
        finite_K = {(3, 1): 11, (3, -1): 5, (5, 1): 7}[q, c]
        require(full_z[1] < finite_K * A, 'full_z[1] < finite_K * A')
        rows.append(
            dict(
                A=A,
                C=C,
                C_delta=Cd,
                C_root=Cr,
                Z=Z,
                J=J,
                H=A * 2**J,
                Zhat=Zhat,
                Z_full=full_z,
                Z_tail=ztail,
                Zhat_over_A=scale(Zhat, F(1, A)),
                Z_full_over_A=scale(full_z, F(1, A)),
                taylor_remainder=remainder,
                taylor_price=price,
                Z_over_A=scale(Z, F(1, A)),
                centered_future_complete=q == 3,
                last_height=top,
            )
        )
    return dict(q=q, c=c, alpha=alpha, beta=beta, rows=rows)
