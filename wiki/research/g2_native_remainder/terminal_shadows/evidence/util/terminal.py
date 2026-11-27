"""Fixed prime-denominator terminal shadows of arbitrary ordinary sources.

Tests exact native guards and carry/adjacent-shadow formulas. Finite integer
orbits and rational controls do not supply an infinite-source height bound.
"""

import math
import random
from fractions import Fraction as F

from .obligations import require


def step(x, multiplier=3, sign=1):
    return multiplier * x / 2 if x.numerator % 2 == 0 else (x + sign) / 2


def orbit(r, limit=3000, multiplier=3, sign=1):
    z = F(r)
    states = [z]
    ones = [0]
    seen = {}
    repeat = None
    for t in range(limit):
        if z in seen and repeat is None:
            repeat = (seen[z], t)
        seen[z] = t
        b = int(z.numerator % 2 == 0)
        ones.append(ones[-1] + b)
        z = step(z, multiplier, sign)
        states.append(z)
    return (states, ones, repeat)


def shadows(r, length, offset=0, multiplier=3, sign=1, replay=False):
    p = F(-1, 5 if multiplier == 3 else 7)
    zs, os, cycle_s = orbit(r, length + 1, multiplier, sign)
    ys, vs, cycle_o = orbit(F(r, 2) + offset, length, multiplier, sign)
    rows = []
    for t in range(1, length + 1):
        k = os[t] - vs[t - 1]
        ak = F(multiplier) ** k
        B = ak * ys[t - 1] - zs[t]
        w = (B + p) / ak
        if replay:
            a = p
            for state in reversed(zs[:t]):
                a = 2 * a / multiplier if state.numerator % 2 == 0 else 2 * a - sign
            require(
                (a - F(r)).numerator % (1 << t) == 0,
                "(a - F(r)).numerator % (1 << t) == 0",
            )
            A = a / 2 + offset
            v = A
            for state in ys[: t - 1]:
                require(
                    v.numerator % 2 == state.numerator % 2,
                    "v.numerator % 2 == state.numerator % 2",
                )
                v = step(v, multiplier, sign)
            require(v == w, "v == w")
        q = w.denominator
        while q % multiplier == 0:
            q //= multiplier
        require(q == p.denominator and w != 0, "q == p.denominator and w != 0")
        rows.append((k, B, w))
    for t in range(1, length):
        k, B, w = rows[t - 1]
        source_one = int(zs[t].numerator % 2 == 0)
        output_one = int(ys[t - 1].numerator % 2 == 0)
        kn, Bn, wn = rows[t]
        require(kn == k + source_one - output_one, "kn == k + source_one - output_one")
        require(
            Bn
            == (
                multiplier**source_one * B
                + F(multiplier) ** kn * sign * (1 - output_one)
                - sign * (1 - source_one)
            )
            / 2,
            "Bn == (multiplier ** source_one * B + F(multiplier) ** kn * sign * (1 - output_one) - sign * (1 - source_one)) / 2",
        )
        rewound = 2 * wn / multiplier if output_one else 2 * wn - sign
        d = (F(2, multiplier) - 1) * p if source_one else p - sign
        require(
            rewound - w == d / F(multiplier) ** k,
            "rewound - w == d / F(multiplier) ** k",
        )
    return (rows, zs, ys, cycle_s, cycle_o)


def main():
    checked = 0
    random.seed(144)
    cases = [4, 6, 8, 10, 12, 28, 54, 108, 1000]
    cases += [2 * random.randrange(2, 100000) for _ in range(50)]
    for r in cases:
        rows, zs, ys, cs, co = shadows(r, 60, replay=True)
        checked += len(rows)
        C = max((max(abs(w.numerator), w.denominator) for _, _, w in rows))
        for k, _, _ in rows[:-1]:
            require(F(3) ** k <= F(18, 5) * C * C, "F(3) ** k <= F(18, 5) * C * C")
            require(
                F(3) ** (-k) <= 15 * (3 * C + 1), "F(3) ** (-k) <= 15 * (3 * C + 1)"
            )
    maximum = None
    failures_linear = []
    failures_square = []
    for r in range(4, 2002, 2):
        zs, os, cs = orbit(r, 700)
        ys, vs, co = orbit(F(r, 2), 700)
        require(cs is not None and co is not None, "cs is not None and co is not None")
        require(
            set(zs[cs[0] : cs[1]]) == {F(2), F(3)},
            "set(zs[cs[0]:cs[1]]) == {F(2), F(3)}",
        )
        require(
            set(ys[co[0] : co[1]]) == {F(2), F(3)},
            "set(ys[co[0]:co[1]]) == {F(2), F(3)}",
        )
        end = max(cs[1], co[1] + 1) + 4
        rows, _, _, _, _ = shadows(r, end)
        C = max((max(abs(w.numerator), w.denominator) for _, _, w in rows))
        score = math.log(C, r)
        if maximum is None or score > maximum["exponent"]:
            it = max(
                range(len(rows)),
                key=lambda j: max(abs(rows[j][2].numerator), rows[j][2].denominator),
            )
            maximum = dict(
                r=r,
                height=C,
                exponent=score,
                t=it + 1,
                K=rows[it][0],
                B=str(rows[it][1]),
                w=str(rows[it][2]),
            )
        if C > r and len(failures_linear) < 4:
            failures_linear.append(dict(r=r, height=C))
        if C > r * r and len(failures_square) < 4:
            failures_square.append(dict(r=r, height=C))
    controls = {}
    for label, r, offset, a, sign in [
        ("negative_cycle", -4, 0, 3, 1),
        ("minus_cycle", 4, 0, 3, -1),
        ("five_cycle", 40, -1, 5, 1),
    ]:
        rows, _, _, _, _ = shadows(r, 160, offset, a, sign, replay=True)
        controls[label] = dict(
            first_K=rows[0][0],
            last_K=rows[-1][0],
            first_height=max(abs(rows[0][2].numerator), rows[0][2].denominator),
            last_height=max(abs(rows[-1][2].numerator), rows[-1][2].denominator),
            zero_shadows=sum((w == 0 for _, _, w in rows)),
        )
    result = dict(
        replayed_prefixes=checked,
        ordinary_sources=999,
        max_required_power=maximum,
        linear_price_failures=failures_linear,
        square_price_failures=failures_square,
        controls=controls,
    )
    return result
