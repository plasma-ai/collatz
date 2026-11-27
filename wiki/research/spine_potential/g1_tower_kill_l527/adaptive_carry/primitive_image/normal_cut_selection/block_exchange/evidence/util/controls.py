"""Multiplier/sign controls for the joint normal-cut selector."""

from fractions import Fraction as F
from math import gcd, lcm
import exchange as px
from common import require

cs, ac = (px.cs, px.ac)


def run(M, multiplier, eta, maxN):
    f = cs.orbit_coefficients(M, maxN + 1, multiplier, eta)
    normal = []
    results = []
    for N in range(2, maxN + 1, 2):
        rows = cs.module(f, N)
        n = N // 2
        if not all((cs.degree(r) == n for r in rows)):
            continue
        normal.append(N)
        E = (1 + sum((c for j, c in f.items() if j <= N))).bit_length() - 1
        H = N + E + 1
        modulus = 1 << H
        rho = (
            -eta
            * (
                1
                + sum(
                    (
                        c * 2**j * pow(multiplier**j, -1, modulus)
                        for j, c in f.items()
                        if j <= N
                    )
                )
            )
            * pow(multiplier - 2, -1, modulus)
            % modulus
        )
        require(rho == M % modulus, "rho == M % modulus")
        weights = [2**i * multiplier ** (n - i) for i in range(n + 1)]
        images = []
        for P, B in rows:
            A = cs.dot([int(P[i]) for i in range(n + 1)], weights)
            C = cs.dot([int(B[i]) for i in range(n + 1)], weights)
            images.append(((multiplier - 2) * A, eta * (A + C)))
        det = cs.combine.det(*images)
        T = [
            (
                wi
                * (
                    int(rows[0][0][i]) * images[1][1]
                    - int(rows[1][0][i]) * images[0][1]
                ),
                wi
                * (
                    -int(rows[0][0][i]) * images[1][0]
                    + int(rows[1][0][i]) * images[0][0]
                ),
            )
            for i, wi in enumerate(weights)
        ]
        embed = [(a - rho * b, modulus * b) for a, b in T]
        (raw1, z1), _ = ac.minimum(embed, odd_first=True)
        (raw2, z2), _ = ac.minimum(embed, excluded=z1, odd_first=True)
        Gamma = max(
            (F(abs(b * M - a) * abs(det), px.norm(T, (b, -a))) for a, b in T if a or b)
        )
        selected = []
        for raw, coeff in ((raw1, z1), (raw2, z2)):
            z = (coeff[0], modulus * coeff[1] - rho * coeff[0])
            require(
                gcd(*z) == 1 and (z[0] * M + z[1]) % modulus == 0,
                "gcd(*z) == 1 and (z[0] * M + z[1]) % modulus == 0",
            )
            alpha, beta = (
                F(cs.combine.det(z, images[1]), det),
                F(cs.combine.det(images[0], z), det),
            )
            P = [
                alpha * int(rows[0][0][i]) + beta * int(rows[1][0][i])
                for i in range(n + 1)
            ]
            L = lcm(*(x.denominator for x in P))
            pp = [int(L * x) for x in P]
            bp = [
                sum((pp[i] * f.get(k - i, 0) for i in range(k + 1)))
                for k in range(n + 1)
            ]
            AA = cs.dot(pp, weights)
            BB = cs.dot(bp, weights)
            image = ((multiplier - 2) * AA, eta * (AA + BB))
            require(
                image == cs.scale(z, L) and gcd(*image) == L,
                "image == cs.scale(z, L) and gcd(*image) == L",
            )
            cost = F(cs.dot([abs(p) for p in pp], weights), L)
            require(cost == F(raw, abs(det)), "cost == F(raw, abs(det))")
            value = z[0] * M + z[1]
            if value:
                require(
                    F(2) ** cs.forms.v2(value) / cost <= Gamma,
                    "F(2) ** cs.forms.v2(value) / cost <= Gamma",
                )
            selected.append(
                dict(
                    pair=z,
                    value=value,
                    content=L,
                    valuation=cs.forms.v2(value) if value else None,
                )
            )
        require(
            F(modulus * abs(det), raw2) <= Gamma, "F(modulus * abs(det), raw2) <= Gamma"
        )
        results.append(
            dict(
                N=N,
                H=H,
                gain_floor=ac.floorlog(F(modulus * abs(det), raw2)),
                selected=selected,
            )
        )
    return dict(
        M=M, multiplier=multiplier, eta=eta, normal_orders=normal, checks=results
    )
