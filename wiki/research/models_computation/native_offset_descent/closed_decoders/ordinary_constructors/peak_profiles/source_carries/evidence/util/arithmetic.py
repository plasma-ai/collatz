"""Exact scope witnesses, independent of discovery output."""

from fractions import Fraction as F
from math import gcd

from .checks import require
from .exact import P, Q, affine, compose, data, follow, lines, v2, value


def run():
    D = 2**130 - 3**82
    K = (3**21 - 2**33) // 139
    require(D > 0 and D % 5 == 0, "order witness source conductor")
    require(pow(2, 24, 5) == pow(3, 24, 5) == 1, "necessary orders")
    require(K % 5 == 4 and gcd(D, K) == 1, "order converse fails")
    D, S = 2**54 - 3**34, 4235 * 2**32
    require((D % 25, S % 25) == (15, 10), "quotient lift")
    require((S // 5) * pow(D // 5, -1, 5) % 5 == 4, "actual residue")
    for d in range(1, 64, 2):
        for s in range(1, 7 * d + 1):
            bound = (s + d - 1) // d
            modulus = 2 ** (d * bound).bit_length()
            residue = s * pow(d, -1, modulus) % modulus
            require((residue <= bound) == (s % d == 0), "size-residue detector")

    H = F(1184947, 1990656), F(-9017089, 1990656)
    B, A = P + Q, P + P + Q
    b = tuple(map(int, "121112122123"))
    a = tuple(map(int, "11131113112122123"))
    for source, target in ((B, b), (A, a)):
        require(data(source)[:2] == data(target)[:2], "reset both counts")
        require(compose(affine(target), H) == compose(H, affine(source)), "reset row")
    f = affine(B)
    inverse = 1 / f[0], -f[1] / f[0]
    productions = lines(b, compose(H, inverse)) + lines(a, H)
    offending = F(31993569, 4194304), F(-166251803, 4194304)
    require(offending in productions, "actual charged production")
    threshold = (-F(4, 3) - offending[1]) / (offending[0] - F(16, 3))
    require(threshold == F(481978193, 28871843), "height threshold")
    require(threshold < F(595002959, 5077565), "failure on mixed domain")
    sw, tw = A + A + B, a + a + b
    f = affine(sw)
    x = f[1] / (1 - f[0])
    y = value(H, x)
    xx, ps = follow(x, sw)
    yy, pt = follow(y, tw)
    require(xx == x and yy == y, "native rational closure")
    require(max(ps) == F(603043725270668193546044, 581794846086789331463), "source maximum")
    require(max(pt) == F(840536159327513103834248, 581794846086789331463), "target maximum")
    require(max(pt) > max(ps), "common reset height failure")

    # These failures occur at an actual greatest A cut, with native guards.
    n, E, N = data(A)
    precision = E + 1
    r = (2**E - N) * pow(3**n, -1, 2**precision) % 2**precision
    failures = (
        ((F(1), F(-2)), (2, 1, 2, 1, 1), (F(729, 128), F(-67, 128))),
        ((F(1, 2), F(3, 2)), (1, 1, 1, 1), (F(243, 32), F(1151, 32))),
        ((F(1, 5), F(0)), (1, 1, 1, 1, 1, 1), (F(2187, 320), F(10295, 320))),
    )
    for initial, word, charged in failures:
        a0, b0 = initial
        for e in word:
            a0, b0 = 3 * a0, 3 * b0 + 1
            require(v2(a0 * r + b0) == e < v2(a0) + precision, "failed entry native prefix")
            a0, b0 = a0 / 2**e, b0 / 2**e
        prod = 3 * a0, 3 * b0 + 1
        require(prod == charged, "literal greatest-cut entry charge")
        require(prod[0] > F(16, 3) and prod[1] > -F(4, 3), "entry raises full maximum")
    _, ps = follow(F(335), (1, 1, 1, 3, 2, 1, 1, 1), ordinary=True)
    _, pt = follow(F(169), (2, 1, 1, 1, 1, 1, 1, 2), ordinary=True)
    require((max(ps), max(pt)) == (3400, 4372), "unbuffered ordinary path control")
