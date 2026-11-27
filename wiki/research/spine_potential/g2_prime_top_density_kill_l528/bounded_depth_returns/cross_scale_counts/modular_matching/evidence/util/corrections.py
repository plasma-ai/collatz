"""Exact repetition, deletion and original-window guard witnesses."""

from fractions import Fraction

from . import cylinders as arithmetic
from .cylinders import require


def state(word):
    J = O = E = 0
    for d in word:
        E = 3**d * E + 2 ** (J + d)
        J += d + 1
        O += d
    return (J, O, E)


def cylinder(word, terminal_depth=2):
    J, O, E = state(word)
    modulus = 2 ** (J + terminal_depth + 1)
    residue = (2 ** (J + terminal_depth) - E) * pow(3**O, -1, modulus) % modulus
    return (residue, modulus)


def corrections():
    y, yp = (60, 68)
    w = Fraction(8 * y - 4, 9)
    require(
        arithmetic.valuation(y) == arithmetic.valuation(yp) == 2,
        "Exact obligation: arithmetic.valuation(y) == arithmetic.valuation(yp) == 2",
    )
    require(
        Fraction(9, 8) * y + Fraction(1, 2) == yp,
        "Exact obligation: Fraction(9, 8) * y + Fraction(1, 2) == yp",
    )
    require(
        w.denominator == 9 and (9 * w + 4) / 8 == y,
        "Exact obligation: w.denominator == 9 and (9 * w + 4) / 8 == y",
    )
    require((yp - y) % 3 != 0, "Exact obligation: (yp - y) % 3 != 0")
    prefix = (2, 3)
    appended = 3
    J, O, E = state(prefix)
    Ares, A = cylinder(prefix + (appended,))
    deletion = []
    for m in range(3):
        z0 = Ares + m * A
        z = z0
        history = [z]
        for d in prefix + (appended,):
            require(
                arithmetic.valuation(z) == d,
                "Exact obligation: arithmetic.valuation(z) == d",
            )
            z = (3**d * z + 2**d) // 2 ** (d + 1)
            history.append(z)
        zi, zi1 = history[-2:]
        znew = Fraction(2**J * zi1 - E, 3**O)
        require((zi1 - zi) % 3**O == 0, "Exact obligation: (zi1 - zi) % 3 ** O == 0")
        require(
            znew.denominator == 1 and znew > z0,
            "Exact obligation: znew.denominator == 1 and znew > z0",
        )
        zz = int(znew)
        for d in prefix:
            require(
                arithmetic.valuation(zz) == d,
                "Exact obligation: arithmetic.valuation(zz) == d",
            )
            zz = (3**d * zz + 2**d) // 2 ** (d + 1)
        require(zz == zi1, "Exact obligation: zz == zi1")
        deletion.append({"start": z0, "anchors": history, "new_start": int(znew)})
    return {
        "adic_predecessor": {"y": y, "yp": yp, "w": str(w)},
        "deletion_prefix": list(prefix),
        "deleted_depth": appended,
        "deletion_witnesses": deletion,
    }


def run():
    result = corrections()
    F, _ = arithmetic.future_set(18)
    P, _, _ = arithmetic.past_set(18)
    a, p = 393212, 351212
    require(a in F and p in P and a - p == 42000, "original nonzero window witness")
    require(arithmetic.direct_future(a, 19), "original future window accepted")
    require(not arithmetic.direct_future(a, 59), "longer future window differs")
    z, time = a, 0
    while time < 19:
        d = arithmetic.valuation(z)
        require(d in (2, 3), "literal short future depths")
        z = (3**d * z + 2**d) // 2 ** (d + 1)
        time += d + 1
    require(
        (time, z, arithmetic.valuation(z)) == (19, 1195736, 3),
        "exact original terminal guard",
    )
    require(
        11**4 > 11 * 9**3 + 9**4 and 11**10 < 8 * 9**10,
        "future word entropy upper bound",
    )
    require(4**3 > 4 * 3**2 + 3**3 and 4**15 < 3**19, "past word entropy upper bound")
    require(19**4 < 2**17 and 7**4 > 3**7, "two-prime contraction margin")
    result["original_window_pair"] = [a, p, time, z]
    return result
