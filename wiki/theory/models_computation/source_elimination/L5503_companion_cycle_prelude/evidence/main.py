"""Exact original-source checks for the companion-cycle prelude."""

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
D = 51079351815574102148
C = 2**64 + D
X0 = 2845774708859980
W = "OOE" * 12 + "EOEO" + "O" * 6 + "EOEOEOEEO"


def check(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise RuntimeError(name)


def step(n, multiplier=3, offset=1):
    return (multiplier * n + offset) // 2 if n % 2 else n // 2


def rank(n):
    check(n > 0, "positive rank input")
    while n % 2 == 0:
        n //= 2
    n += 1
    while n % 3 == 0:
        n = n // 3 * 2
    return n


def walk(n, word):
    path = [n]
    for letter in word:
        check((letter == "O") == (n % 2 == 1), "native letter")
        n = step(n)
        check(n > 0, "positive intermediate")
        path.append(n)
    return path


def original(r, lift):
    h, exponent = 3 * r, 2 * r + 3
    a = (3**7 * X0 - 295) * pow(2, -h - 9, 3**40) % 3**40
    b = 71 * pow(3, -exponent, 128) % 128
    vp = a + 3**40 * ((b - a) * pow(3**40, -1, 128) % 128)
    vp += 128 * 3**40 * lift
    numerator = 2**(h + 9) * vp + 295 - 3**7 * X0
    check(numerator % 3**40 == 0, "exact original congruence")
    j = numerator // 3**40
    check(j >= 0 and vp > 0 and vp % 2 == 1 and vp % 3 != 0,
          "positive original and unit cofactor")
    k = 805175 + 3 * 2**19 * j
    n = 2**36 * k - 5
    x = X0 + 3**33 * j
    check(3**8 * x == 3 * 2**(h + 9) * vp + 885,
          "original two-prime equation")
    return n, vp


def controls():
    cycles = [(3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [13, 33, 83, 208, 104, 52, 26]),
              (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    n, _ = original(24, 0)
    for multiplier, offset, cycle in cycles:
        check([step(x, multiplier, offset) for x in cycle] == cycle[1:] + cycle[:1],
              "complete native control cycle")
        masses = {x: Fraction(1, (x + 1)**2) for x in cycle}
        moved = {step(x, multiplier, offset): mass for x, mass in masses.items()}
        check(set(moved) == set(cycle) and sum(moved.values()) == sum(masses.values()) > 0,
              "positive control mass preserved")
        check(n % 4 == 3 and step(n, multiplier, offset) % 2 == 0,
              "native control fails original OO entry")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check(2**64 > 3**40 and
          6 * (2**64 - 3**40) + 4 * 3**40 - C > 0,
          "uniform companion eligibility base")
    check(3**89 - 2**141 == 121728039546242915938501042411197258432931,
          "exact no-payment base")
    check((71 * pow(9, -1, 128) - 5) % 128 == 74,
          "terminal companion residue")
    count = 0
    for r in [*range(24, 41), 42, 64, 128]:
        h = 3 * r
        for lift in (0, 1, 3):
            n, vp = original(r, lift)
            threshold = n + 1
            u = 3 * 2**h * vp - 1
            z = 3**(2 * r + 3) * vp
            m = u - 4
            source = walk(n, W + "EOEO" + "OOO" + "EO" + "OEO" * r + "E" * 6)
            companion = walk(m, "OOE" * r + "EOEEEO")
            check(z % 128 == 71 and 3**40 * threshold == 2**64 * u - D,
                  "exact guard and unchanged original threshold")
            check(source[64] == 9 * u + 2 and source[64 + h] == z - 7 and
                  companion[h] == z // 9 - 5,
                  "both variable-clock phase endpoints")
            check(source[-1] == companion[-1] == (z - 7) // 64 and
                  len(source) - 1 == 70 + h and len(companion) - 1 == h + 6,
                  "literal merger and original clocks")
            check(rank(m) == m + 1 < threshold and rank(n) == threshold,
                  "canonical original-rank eligibility")
            check(min(map(rank, source)) == threshold and
                  rank(source[-1]) == (z + 57) // 96,
                  "every source rank remains unpaid")
            occupation = Counter(source[:-1])
            occupation.subtract(companion[:-1])
            boundary = Counter(occupation)
            for value, coefficient in occupation.items():
                boundary[step(value)] -= coefficient
            check({x: c for x, c in boundary.items() if c} == {n: 1, m: -1},
                  "signed original-label boundary")
            check(sum(abs(c) for c in occupation.values()) <= 76 + 2 * h,
                  "original-atom cost multiplier")
            if r == 24 and lift == 0:
                check(n == 31184752240130994806373382679040877773455355 and
                      m == 20552883676606827715979143528106865847173115,
                      "resolved original witness")
            count += 1
    check(count == 60, "complete original grid")
    controls()
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
