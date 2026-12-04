"""Native full-height controls and literal certificate reconstruction."""

from .checks import require


def run():
    from fractions import Fraction as F

    def aff(w, m=3, c=1):
        a, b = (F(1), F(0))
        for e in w:
            a, b = (m * a / 2**e, (m * b + c) / 2**e)
        return (a, b)

    def cycle(w, x, m=3, c=1):
        y = x
        prods = []
        for e in w:
            v = m * y + c
            require(
                v != 0 and (abs(v.numerator) & -abs(v.numerator)).bit_length() - 1 == e,
                "v != 0 and (abs(v.numerator) & -abs(v.numerator)).bit_length() - 1 == e",
            )
            prods.append(v)
            y = v / 2**e
        require(y == x, "y == x")
        return max(prods)

    for sw, x, tw, y, ms, mt in [
        (
            (1, 2, 1, 2, 3, 2),
            F(1469, 1319),
            (1, 1, 1, 1, 2, 5),
            F(697, 1319),
            F(14444, 1319),
            F(27980, 1319),
        ),
        (
            (1, 2, 1, 1, 1, 5, 2),
            F(4823, 6005),
            (1, 1, 2, 1, 1, 2, 5),
            F(2707, 6005),
            F(141728, 6005),
            F(107492, 6005),
        ),
    ]:
        require(
            cycle(sw, x) == ms and cycle(tw, y) == mt,
            "cycle(sw, x) == ms and cycle(tw, y) == mt",
        )
    for x, m, c, w, expect in [
        (5, 3, -1, (1, 2), 20),
        (17, 3, -1, (1, 1, 1, 2, 1, 1, 4), 272),
        (13, 5, 1, (1, 1, 5), 416),
        (17, 5, 1, (1, 3, 3), 216),
    ]:
        require(cycle(w, F(x), m, c) == expect, "cycle(w, F(x), m, c) == expect")
    require(cycle((1, 5, 1), F(33), 5) == 416, "cycle((1, 5, 1), F(33), 5) == 416")
    require(cycle((1, 3, 3), F(17), 5) == 216, "cycle((1, 3, 3), F(17), 5) == 216")
    for p in (1, 2, 7):
        require(cycle((2,) * p, F(1)) == 4, "cycle((2,) * p, F(1)) == 4")
    A = (1, 2)
    B = (1, 2, 4)
    H = (F(71, 72), F(-5, 72))
    G = (F(71, 27), F(-2, 27))

    def co(f, g):
        return (g[0] * f[0], g[0] * f[1] + g[1])

    for s, t, f, g in [
        (A, A, H, H),
        (B, (2, 2), H, G),
        (B, (2, 3, 2), G, G),
        (A, (2, 2, 2), G, H),
    ]:
        require(co(f, aff(t)) == co(aff(s), g), "co(f, aff(t)) == co(aff(s), g)")
    require(
        co(H, aff((2, 2), 5)) != co(aff(B, 5), G),
        "co(H, aff((2, 2), 5)) != co(aff(B, 5), G)",
    )
    require(H[0] * -5 + H[1] == -5, "H[0] * -5 + H[1] == -5")
