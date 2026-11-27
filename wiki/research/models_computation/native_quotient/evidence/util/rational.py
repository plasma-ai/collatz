"""Free-bit modulo-35 paths and their exact native obstruction."""
from fractions import Fraction

from .common import need


def run():
    inv2 = pow(2, -1, 35)
    layer = [((d, (10 * pow(3, d, 35) - 1) % 35, 0), d, "")
             for d in range(12)]
    found = None
    for depth in range(1, 9):
        following = []
        for (e, c, phase), d, word in layer:
            b = int(phase < 4)
            for a in (0, 1):
                ep = (e + a - b) % 12
                cp = (pow(3, a, 35) * c + a - pow(3, ep, 35) * b) * inv2 % 35
                following.append(((ep, cp, (phase + 1) % 8), d, word + str(a)))
        hits = [(d, w) for (e, c, _), d, w in following if e == c == 0]
        if hits:
            found = depth, sorted(hits)
            break
        layer = following
    need(found == (7, [(0, "1001101"), (11, "1011101")]),
         "complete shortest free-companion paths modulo 35")
    for d in range(-1200, 1201):
        z = Fraction(3) ** d * Fraction(363, 35) - 1
        need(z.denominator % 2 == 1 and z.numerator % 2 == 0,
             "every tested exponent lift has an even first companion letter")
    return {"depth": found[0], "paths": found[1]}
