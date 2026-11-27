"""Exact evidence for L5501's complementary earlier-phase macro.

Integer and Fraction arithmetic. Checks the whole-prefix symbolic
certificate, 99 odd-run and 57 variable-clock originals, complete even exits, unpaid outward
lifts, signed boundaries and complete native control cycles. The proof
extends the finite checks to the stated unbounded guards. No external
inputs, randomness, global termination premise or independent review.
"""

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
K0, X0, DX = 805175, 2845774708859980, 3**33
W = "OOE" * 12 + "EOEO" + "O" * 6 + "EOEOEOEEO"


def check(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise RuntimeError(name)


def v3(x):
    check(x != 0, "finite ternary valuation")
    s = 0
    while x % 3 == 0:
        x //= 3
        s += 1
    return s


def rank(x):
    check(x > 0, "positive rank input")
    while x % 2 == 0:
        x //= 2
    s = v3(x + 1)
    return (x + 1) // 3**s * 2**s


def step(x, multiplier=3, offset=1):
    return (multiplier * x + offset) // 2 if x % 2 else x // 2


def native(n, word):
    path = [n]
    for c in word:
        check((n % 2 == 1) == (c == "O"), "native positive letter")
        n = step(n)
        check(n > 0, "positive intermediate")
        path.append(n)
    return path


def original(xc, modulus, lift=0):
    j = (xc - X0) * pow(DX, -1, modulus) % modulus
    j += modulus * lift
    return K0 + 3 * 2**19 * j, X0 + DX * j


def prefix_certificate():
    check(K0 % 3 == 2 and (3**32 * K0 + 117065) // 2**19 == X0,
          "original two-prime base")
    check((3**32 * K0 + 117065) % 2**19 == 0,
          "integral original X")
    base = native(2**36 * K0 - 5, W)
    check(len(W) == 55 and base[-1] == 81 * X0 - 19,
          "whole carry prefix at the base")
    a, b = Fraction(2**36), Fraction(-5)
    for c in W:
        if c == "O":
            a, b = 3 * a, 3 * b + 1
        a, b = a / 2, b / 2
    check((a, b) == (Fraction(81 * 3**32, 2**19),
                     Fraction(81 * 117065, 2**19) - 19),
          "whole carry prefix affine identity")
    K, X = original(85, 128)
    n = 2**36 * K - 5
    path = native(n, W + "EOEO" + "OOO")
    a, b = 3 * 2**62, n
    ra, rb = a, n + 1
    count = 0
    for t, value in enumerate(path[:-1]):
        check(b == value and a % 2 == 0, "whole-cylinder native prefix")
        if value % 2:
            s = v3(value + 1)
            check(s < v3(a), "stable exact ternary valuation")
            check(a // 3**s * 2**s >= ra and
                  (b + 1) // 3**s * 2**s >= rb,
                  "universal original-prefix rank inequality")
            count += 1
        elif t < 59:
            check(any(z % 2 for z in path[t + 1:62]),
                  "even prefix reaches a checked odd value")
        if value % 2:
            a, b = 3 * a, 3 * b + 1
        a, b = a // 2, b // 2
    check(count == 41, "complete prefix certificate size")


def terminals():
    check(2**59 - 3**37 == 126176846412426125 > 37359691,
          "all-positive-K companion eligibility")
    check(4 * 2**23 + 3805259 == 37359691,
          "exact companion eligibility constant")
    check(2 * 3**37 > 2**59, "source odd-run rank above original")
    gap_a = Fraction(6561, 256) - Fraction(2**55, 3**32)
    gap_b = Fraction(2**36 * 117065, 3**32) + 4 - Fraction(1141, 256)
    check(gap_a == Fraction(2934293422202152993, 474373168346071296) > 0,
          "terminal no-payment slope")
    check(gap_b == Fraction(1842625897193893643, 474373168346071296) > 0,
          "terminal no-payment constant")
    count = 0
    for h in [*range(3, 33), 64, 128, 256]:
        modulus = 2**(h + 7)
        wc = 5 * pow(3, -h - 1, 8) % 8
        xc = (2**(h + 4) * wc + 47) * pow(243, -1, modulus) % modulus
        for lift in (0, 1, 3):
            K, X = original(xc, modulus, lift)
            n, p = 2**36 * K - 5, (243 * X - 63) // 16
            w = (p + 1) // 2**h
            check(p + 1 == 2**h * w and w % 2 == 1 and w % 3 != 0,
                  "exact odd-run valuation and ternary guard")
            check(X % 128 == 85 and 3**(h + 1) * w % 8 == 5,
                  "actual terminal original guard")
            ns = native(n, W + "EOEO" + "O" * h + "EE")
            ps = native(p, "O" * h + "EO")
            check(ns[55] == 81 * X - 19 and ns[59] == 3 * p + 2,
                  "changed-companion paired entry")
            check(ns[-1] == ps[-1] == (3**(h + 1) * w - 1) // 4,
                  "literal terminal meeting")
            check(len(ns) - 1 == 61 + h and len(ps) - 1 == h + 2,
                  "original clocks retained")
            check(rank(n) == n + 1 and rank(p) == p + 1 < n + 1,
                  "actual original and companion ranks")
            check(min(map(rank, ns)) == n + 1 and
                  rank(ns[-1]) == (3**h * w + 1) // 2,
                  "no forward source rank payment")
            occupation = Counter(ns[:-1])
            occupation.subtract(ps[:-1])
            boundary = Counter(occupation)
            for x, coefficient in occupation.items():
                boundary[step(x)] -= coefficient
            check({x: c for x, c in boundary.items() if c} == {n: 1, p: -1},
                  "unchanged original signed boundary")
            count += 1
    check(count == 99, "terminal original sample count")


def outward():
    for h in range(1, 12):
        for w in range(1, 300, 2):
            Q = 3**h * w - 1
            e = (Q & -Q).bit_length() - 1
            u = Q // 2**e
            sw = "EO" * (e // 2) + ("E" if e % 2 else "")
            src = native(3 * Q + 2, sw)[-1]
            cp = native(Q, "E" * e)[-1]
            check(cp == u and src == 3**(e // 2 + 1) * u + (1 if e % 2 else 2),
                  "complete even-exit formula")
    D = 117065 * 2**36 * 3**8 + 4 * 3**40 - 1397 * 2**55
    check(D == 51079351815574102148 > 0 and 2**64 < 2 * 3**40,
          "universal outward original-rank bound")
    for H in [*range(4, 25), 64, 128]:
        modulus = 2**(H + 9)
        wc = -pow(9, -1, 2**(H + 2)) % 2**(H + 2)
        xc = (128 * wc + 47) * pow(243, -1, modulus) % modulus
        K, X = original(xc, modulus)
        n, p = 2**36 * K - 5, (243 * X - 63) // 16
        w = (p + 1) // 8
        u = (27 * w - 1) // 4
        check(p + 1 == 8 * w and w % 2 and 27 * w - 1 == 4 * u and u % 2,
              "actual h-three e-two original")
        check((u + 1) % 2**H == 0 and 6561 * X == 512 * u + 1397,
              "arbitrarily long unpaid phase original lifts")
        r = (H - 1) // 3
        ns = native(n, W + "EOEO" + "OOO" + "EO" + "OEO" * r)
        ps = native(p, "OOOEE")
        check(ns[64] == 9 * u + 2 and ps[-1] == u,
              "outward original clocks")
        check(3**40 * (n + 1) == 2**64 * u - D and n + 1 < 2 * u,
              "outward original threshold")
        check(rank(p) < n + 1 and rank(3 * u) == 3 * u + 1 > n + 1,
              "old companion retained and immediate reset ineligible")
        check(min(map(rank, ns)) == n + 1, "unpaid outward source phase")


def controls():
    cycles = [(3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [13, 33, 83, 208, 104, 52, 26]),
              (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    for multiplier, offset, cycle in cycles:
        check([step(x, multiplier, offset) for x in cycle] == cycle[1:] + cycle[:1],
              "complete native control cycle")
        weights = {x: Fraction(1, (x + 1)**2) for x in cycle}
        moved = {step(x, multiplier, offset): a for x, a in weights.items()}
        check(set(moved) == set(cycle) and sum(moved.values()) == sum(weights.values()) > 0,
              "complete positive control-cycle mass retained")
        check(step(2**36 * K0 - 5, multiplier, offset) % 2 == 0,
              "control fails the literal original OO guard")


def long_phase_repair():
    D = 51079351815574102148
    check(2**106 - 2**31 * 3**39 > 2**64 + D,
          "variable-clock rank inequality base")
    check(3**31 == 617673396283947 > 562949953421312 == 2**49,
          "variable-clock no-payment base")
    count = 0
    for r in [*range(14, 31), 42, 64]:
        H, A = 3 * r, 2 * r + 2
        vc = 155 * pow(3, -A, 256) % 256
        modulus = 2**(H + 17)
        j = ((2**(H + 9) * vc - 3**8 * X0 + 885) *
             pow(3**41, -1, modulus)) % modulus
        for lift in (0, 1, 3):
            jj = j + lift * modulus
            K, X = K0 + 3 * 2**19 * jj, X0 + DX * jj
            v = (3**8 * X - 885) // 2**(H + 9)
            u = 2**H * v - 1
            n, p = 2**36 * K - 5, (243 * X - 63) // 16
            Y, m = 3**A * v, 2 * 3**(A - 1) * v - 1
            check(v > 0 and v % 2 == 1 and v3(v) == 1 and Y % 256 == 155,
                  "variable-clock positive original guard")
            check(6561 * X == 512 * u + 1397 and
                  (p + 1) % 8 == 0 and (p + 1) // 8 % 2 == 1 and
                  27 * ((p + 1) // 8) - 1 == 4 * u,
                  "actual h-three e-two H entry")
            ns = native(n, W + "EOEO" + "OOO" + "EO" + "OEO" * r + "EEOEEEO")
            ms = native(m, "OEOEEOEE")
            check(ns[64] == 9 * u + 2 and ns[64 + H] == Y - 7,
                  "source advanced through the long unpaid phase")
            check(ns[-1] == ms[-1] == (9 * Y + 13) // 128 and
                  len(ns) - 1 == H + 71 and len(ms) - 1 == 8,
                  "variable-clock literal merger")
            check(rank(m) == 2**(A + 1) * (v // 3) < n + 1 and
                  min(map(rank, ns)) == n + 1,
                  "variable-clock original eligibility and no source payment")
            occupation = Counter(ns[:-1])
            occupation.subtract(ms[:-1])
            boundary = Counter(occupation)
            for x, coefficient in occupation.items():
                boundary[step(x)] -= coefficient
            check({x: c for x, c in boundary.items() if c} == {n: 1, m: -1},
                  "variable-clock unchanged original boundary")
            count += 1
    check(count == 57, "variable-clock original sample count")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    prefix_certificate()
    terminals()
    outward()
    long_phase_repair()
    controls()
    print("99 odd-run and 57 variable-clock originals; prefix certificate; exact exits and controls")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
