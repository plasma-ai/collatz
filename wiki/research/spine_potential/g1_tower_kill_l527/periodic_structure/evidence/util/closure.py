"""Direct closure, exact-valuation, cofactor and counterexample fixtures."""

from fractions import Fraction
from math import gcd
from random import Random

from checks import check


def data(word, q):
    total = prefix = 0
    for k in word:
        total = q * total + (1 << prefix)
        prefix += k
    return total, (1 << prefix) - q ** len(word)


def banks(word, q, sign):
    numerator, denominator = data(word, q)
    source = Fraction(sign * numerator, denominator)
    values = []
    m = source
    for k in word:
        values.append(m)
        z = q * m + sign
        check(z > 0 and z.denominator % 2 == 1, "Positive odd-denominator edge")
        check((z.numerator & -z.numerator).bit_length() - 1 == k,
              "Exact rational or integer valuation")
        m = z / (1 << k)
        check(gcd(m.numerator * m.denominator, 2 * q) == 1, "Natural unit bank")
    check(m == source, "Complete rational or integer return")
    return values


rng = Random(10762)
for _ in range(2000):
    q = rng.choice((3, 5, 9, 25, 27, 81))
    a = tuple(rng.randrange(1, 10) for _ in range(rng.randrange(1, 7)))
    b = tuple(rng.randrange(1, 10) for _ in range(rng.randrange(1, 7)))
    sa, da = data(a, q)
    sb, db = data(b, q)
    sab, dab = data(a + b, q)
    check(sab == q ** len(b) * sa + (1 << sum(a)) * sb, "Block numerator")
    check(dab == (1 << sum(a)) * db + q ** len(b) * da, "Block denominator")
    sr, dr = data(a[1:] + a[:1], q)
    check(dr == da and (1 << a[0]) * sr == q * sa + da, "Rotation identity")
    check(gcd(sr, dr) == gcd(sa, da), "Rotation gcd")
    ss, dd = data(a * 3, q)
    check(Fraction(ss, dd) == Fraction(sa, da), "Repetition point")

fixtures = (
    (3, 1, (2,), (1,)),
    (3, -1, (1,), (1,)),
    (3, -1, (1, 2), (5, 7)),
    (3, -1, (1, 1, 1, 2, 1, 1, 4), (17, 25, 37, 55, 41, 61, 91)),
    (9, -1, (3,), (1,)),
    (5, 1, (1, 4), (1, 3)),
    (5, 1, (1, 1, 5), (13, 33, 83)),
    (5, 1, (1, 3, 3), (17, 43, 27)),
)
for q, sign, word, expected in fixtures:
    check(tuple(banks(word, q, sign)) == expected, "Exact retained integer cycle")

for q, a, b, c, source, minimum in (
    (3, (1,1,2,1,2,2,1,3), (4,1,1,1,2,1,1,2), 2,
     Fraction(3839, 233), Fraction(647, 233)),
    (9, (3,4,2,5,3,2,2,4,5,2,3), (4,4,3,5,5,4,2,2,2,2,2), 8,
     Fraction(46787849375, 425525537), Fraction(727743635, 425525537)),
):
    x, y = 1 << sum(a), q ** len(a)
    sa, _ = data(a, q)
    sb, _ = data(b, q)
    check(sb - sa == c * (x + y), "New repunit cancellation")
    values = banks(a + b, q, 1)
    check(values[0] == source and min(values) == minimum > 1, "Strong rational fixture")
    check(len(set(values)) == len(values), "Primitive concatenation")
    check(source.denominator * 7 == x - y, "Partial old-cofactor cancellation")

for source, word, expected in (
    (455, (12,1,1,4,1), 59), (469, (1,3,7,5,3), 53),
):
    m = source
    for k in word:
        z = 9 * m + 1
        check((z & -z).bit_length() - 1 == k, "Ordering counterexample valuation")
        m = z >> k
        check(gcd(m, 18) == 1, "Ordering counterexample unit")
    check(m == expected and sum(word) == 19, "Ordering counterexample return")

check(3 ** 2048 > 1440 ** 16 * 2048 ** 224, "Negative-three spread anchor")
check(Fraction(8, 3) ** 8 > 2048, "Elementary logarithm anchor at 2048")
check(Fraction(8, 3) ** 7 > 720, "Elementary logarithm anchor at 720")
check(Fraction(65536, 720 * 16) > 4, "Floor-safe strip threshold")
print("Exact closure and all eight integer control fixtures passed.", flush=True)
