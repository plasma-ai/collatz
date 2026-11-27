"""Finite affine replacement tests and exact scope controls."""

from fractions import Fraction as Q
from itertools import product
from .cylinders import require


def state(w):
    J = O = E = 0
    for d in w:
        E = 3**d * E + 2 ** (J + d)
        J += d + 1
        O += d
    return (J, O, E)


def admissible(z, p):
    while True:
        if p >= 1 and z & 1:
            return False
        if p >= 2 and z & 3 == 2:
            return False
        if p < 3:
            return True
        if z & 7 == 4:
            d = 2
        else:
            if p < 4:
                return True
            if z & 15 == 0:
                return False
            d = 3
        z = 3**d * z + 2**d >> d + 1 & (1 << max(0, p - d - 1)) - 1
        p -= d + 1
        if p <= 0:
            return True


def spread():
    I = (Q(0), Q(4, 11))
    intervals = [I]
    rows = []
    for depth in range(1, 23):
        new = []
        for lo, hi in intervals:
            new.extend(
                ((8 * lo / 9, 8 * hi / 9), ((16 * lo + 4) / 27, (16 * hi + 4) / 27))
            )
        new.sort()
        intervals = []
        for lo, hi in new:
            if intervals and lo <= intervals[-1][1]:
                intervals[-1] = (intervals[-1][0], max(hi, intervals[-1][1]))
            else:
                intervals.append((lo, hi))
        require(intervals == [I], "intervals == [I]")
        rows.append(
            {
                "depth": depth,
                "components": len(intervals),
                "hull": [str(x) for x in intervals[0]],
            }
        )
    require(Q(4, 27) <= Q(32, 99), "Q(4, 27) <= Q(32, 99)")
    require(
        Q(1, 9) < Q(4, 11) and Q(1, 27) < Q(4, 11),
        "Q(1, 9) < Q(4, 11) and Q(1, 27) < Q(4, 11)",
    )
    return {
        "residual_u": ["0", "4/11"],
        "images": [["0", "32/99"], ["4/27", "4/11"]],
        "levels": rows,
        "fixed_ratio_hypothesis": False,
    }


def amplification():
    words = [(), (2,), (3,), (2, 2)]
    integral = []
    for W, V in product(words, repeat=2):
        J, O, E = state(W)
        j, o, e = state(V)
        slope = Q(3**O * 2**j, 2**J * 3**o)
        shift = Q(2**j * E - 2**J * e, 2**J * 3**o)
        full = True
        for end in (2, 3):
            modulus = 2 ** (J + end + 1)
            r = (2 ** (J + end) - E) * pow(3**O, -1, modulus) % modulus
            if any(((slope * z + shift).denominator != 1 for z in (r, r + modulus))):
                full = False
        if full:
            forward = False
            for k in range(len(W) + 1):
                a, b, c = state(W[:k])
                if (slope, shift) == (Q(3**b, 2**a), Q(c, 2**a)):
                    forward = True
            integral.append(
                {
                    "W": list(W),
                    "V": list(V),
                    "slope": str(slope),
                    "shift": str(shift),
                    "forward_prefix": forward,
                }
            )
    extra = [r for r in integral if not r["forward_prefix"]]
    require(
        extra
        == [
            {"W": [3], "V": [2], "slope": "3/2", "shift": "0", "forward_prefix": False}
        ],
        "extra == [{'W': [3], 'V': [2], 'slope': '3/2', 'shift': '0', 'forward_prefix': False}]",
    )
    require(
        (27 * 5864 + 8) // 16 == (9 * 8796 + 4) // 8 == 9896,
        "(27 * 5864 + 8) // 16 == (9 * 8796 + 4) // 8 == 9896",
    )
    residues = [0]
    levels = []
    for T in range(1, 23):
        residues = [
            r + bit * 2 ** (T - 1)
            for r in residues
            for bit in (0, 1)
            if admissible(r + bit * 2 ** (T - 1), T)
        ]
        S = set(residues)
        if T >= 4:
            inv9 = pow(9, -1, 2**T)
            inv27 = pow(27, -1, 2**T)
            require(
                all(((8 * z - 4) * inv9 % 2**T in S for z in S)),
                "all(((8 * z - 4) * inv9 % 2 ** T in S for z in S))",
            )
            require(
                all(((16 * z - 8) * inv27 % 2**T in S for z in S)),
                "all(((16 * z - 8) * inv27 % 2 ** T in S for z in S))",
            )
            for z in residues:
                if z % 16 == 8:
                    require(
                        admissible(3 * z // 2, T - 1), "admissible(3 * z // 2, T - 1)"
                    )
        levels.append({"T": T, "size": len(S)})
    for v in range(1, 100):
        y = Q(27 * v + 1, 2)
        if y.denominator == 1:
            p2 = 4 * v * 3
            p3 = 8 * v
            require(
                Q(8 * y - 4, 9) == p2 and Q(16 * y - 8, 27) == p3,
                "Q(8 * y - 4, 9) == p2 and Q(16 * y - 8, 27) == p3",
            )
            require(
                p2 % 3 == 0 and (2 * p2 - 1) % 9 != 0,
                "p2 % 3 == 0 and (2 * p2 - 1) % 9 != 0",
            )
    return {
        "full_integral_replacements": integral,
        "extra": extra,
        "finite_cylinder_levels": levels,
        "witness": [5864, 8796, 9896],
        "inverse_branching_bound": "at most two vertices at each inverse depth",
    }


def telescoping_and_fourier():
    error = 1 - Q(27, 243)
    require(error**2 < Q(27, 8), "error ** 2 < Q(27, 8)")
    require(Q(27, 243) + error == 1, "Q(27, 243) + error == 1")
    x0 = 1000
    rho = Q(19, 64)
    delta = -rho * x0
    require(
        max(Q(0), delta) == Q(0) + max(Q(0), -delta) - rho * x0,
        "max(Q(0), delta) == Q(0) + max(Q(0), -delta) - rho * x0",
    )
    require(
        (9 * 4 - 4) // 8 == 4 and (8 * 4 + 4) // 9 == 4,
        "(9 * 4 - 4) // 8 == 4 and (8 * 4 + 4) // 9 == 4",
    )
    qpair = (32380, 32188, 101188, 100588)
    require(
        all((z % 3 == 1 and z % 8 == 4 for z in qpair)),
        "all((z % 3 == 1 and z % 8 == 4 for z in qpair))",
    )
    require(
        (25 * qpair[0] + 4) // 8 == qpair[2], "(25 * qpair[0] + 4) // 8 == qpair[2]"
    )
    require(
        (25 * qpair[1] + 4) // 8 == qpair[3], "(25 * qpair[1] + 4) // 8 == qpair[3]"
    )
    return {
        "Fourier_subgroup": {"N": 243, "F": 27, "P": 1, "error": str(error)},
        "early_stop_initial": str(rho * x0),
        "signed_anchor": 4,
        "quinary_pair": qpair,
    }
