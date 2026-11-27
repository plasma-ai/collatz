"""Exact fixed-norm, geometric-depth and mixed-gap scope controls."""

from fractions import Fraction as F
from math import gcd
import integral as ac
from common import require

cs = ac.cs


def dual(T, M):
    return max((F(abs(b * M - a), cs.l1(cs.apply(T, (b, -a)))) for a, b in T if a or b))


def fixed_norm_checks():
    count = 0
    for T in (((1, 0), (0, 1)), ((3, -2), (1, 4)), ((1, 0), (0, 1), (2, -3), (4, 1))):
        for M in (-5, 0, 1, 7, 27):
            gamma = dual(T, M)
            rootcost = cs.l1(cs.apply(T, (1, -M)))
            for H in range(2, 9):
                z, cost, _ = cs.shortest(T, M % (1 << H), H, M)
                gain = F(1 << H, cost)
                require(
                    gamma / (1 + gamma * rootcost / (1 << H)) <= gain <= gamma,
                    "gamma / (1 + gamma * rootcost / (1 << H)) <= gain <= gamma",
                )
                require(
                    gcd(*z) == 1 and z[0] & 1 and z[0] * M + z[1],
                    "gcd(*z) == 1 and z[0] & 1 and z[0] * M + z[1]",
                )
                count += 1
    return count


def geometric_calibration():
    depths = [10]
    for _ in range(9):
        depths.append((8 * depths[-1] + 4) // 5)
    positions, s = ([], 0)
    for d in depths:
        s += d
        positions.append(s)
    require(F(2) * F(2, 3) ** 16 < F(1, 2), "F(2) * F(2, 3) ** 16 < F(1, 2)")
    require(F(2) * F(2, 3) ** 10 < 1, "F(2) * F(2, 3) ** 10 < 1")
    result = []
    for i in range(6):
        n, N, nu = (positions[i], positions[i + 1], positions[i + 1] + i + 1)
        a = 3**n
        b = a + sum(
            ((1 << j + positions[j]) * 3 ** (n - positions[j]) for j in range(i + 1))
        )
        require(
            gcd(a, b) == 1 and a > 0 and (b > 0), "gcd(a, b) == 1 and a > 0 and (b > 0)"
        )
        modulus = 1 << nu + 1
        rho = (
            -1
            - sum(
                (
                    (1 << j + k) * pow(3**k, -1, modulus)
                    for j, k in enumerate(positions)
                    if j + k <= nu
                )
            )
        ) % modulus
        require(
            cs.forms.v2((a * rho + b) % modulus) == nu,
            "cs.forms.v2((a * rho + b) % modulus) == nu",
        )
        require(5 * N >= 8 * n, "5 * N >= 8 * n")
        Q = 3 * depths[i + 1] - 2
        require(0 < Q <= 5 * depths[i], "0 < Q <= 5 * depths[i]")
        gain_floor = ac.floorlog(F(2) ** nu / a)
        result.append(
            dict(
                cut=n,
                next_cut=N,
                exact_v2=nu,
                gain_floor=gain_floor,
                root_negative=True,
                full_gcd=1,
            )
        )
    return result


def nonconvex_and_gap():
    def h1(a, b):
        return 100 * abs(a) + abs(a + b)

    def h2(a, b):
        return abs(a) + 100 * abs(a + b)

    def h(a, b):
        return min(h1(a, b), h2(a, b))

    require(h(1, -1) == 1, "h(1, -1) == 1")
    mu = min((h(a, 4 * k - a) for a in range(-11, 12, 2) for k in range(-10, 11) if k))
    require(mu == 104 and F(4, mu) < F(4, 5), "mu == 104 and F(4, mu) < F(4, 5)")
    A, B = (F(1), F(0))
    for bit in (0, 1, 0):
        if bit:
            A, B = (3 * A / 2, 3 * B / 2)
        else:
            A, B = (A / 2, (B + 1) / 2)
    require((A, B) == (F(3, 8), F(7, 8)), "(A, B) == (F(3, 8), F(7, 8))")
    require((F(1, 2) + B) / A == F(11, 3) < 7, "(F(1, 2) + B) / A == F(11, 3) < 7")
    return dict(
        nonconvex_gain=str(F(4, mu)),
        invalid_lower="4/5",
        mixed_gap_A=str(A),
        mixed_gap_B=str(B),
        epsilon_exit_upper="11/3 < 7",
    )
