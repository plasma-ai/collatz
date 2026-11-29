#!/usr/bin/env python3
"""Independent certified check of the numeric inequalities of L13493.

Route: exact integer fixed-point arithmetic at scale 2^P with directed
rounding. Logarithms are enclosed by the series
ln r = 2 atanh((r-1)/(r+1)), 1 <= r <= 2, with an explicit geometric tail
bound; exponentials are bounded below by Taylor partial sums in exact
rationals. No ball-arithmetic library is used. The profile count of (G2)
is computed EXACTLY, as (2400n+1) times the number of integer points of
the L1 ball of radius 7201n in Z^(n-1), not through the proof's binomial
upper bound.

Usage: python certified_numerics.py [n_exact_max] [n_count_max]
"""

import sys
from fractions import Fraction as F
from math import comb

P = 240
SCALE = 1 << P
TERMS = 90  # 3^(-2*90) < 2^(-280)


def cdiv(a: int, b: int) -> int:
    """Ceiling division for b > 0."""
    return -((-a) // b)


def two_atanh(num: int, den: int) -> tuple[int, int]:
    """Enclose 2 atanh(num/den) * SCALE for 0 <= num/den <= 1/3."""
    assert 0 <= 3 * num <= den
    n2, d2 = num * num, den * den
    p_lo, p_hi = (num * SCALE) // den, cdiv(num * SCALE, den)
    s_lo = s_hi = 0
    for i in range(TERMS):
        q = 2 * i + 1
        s_lo += p_lo // q
        s_hi += cdiv(p_hi, q)
        p_lo = (p_lo * n2) // d2
        p_hi = cdiv(p_hi * n2, d2)
    # tail sum_{i>=TERMS} u^(2i+1)/(2i+1) <= u^(2 TERMS+1) / ((2 TERMS+1)(1-u^2))
    tail = cdiv(p_hi * d2, (2 * TERMS + 1) * (d2 - n2))
    return 2 * s_lo, 2 * (s_hi + tail)


LN2 = two_atanh(1, 3)
_L32 = two_atanh(1, 5)
LN3 = (LN2[0] + _L32[0], LN2[1] + _L32[1])


def ln_int(a: int) -> tuple[int, int]:
    """Enclose ln a * SCALE for an integer a >= 1."""
    assert a >= 1
    j = a.bit_length() - 1
    if j <= 64:
        lo, hi = two_atanh(a - (1 << j), a + (1 << j))
    else:
        top = a >> (j - 63)  # a / 2^j lies in [top, top + 1) / 2^63
        lo = two_atanh(top - (1 << 63), top + (1 << 63))[0]
        hi = two_atanh(top + 1 - (1 << 63), top + 1 + (1 << 63))[1]
    return lo + j * LN2[0], hi + j * LN2[1]


def ln_fp_hi(x: int) -> int:
    """Upper bound (scaled) of ln(x / SCALE) for a positive scaled value x."""
    return ln_int(x)[1] - P * LN2[0]


def ln_fp_lo(x: int) -> int:
    """Lower bound (scaled) of ln(x / SCALE) for a positive scaled value x."""
    return ln_int(x)[0] - P * LN2[1]


def exp_lo(q: F, terms: int = 260) -> F:
    """Lower bound for e^q, q >= 0 (Taylor partial sum, all terms positive)."""
    assert q >= 0
    s, t = F(0), F(1)
    for j in range(terms):
        s += t
        t = t * q / (j + 1)
    return s


def fl(x: int) -> float:
    """Return a scaled value as a float, for printing only."""
    return x / SCALE


def selftest() -> None:
    """Hand-derived instances must agree with the enclosures."""
    # ln 2 = 0.69314718055994530941723...
    assert LN2[0] <= 69314718055994530942 * SCALE // 10**20 + 1
    assert LN2[1] >= 69314718055994530941 * SCALE // 10**20
    assert LN2[1] - LN2[0] < 1 << 20
    # ln 3 = 1.09861228866810969139524...
    assert LN3[0] <= 109861228866810969140 * SCALE // 10**20 + 1
    assert LN3[1] >= 109861228866810969139 * SCALE // 10**20
    for a, e2, e3 in ((8, 3, 0), (1 << 1000, 1000, 0), (3**500, 0, 500), (6**77, 77, 77)):
        lo, hi = ln_int(a)
        assert lo <= e2 * LN2[1] + e3 * LN3[1] and hi >= e2 * LN2[0] + e3 * LN3[0]
    # ln 1800 = 7.49554194388..., ln 7203 = 8.88225...
    lo, hi = ln_int(1800)
    assert lo < 749554194389 * SCALE // 10**11 and hi > 749554194388 * SCALE // 10**11
    assert F(2718281828, 10**9) < exp_lo(F(1)) < F(2718281829, 10**9)


def lattice_l1_ball(k: int, radius: int) -> int:
    """Exact number of integer vectors in Z^k with sum_j |delta_j| <= radius."""
    total, ck, cv = 0, 1, 1  # C(k, j), C(radius, j)
    for j in range(k + 1):
        if j:
            ck = ck * (k - j + 1) // j
            cv = cv * (radius - j + 1) // j
        total += (1 << j) * ck * cv
    return total


def main() -> int:
    """Run every numeric check and return the exit status."""
    n_exact_max = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    n_count_max = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
    selftest()
    fails = []

    def check(name: str, ok: bool) -> None:
        print(f"  [{'ok' if ok else 'FAIL'}] {name}")
        if not ok:
            fails.append(name)

    # brute-force cross-check of the lattice count on tiny cases
    def brute(k: int, radius: int) -> int:
        if k == 0:
            return 1
        return sum(brute(k - 1, radius - abs(t)) for t in range(-radius, radius + 1))
    check("L1-ball lattice count agrees with brute force (k <= 4, radius <= 9)",
          all(lattice_l1_ball(k, r) == brute(k, r) for k in range(0, 5) for r in range(0, 10)))

    # ---- (G2): exact profile count per place, against e^(16 n)
    worst, worst_n, bad = 0, 0, 0
    for n in range(2, n_exact_max + 1):
        k = n - 1
        exact = (2400 * n + 1) * lattice_l1_ball(k, 7201 * n)
        proof_bound = (2400 * n + 1) * 2 ** (n - 1) * comb(7202 * n - 1, n - 1)
        hi = ln_int(exact)[1]
        bad += not (exact <= proof_bound and hi < 16 * n * SCALE)
        if hi // n > worst:
            worst, worst_n = hi // n, n
    check(f"(G2) exact per-place count <= proof's bound (2400n+1) 2^(n-1) C(7202n-1,n-1)"
          f" and < e^(16n), n = 2..{n_exact_max}", bad == 0)
    print(f"      max over n of ln(exact count)/n <= {fl(worst):.4f} (at n = {worst_n})")
    check("(G2) C(7202n-1, n-1) * 7202 = C(7202n, n), n = 2..60",
          all(comb(7202 * n - 1, n - 1) * 7202 == comb(7202 * n, n) for n in range(2, 61)))

    # ---- (3.10): C(n) = 10^9 4^n n^14 200^3 ln(600(n+1)) ln(200 ln(3(n+1))) < e^(50 n)
    worst, worst_n, bad = 0, 0, 0
    ln10_hi, ln200_hi = ln_int(10)[1], ln_int(200)[1]
    for n in range(2, n_count_max + 1):
        l1 = ln_int(600 * (n + 1))[1]          # >= ln(600(n+1)), scaled
        l2 = ln_int(3 * (n + 1))[1]            # >= ln(3(n+1)), scaled
        l3 = ln_fp_hi(200 * l2)                # >= ln(200 ln(3(n+1))), scaled
        ln_c = (9 * ln10_hi + 2 * n * LN2[1] + 14 * ln_int(n)[1] + 3 * ln200_hi
                + ln_fp_hi(l1) + ln_fp_hi(l3))
        bad += not (ln_c < 50 * n * SCALE)
        if ln_c // n > worst:
            worst, worst_n = ln_c // n, n
    check(f"(3.10) C(n) < e^(50n), n = 2..{n_count_max} (upper enclosure)", bad == 0)
    print(f"      max over n of ln C(n)/n <= {fl(worst):.4f} (at n = {worst_n})")

    # ---- induction pieces of section 8
    check("3^14 = 4782969 < 292 * 2^14 = 4784128 and (3/2)^14 is the max of ((n+1)/n)^14 for n >= 2",
          3**14 == 4782969 and 292 * 2**14 == 4784128 and 3**14 < 292 * 2**14
          and all((n + 1) ** 14 * 2**14 <= 3**14 * n**14 for n in range(2, 200)))
    check("4 * 292 * 2 * 2 = 4672 < e^9 <= e^50", 4 * 292 * 2 * 2 == 4672 and exp_lo(F(9)) > 4672)
    check("ln 1800 < 8, ln 9 < 2.2, 200*2.2 = 440, ln 440 < 7",
          exp_lo(F(8)) > 1800 and exp_lo(F(11, 5)) > 9 and exp_lo(F(7)) > 440)
    c2_bound = 10**9 * 16 * 2**14 * 8 * 10**6 * 8 * 7
    check("10^9*16*2^14*8*10^6*8*7 < 1.2e23 < 2^100 < e^100",
          c2_bound < 12 * 10**22 < 2**100 and exp_lo(F(100)) > 2**100)
    l1 = ln_int(1800)[1]
    l3 = ln_fp_hi(200 * ln_int(9)[1])
    ln_c2 = (9 * ln10_hi + 4 * LN2[1] + 14 * ln_int(2)[1] + 3 * ln200_hi
             + ln_fp_hi(l1) + ln_fp_hi(l3))
    ln_c2_lo = (9 * ln_int(10)[0] + 4 * LN2[0] + 14 * ln_int(2)[0] + 3 * ln_int(200)[0]
                + ln_fp_lo(ln_int(1800)[0]) + ln_fp_lo(ln_fp_lo(200 * ln_int(9)[0])))
    assert ln_c2_lo <= ln_c2
    print(f"      ln C(2) in [{fl(ln_c2_lo):.6f}, {fl(ln_c2):.6f}]")
    check("C(2) < e^100 directly", ln_c2 < 100 * SCALE)
    # control: the enclosure must REFUSE a false bound just below the true value
    check("control: 'C(2) < e^52.9' is not certified, and 'C(2) > e^52.9' is",
          not ln_c2 < F(529, 10) * SCALE and ln_c2_lo > F(529, 10) * SCALE)
    check("600(n+2) <= 2*600(n+1) and 3(n+2) <= (3(n+1))^2, n = 1..10^4",
          all(600 * (n + 2) <= 1200 * (n + 1) and 3 * (n + 2) <= 9 * (n + 1) ** 2
              for n in range(1, 10**4)))
    check("ln(600(n+1)) >= ln 2 and 200 ln(3(n+1)) >= 2 at n = 2",
          ln_int(1800)[0] > LN2[1] and 200 * ln_int(9)[0] > 2 * SCALE)

    # ---- (G2) analytic constants
    check("ln 2401 < 7.79, 1 + ln 7203 < 9.9, ln 2 < 0.7, 1/e < 0.37",
          exp_lo(F(779, 100)) > 2401 and exp_lo(F(89, 10)) > 7203
          and LN2[1] < 7 * SCALE // 10 and exp_lo(F(1)) * F(37, 100) > 1)
    check("7.79 <= 3.895 * 2; 3.895 + 0.37 + 0.7 + 9.9 = 14.865 < 16",
          F(779, 100) <= F(3895, 1000) * 2
          and F(3895, 1000) + F(37, 100) + F(7, 10) + F(99, 10) == F(14865, 1000) < 16)

    # ---- final bound of section 10
    bad = sum(not (ln_int(k)[1] + 98 * (k + 1) * SCALE < 1000 * k * SCALE)
              for k in range(1, n_count_max))
    check(f"ln k + 98(k+1) < 1000k, k = 1..{n_count_max - 1}", bad == 0)

    # ---- constants of sections 1, 4-7, 11
    check("3^5 = 243 < 256 = 2^8 (alpha < 8/5, b < 3/5)", 3**5 < 2**8)
    alpha_hi = F(LN3[1], LN2[0])
    alpha_lo = F(LN3[0], LN2[1])
    check("alpha enclosure below 8/5", alpha_hi < F(8, 5))
    check("(M) 1 - 1/100 - (3/5)(8/5) = 3/100 > 2/100",
          1 - F(1, 100) - F(3, 5) * F(8, 5) == F(3, 100) > F(2, 100))
    check("(M) true margin 1 - 1/100 - 3 alpha/5 > 3/100", 1 - F(1, 100) - 3 * alpha_hi / 5 > F(3, 100))
    check("(H) (8/5)(101/100) = 202/125 < 2", F(8, 5) * F(101, 100) == F(202, 125) < 2)
    check("(C) 1/100 + 24/25 = 97/100", F(1, 100) + F(24, 25) == F(97, 100))
    check("(V) 1 + 202/125 + 97/50 = 1139/250; 202/125 + 97/50 = 889/250",
          1 + F(202, 125) + F(97, 50) == F(1139, 250) and F(202, 125) + F(97, 50) == F(889, 250))
    check("(V) times 1000/999 = 4556/999, 3556/999; 2*1000/999 = 2000/999; each < 5",
          F(1139, 250) * F(1000, 999) == F(4556, 999) and F(889, 250) * F(1000, 999) == F(3556, 999)
          and max(F(4556, 999), F(3556, 999), F(2000, 999)) < 5)
    check("(R) 600 * 1000/999 <= 2400", F(600 * 1000, 999) <= 2400)
    check("(G1) 600 n * 12 + (n - 1) = 7201 n - 1", all(600 * n * 12 + n - 1 == 7201 * n - 1
                                                       for n in range(2, 1000)))
    check("(G3) 1/100 - 3n/(600n) = 1/200", F(1, 100) - F(3, 600) == F(1, 200))
    b_hi, b_lo = alpha_hi - 1, alpha_lo - 1
    check("section 11: 1 - 3b/2 > 1/10 and 1 + b < 8/5",
          1 - 3 * b_hi / 2 > F(1, 10) and 1 + b_hi < F(8, 5))
    r_hi = (1 + b_hi) / (1 - 3 * b_hi / 2)
    r_lo = (1 + b_lo) / (1 - 3 * b_lo / 2)
    print(f"      (1+b)/(1-3b/2) in [{float(r_lo):.6f}, {float(r_hi):.6f}],"
          f" so W1 alone gives N < {2.5 * float(r_hi):.4f} h for k = 1")
    print("ALL PASS" if not fails else f"FAILURES: {fails}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
