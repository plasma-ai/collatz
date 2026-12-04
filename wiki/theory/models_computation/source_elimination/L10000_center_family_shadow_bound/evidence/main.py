"""Exact author evidence for the O^kE center-family shadow bound."""
from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
N0, DN = 181549864782, 188286357654
A0, DA = 2 * N0 // 3 + 2, 2 * DN // 3


def v2(x):
    return (x & -x).bit_length() - 1


def center(k):
    q = 3**k - 2**(k + 1)
    return q, 9 * q - 2**k


def valuation(k, a):
    q, p = center(k)
    bits = 64
    while True:
        r = (q * pow(3, a, 1 << bits) - p) % (1 << bits)
        if r:
            return v2(r)
        bits *= 2


def step(x):
    return (3 * x + 1) / 2 if x.numerator % 2 else x / 2


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = CHECKER.check
    check("progression residues", A0 % 8 == 6 and DA % 8 == 4 and 3 * (A0 - 2) == 2 * N0 and 3 * DA == 2 * DN)
    for k in range(4, 120):
        q, p = center(k)
        check(f"center k={k}", q % 2 == 1 and p > q > 1 and F(p, q).denominator == q and 9 * q - p == 2**k)
    for k in range(4, 41):
        q, p = center(k)
        x = F(p, q) - 10
        z = x
        for i in range(k + 1):
            if not check(f"cycle letter k={k} i={i}", z.numerator % 2 == int(i < k)):
                break
            z = step(z)
        check(f"cycle closes k={k}", z == x and x == -F(3**k - 2**k, q))
    bad = 0
    for a in range(2, 3000):
        for k in range(4, 40):
            v = valuation(k, a)
            if a == 2:
                ok = v == k
            elif a % 2:
                ok = v == 1
            else:
                u = 2 + v2(a - 2)
                ok = v == min(k, u) if k != u else v > u
            bad += not ok
    check("valuation formula, A=2..2999, k=4..39", bad == 0)
    reps = []
    for k in range(4, 54):
        q, p = center(k)
        a = 2
        for h in range(4, 64):
            mod = 1 << (h + 1)
            if (q * pow(3, a, mod) - p) % mod:
                a += 1 << (h - 2)
        check(f"lift k={k}", (q * pow(3, a, 1 << 64) - p) % (1 << 64) == 0 and a % 4 == 2 and a < 1 << 62)
        reps.append(a)
    check("order of 3 modulo 2^64 is 2^62", pow(3, 1 << 61, 1 << 64) != 1 and pow(3, 1 << 62, 1 << 64) == 1)
    check("every resonant lift exceeds 2^52", min(reps) == 92768438656696322 > 1 << 52)
    # Yu 1999 Theorem 1, K=Q(zeta_3), p=2 inert: rational upper bounds
    e_up, ln2_lo, ln2_up, ln3_up, ln6_up = F(27183, 10000), F(6931, 10000), F(6932, 10000), F(10987, 10000), F(17918, 10000)
    c_up = F(58, 2) * F(1, 9) * (32 * e_up * 4)**2 * 3**4 * 1 * 1 * 2**4 * (4 + ln6_up) / (2 * ln2_lo)**3
    check("theorem constant below 1.1e9 and 2^31", c_up < F(11, 10) * 10**9 < 2**31)
    check("max term is log(e^4*3*2)", 4 + F(17917, 10000) > 2 * ln2_up)
    coef = c_up * ln3_up * 3
    lnA = 52 * ln2_lo
    check("resonant bound below 2^33 (log A)^2 from A=2^52", coef * (2 / lnA + 1 / ln2_lo) < 2**33)
    check("2^33 (log 2^52)^2 < 3(2^52-2)/140", 2**33 * (52 * ln2_up)**2 < F(3 * (2**52 - 2), 140))
    check("increasing difference beyond 2^52", F(3, 140) > 2**34 * 52 * ln2_up / 2**52 * 2)
    check("small originals: N/70 > 63", N0 // 70 > 63)
    check("20 < e^3", F(2718, 1000)**3 > 20)
    for k in range(4, 200):
        q, p = center(k)
        check(f"log P < 3k at k={k}", p < 20**k)
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
