"""Exact state compatibility and the gcd-of-native-returns obstruction."""

from .checks import require


def run():
    from fractions import Fraction as F
    from collections import Counter

    P = (1, 2, 1, 2, 2)
    Q = (1, 2, 1, 2, 1, 2, 2)
    c = F(319, 13)
    b = F(2187, 2048)
    d = F(729, 208)
    C = F(1684, 13)
    lam2 = F(1055729, 1029105)
    K3 = 13456249
    lam3a = 1 + F(13 * 2048 * (2187 + 2048), 243 * K3)
    lam3b = 1 + F(13 * 2048**2, 243 * K3)

    def vp(z, p):
        num, den = (z.numerator, z.denominator)
        e = 0
        while num % p == 0:
            num //= p
            e += 1
        while den % p == 0:
            den //= p
            e -= 1
        return e

    require(vp(lam2, 5) == -1, "vp(lam2, 5) == -1")
    require(vp(lam3a, 5) == vp(lam3b, 5) == 0, "vp(lam3a, 5) == vp(lam3b, 5) == 0")
    sw = Q * 3 + P * 4 + Q * 2 + P * 3
    require((len(sw), sum(sw)) == (70, 111), "(len(sw), sum(sw)) == (70, 111)")
    require(2**111 > 3**70, "2 ** 111 > 3 ** 70")
    counts = Counter()
    witness = []
    for u in range(1, 4151, 2):
        if u % 3 == 0:
            continue
        y = -F(u, 139)
        start = y
        word = []
        for _ in range(7):
            z = 3 * y + 1
            if not z:
                break
            e = (abs(z.numerator) & -abs(z.numerator)).bit_length() - 1
            if e < 1:
                break
            y = z / 2**e
            word.append(e)
        if y != start or len(word) != 7 or sum(word) != 11:
            continue
        counts["seven-step candidates"] += 1
        lam = F(44341 + 13 * u, 93312)
        aa, bb = (lam, c)
        bounda = F(16, 3) * b * b
        boundb = F(16, 3) * (b + 1) * d + C
        bad = None
        for j, e in enumerate(word * 2):
            aa, bb = (3 * aa, 3 * bb + 1)
            if aa > bounda or (aa == bounda and bb >= boundb):
                bad = (j, aa - bounda, bb - boundb)
            aa, bb = (aa / 2**e, bb / 2**e)
        require(bad is not None, "bad is not None")
        counts["leading-or-tie obstruction"] += 1
        if lam == 1:
            require(bad[1:] == (0, 0), "bad[1:] == (0, 0)")
            counts["identity tie"] += 1
        witness.append((u, tuple(word), bad))
    require(
        counts
        == {
            "seven-step candidates": 60,
            "leading-or-tie obstruction": 60,
            "identity tie": 1,
        },
        "counts == {'seven-step candidates': 60, 'leading-or-tie obstruction': 60, 'identity tie': 1}",
    )
