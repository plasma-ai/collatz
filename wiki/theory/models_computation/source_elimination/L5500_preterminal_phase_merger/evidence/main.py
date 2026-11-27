"""Exact evidence for the L5500 original-source progression.

Run from the repository root using uv run --no-sync python and this path.
Checks all native letters on 32 lifts, affine word identities, the base
guard and universal rank constants, compressed L5493 inclusion, signed
occupation boundaries and four complete native control cycles. Integer
and Fraction arithmetic; no external files, no giant powers, no randomness.
A few seconds or less. The written proof extends the finite guard to all
lifts; neither this check nor that family implies global source coverage.
"""

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
W = "OOE" * 12 + "EOEO" + "O" * 6 + "EOEOEOEEO" + "OEE"
V = "OOEOOEO"


def check(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise RuntimeError(name)


def step(x, multiplier=3, offset=1):
    return (multiplier * x + offset) // 2 if x % 2 else x // 2


def rank(x):
    while x % 2 == 0:
        x //= 2
    x += 1
    while x % 3 == 0:
        x = 2 * (x // 3)
    return x


def native(x, word):
    path = [x]
    for letter in word:
        check((x % 2 == 1) == (letter == "O"), "native letter")
        x = step(x)
        check(x > 0, "positive intermediate")
        path.append(x)
    return path


def affine(a, b, word):
    for letter in word:
        if letter == "O":
            a, b = 3 * a / 2, (3 * b + 1) / 2
        else:
            a, b = a / 2, b / 2
    return a, b


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check((-117065 * pow(3**32, -1, 2**22)) % 2**22 == 2902327,
          "unique binary K guard")
    check(7096631 % 2**22 == 2902327 and 7096631 % 3 == 2,
          "combined original guard")
    check(12582912 == 3 * 2**22 and len(W) == 58 and len(V) == 7,
          "cylinder modulus and actual clocks")
    lhs = affine(Fraction(81), Fraction(-19), "OEE")
    rhs = affine(Fraction(16), Fraction(-5), V)
    check(lhs == rhs == (Fraction(243, 8), Fraction(-7)),
          "exact changed-companion identity")
    source = affine(Fraction(2**36), Fraction(-5), W[:-3])
    check(source == (Fraction(81 * 3**32, 2**19),
                     Fraction(81 * 117065, 2**19) - 19),
          "source prefix affine identity")
    gap = 9 * 2**55 - 160 * 3**32
    debt = 160 * 117065 - 4 * 2**19
    check(gap == 27775942954381152 and debt == 16633248 and gap > debt > 0,
          "rank inequality for every positive K")
    for j in range(32):
        K = 7096631 + 12582912 * j
        numerator = 3**32 * K + 117065
        check(numerator % 2**22 == 0, "integral X divisible by eight")
        X = numerator // 2**19
        n, m = 2**36 * K - 5, 16 * X - 5
        ns, ms = native(n, W), native(m, V)
        check(ns[55] == 81 * X - 19 and ns[-1] == ms[-1] == 243 * X // 8 - 7,
              "literal original meeting")
        check(rank(n) == n + 1 and rank(m) == (32 * X - 8) // 3,
              "exact canonical ranks")
        check(5 * rank(m) < 3 * rank(n), "original-rank contraction")
        h = Counter(ns[:-1])
        h.subtract(ms[:-1])
        boundary = Counter(h)
        for x, coefficient in h.items():
            boundary[step(x)] -= coefficient
        check({x: c for x, c in boundary.items() if c} == {n: 1, m: -1},
              "signed occupation boundary")
        if j == 0:
            check((n, m, ns[-1]) == (487676768908476411, 401312271601313147,
                                      761866265618117930), "base witness")
    B0, period = 5147983394940318, 18530201888518410
    check(B0 >= 3 and period == 10 * 3**32, "terminal family range and period")
    check(pow(2, B0 + 19, 3**33) == 117065 + 2 * 3**32,
          "terminal-family K is integral and two modulo three")
    check(pow(2, period, 3**33) == 1, "all giant-family exponent lifts")
    check((-117065 * pow(3**32, -1, 2**22)) % 2**22 == 7096631 % 2**22,
          "giant family in the whole original progression")
    cycles = [(3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [13, 33, 83, 208, 104, 52, 26]),
              (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    for multiplier, offset, cycle in cycles:
        check([step(x, multiplier, offset) for x in cycle] == cycle[1:] + cycle[:1],
              "complete native control cycle")
        mass = {x: Fraction(1, (x + 1)**2) for x in cycle}
        moved = {step(x, multiplier, offset): a for x, a in mass.items()}
        check(set(moved) == set(cycle) and sum(moved.values()) == sum(mass.values()) > 0,
              "positive control-cycle mass preserved")
        check(step(487676768908476411, multiplier, offset) % 2 == 0,
              "control fails the actual original OO guard")
    print("32 original lifts; exact phase words, rank bound, giant-family inclusion and controls")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
