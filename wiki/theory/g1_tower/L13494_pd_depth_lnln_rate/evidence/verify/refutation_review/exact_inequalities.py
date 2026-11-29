#!/usr/bin/env python3
"""Reviewer's exact recomputation of every numerical inequality of L13494.

Route. Only Python integers and fractions.Fraction. Real constants are
enclosed by rational brackets built here: e by its Taylor partial sum with
the tail bound 1/(N! N); ln by 2 atanh((x-1)/(x+1)) after reduction by
powers of 2, with the series tail bounded by |z|^(2N+3)/((2N+3)(1-z^2)),
each bracket rounded outward to 200 fractional bits; log2 of integers by
bit lengths and integer powers. No ball arithmetic and
no floating point decides any check. Each check prints its label and
result; the exit status is 0 only if every check holds.

Checks are grouped by the proof page's sections. The section 5 and 7.2
counts are done exactly at the smallest k the proof admits (k = 3) and at
k = 4, 5, 10, and for large k (up to 10^30) through the proof's reduction
to e^(beta) >= 13k and ln rho <= 10k, each verified exactly.
"""

import sys
from fractions import Fraction as Q

FAILS: list[str] = []


def check(label: str, ok: bool) -> None:
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        FAILS.append(label)


# ---------- rational brackets ----------

def e_bracket(terms: int = 40) -> tuple[Q, Q]:
    total, fact = Q(0), 1
    for i in range(terms + 1):
        if i:
            fact *= i
        total += Q(1, fact)
    return total, total + Q(1, fact * terms)


E_LO, E_HI = e_bracket()


BITS = 200


def outward(lo: Q, hi: Q) -> tuple[Q, Q]:
    """Round a bracket outward to dyadic rationals with BITS fractional bits."""
    scale = 1 << BITS
    lo_num = (lo.numerator * scale) // lo.denominator
    hi_num = -((-hi.numerator * scale) // hi.denominator)
    return Q(lo_num, scale), Q(hi_num, scale)


def atanh_bracket(z: Q, terms: int = 60) -> tuple[Q, Q]:
    assert abs(z) < 1
    total, power, z2 = Q(0), z, z * z
    for i in range(terms + 1):
        total += power / (2 * i + 1)
        power *= z2
    tail = abs(power) / ((2 * terms + 3) * (1 - z2))
    return outward(*((total, total + tail) if z >= 0 else (total - tail, total)))


LN2_LO, LN2_HI = (2 * v for v in atanh_bracket(Q(1, 3)))


def ln_bracket(x: Q) -> tuple[Q, Q]:
    """Return rationals lo <= ln x <= hi for rational x > 0."""
    x = Q(x)
    assert x > 0
    m = x.numerator.bit_length() - x.denominator.bit_length()
    r = x / Q(2) ** m
    while r > Q(4, 3):
        m, r = m + 1, r / 2
    while r < Q(2, 3):
        m, r = m - 1, r * 2
    lo, hi = (2 * v for v in atanh_bracket((r - 1) / (r + 1)))
    if m >= 0:
        return m * LN2_LO + lo, m * LN2_HI + hi
    return m * LN2_HI + lo, m * LN2_LO + hi


def ln_of_bracket(lo: Q, hi: Q) -> tuple[Q, Q]:
    lo, hi = outward(lo, hi)
    return ln_bracket(lo)[0], ln_bracket(hi)[1]


def log2_int_upper_times(base: int, power: int) -> int:
    """Return an integer strictly above power * log2(base)."""
    return (base ** power).bit_length()


# ---------- section 1 and 2 ----------

def section_2() -> None:
    check("S1 3^5 = 243 < 256 = 2^8, so alpha < 8/5 and b < 3/5", 3 ** 5 < 2 ** 8)
    check("S2 3^3 < 2^5, so alpha < 5/3 and 2 - 3b = 5 - 3 alpha > 0", 3 ** 3 < 2 ** 5)
    b_hi = Q(3, 5)
    check("S3 with b < 3/5: 1 - 3b/2 > 1/10 and 1 + b < 8/5, and (8/5)/(1/10) = 16",
          1 - Q(3, 2) * b_hi == Q(1, 10) and 1 + b_hi == Q(8, 5)
          and Q(8, 5) / Q(1, 10) == 16)
    # alpha bracket from integer powers: 2^158496 < 3^100000 < 2^158497
    lo, hi = Q(158496, 100000), Q(158497, 100000)
    ok = 2 ** 158496 < 3 ** 100000 < 2 ** 158497
    b_lo, b_hi2 = lo - 1, hi - 1
    ratio_hi = (1 + b_hi2) / (1 - Q(3, 2) * b_hi2)
    ratio_lo = (1 + b_lo) / (1 - Q(3, 2) * b_lo)
    check(f"S3' the true constant (1+b)/(1-3b/2) lies in ({float(ratio_lo):.4f},"
          f" {float(ratio_hi):.4f}), below 16", ok and ratio_hi < 16)


# ---------- section 4 ----------

def third(constant: int, k: int) -> bool | None:
    """Decide constant k^3 >= 1000 (k+1) log2(2k+2) exactly, or None."""
    upper = log2_int_upper_times(2 * k + 2, k + 1)          # > (k+1) log2(2k+2)
    if constant * k ** 3 >= 1000 * upper:
        return True
    lower = upper - 1                                         # <= (k+1) log2(2k+2)
    if constant * k ** 3 < 1000 * lower:
        return False
    return None


def section_4() -> None:
    check("S5 10^7 / 2000 = 5000 exactly, 5000 > 1600 = 100 * 16, so N > 100 h_(c_0)",
          Q(10 ** 7, 2000) == 5000 and 5000 > 100 * 16)
    top = 3000
    third_ok = all(third(5000, k) is True for k in range(1, top + 1))
    power_ok = all(2 * k + 2 <= 2 ** (k + 1) for k in range(1, top + 1))
    chain_ok = all((k + 1) ** 2 <= 4 * k * k and 4000 * k * k <= 5000 * k ** 3
                   for k in range(1, top + 1))
    check(f"S6 5000 k^3 >= 1000 (k+1) log2(2k+2), k = 1..{top}, exactly; and the"
          f" proof's chain 2k+2 <= 2^(k+1), (k+1)^2 <= 4k^2, 4000k^2 <= 5000k^3",
          third_ok and power_ok and chain_ok)
    # tightest case of the proof's chain at k = 1: (k+1)^2 = 4 = 4 k^2
    check("S6' the chain is tight at k = 1: 2k+2 = 2^(k+1) and (k+1)^2 = 4k^2",
          2 * 1 + 2 == 2 ** 2 and (1 + 1) ** 2 == 4)
    # the two hop bounds of (7) are compatible only when k 16^(k+1) > 2000
    check("S7 (7) is vacuous at k = 1: 5000U/k < (5/2)16^(k+1)U needs k 16^(k+1) > 2000;"
          " 1 * 256 <= 2000, but 2 * 4096 > 2000",
          1 * 16 ** 2 <= 2000 and 2 * 16 ** 3 > 2000)
    check("S8 scale ratio: 5000 16^(k+2) > (5/2) 16^(k+1), i.e. 5000 * 16 > 5/2;"
          " margin factor exactly 32000", Q(5000 * 16) / Q(5, 2) == 32000)


# ---------- section 5 ----------

def ln_rho_bracket(k: int) -> tuple[Q, Q]:
    return ln_bracket(Q(k * 16 ** (k + 2)))


def count_exact(k: int, beta: int) -> bool:
    """Decide (e^(2 beta) - 3k)/ln(k 16^(k+2)) > e^beta exactly (rationals)."""
    _, ln_rho_hi = ln_rho_bracket(k)
    low = E_LO ** (2 * beta) - 3 * k
    high = E_HI ** beta * ln_rho_hi
    return low > high


def section_5() -> None:
    check("S9a proof's route to ln rho < 10k: 16 < e^3 (ln 16 < 3), ln k < k,"
          " 4k + 6 <= 10k for k >= 1", E_LO ** 3 > 16)
    e10 = E_LO ** 10 > 2 ** 14
    top = 10 ** 4
    route_b = all(k.bit_length() <= 10 * k - 8 for k in range(1, top + 1))
    check(f"S9b reviewer's route: e^10 > 2^14 and k 2^(4k+8) <= 2^(14k) (k <= 2^(10k-8)),"
          f" k = 1..{top}; for all k since 10k - 8 >= 2k >= log2 k", e10 and route_b)
    for k in (1, 3, 50):
        lo, hi = ln_rho_bracket(k)
        check(f"S9c ln rho at k = {k} lies in [{float(lo):.6f}, {float(hi):.6f}],"
              f" below 10k = {10 * k}", hi < 10 * k)
    check("S10 e^1000 > 13 (so e^(1000k) > 13k for k >= 1, as e^(1000k)/k increases)",
          E_LO ** 1000 > 13)
    for k in (3, 4, 5, 10):
        check(f"S11 exact count at k = {k}: (e^({2000 * k}) - 3k)/ln(k 16^(k+2))"
              f" > e^({1000 * k}), so J + 1 > e^(1000k)", count_exact(k, 1000 * k))
    # large k: the proof's reduction. With X = e^(1000k) >= 13k and ln rho <= 10k,
    # X^2 - 3k - X ln rho >= X (X - 10k) - 3k >= 13k * 3k - 3k > 0.
    ok = True
    for k in (10 ** 3, 10 ** 6, 10 ** 12, 10 ** 30):
        ok = ok and (13 * k).bit_length() <= 1000 * k             # 2^(1000k) > 13k
        ok = ok and k.bit_length() <= 10 * k - 8                  # ln rho <= 10k
        ok = ok and 13 * k * (13 * k - 10 * k) - 3 * k > 0         # X(X - 10k) - 3k > 0 at X = 13k
    check("S11' large k (10^3, 10^6, 10^12, 10^30): e^(1000k) >= 2^(1000k) > 13k and"
          " ln rho <= 10k, and the reduction X(X - 10k) - 3k > 0 for X >= 13k", ok)


# ---------- section 6 ----------

def section_6() -> None:
    c = Q(32 * 10 ** 5)
    check("S12 c = 3.2e6: c/2000 = 1600 exactly, so N > 1600U > 100 h_(c_0)",
          c / 2000 == 1600)
    check("S13 scale comparison c 16^(k+2)/2000 > (5/2)16^(k+1) iff c > 312.5;"
          " threshold exactly 312.5", Q(5, 2) * 2000 / 16 == Q(625, 2))
    top = 3000
    ok = all(third(1600, k) is True for k in range(2, top + 1))
    check(f"S14 1600 k^3 >= 1000 (k+1) log2(2k+2) for k = 2..{top} exactly,"
          f" and false at k = 1 (1600 < 4000)", ok and third(1600, 1) is False)
    check("S14' proof's chain: (k+1)^2 <= (9/4)k^2 and 2250 <= 1600k for k >= 2",
          all(4 * (k + 1) ** 2 <= 9 * k * k and 2250 <= 1600 * k for k in range(2, top + 1)))


# ---------- section 7 ----------

def ln_c2_upper(n: int) -> Q:
    """Rational upper bound for ln C_2(n), C_2 = 2^(3(n+8)^2) 200^(n+4) ln(4(n+1)) lnln(4(n+1))."""
    l1_lo, l1_hi = ln_bracket(Q(4 * (n + 1)))
    l2_lo, l2_hi = ln_of_bracket(l1_lo, l1_hi)     # lnln(4(n+1)) > 0 as 4(n+1) > e
    assert l2_lo > 0
    l3_lo, l3_hi = ln_of_bracket(l2_lo, l2_hi)     # lnlnln, may be negative
    _, ln200_hi = ln_bracket(Q(200))
    return 3 * (n + 8) ** 2 * LN2_HI + (n + 4) * ln200_hi + l2_hi + l3_hi


def section_7() -> None:
    check("S15 3 ln 2 < 2.1 (8^10 < e^21) and ln 200 < 5.3 (200^10 < e^53)",
          8 ** 10 < E_LO ** 21 and 200 ** 10 < E_LO ** 53)
    margin = E_LO ** 53 / 200 ** 10
    check(f"S15' the ln 200 < 5.3 margin is thin: e^53/200^10 in ({float(margin):.5f}, ...)",
          margin > 1)
    check("S16 (n+8)^2 - 16(n+4) = n^2 (n = 0..1000) and 13.3 <= 0.9 * 16",
          all((n + 8) ** 2 - 16 * (n + 4) == n * n for n in range(1001))
          and Q(133, 10) <= Q(9, 10) * 16)
    top_n = 80
    worst = None
    ok = True
    for n in range(2, top_n + 1):
        up = ln_c2_upper(n)
        ok = ok and up < 3 * (n + 8) ** 2
        gap = 3 * (n + 8) ** 2 - up
        worst = gap if worst is None or gap < worst else worst
    check(f"S17 ln C_2(n) < 3(n+8)^2 directly, n = 2..{top_n}; smallest margin"
          f" {float(worst):.2f}", ok)
    check("S17' at n = 2 (the smallest dimension): ln C_2(2) < "
          f"{float(ln_c2_upper(2)):.3f} < 300", ln_c2_upper(2) < 300)
    top = 3000
    ok = all(k * k + 138 * k + 3309 > k - 1 and
             4 * (k + 30) ** 2 - 3 * (k + 9) ** 2 - 48 * (k + 1) == k * k + 138 * k + 3309
             for k in range(1, top + 1))
    check(f"S18 4(k+30)^2 - 3(k+9)^2 - 48(k+1) = k^2 + 138k + 3309 > k - 1 >= ln k,"
          f" k = 1..{top}", ok)
    check("S18' proof's own route: ln k + 48k + 48 <= 49k + 48 <= (k+30)^2 and"
          " 3(k+9)^2 <= 3(k+30)^2, k = 1..3000",
          all(49 * k + 48 <= (k + 30) ** 2 for k in range(1, top + 1)))
    check("S19 cutoff (20.11): (2n)^(1000n) > n^(400n+1), i.e. 1000n log2(2n) - log2 n"
          " > 400 n log2 n, and n^(800n) >= n (H_2 > n^(400n) >= sqrt n), n = 2..40",
          all((2 * n) ** (1000 * n) > n ** (400 * n + 1) and n ** (800 * n) >= n
              for n in range(2, 41)))
    ok = all(8 * (k + 30) ** 2 <= 7744 * k * k for k in range(1, top + 1))
    check(f"S20 sqrt(8)(k+30) <= 88k iff 8(k+30)^2 <= 7744k^2, k = 1..{top};"
          f" at k = 1: 7688 <= 7744; 7736k^2 - 480k - 7200 increases for k >= 1",
          ok and 8 * 31 ** 2 == 7688)
    check("S21 150000/88 > 1704 > 1600 and 1704 * 16 > 5/2",
          Q(150000, 88) > 1704 > 1600 and 1704 * 16 > Q(5, 2))
    check("S21' and 150000/88 > 1600 needs only c_2 > 140800",
          Q(140800, 88) == 1600)
    ok = all(third(1704, k) is True for k in range(2, top + 1))
    check(f"S22 1704 k^3 >= 1000 (k+1) log2(2k+2), k = 2..{top}", ok)
    for k in (3, 4):
        beta = 4 * (k + 30) ** 2
        check(f"S23 exact count at k = {k}, beta = {beta}: (e^(2 beta) - 3k)/ln rho"
              f" > e^beta", count_exact(k, beta))
    ok = True
    for k in (10, 10 ** 3, 10 ** 6, 10 ** 12):
        beta = 4 * (k + 30) ** 2
        ok = ok and (13 * k).bit_length() <= beta and k.bit_length() <= 10 * k - 8
    check("S23' large k: e^beta >= 2^beta > 13k and ln rho <= 10k (k = 10..10^12)", ok)
    # robustness: the 2013 paper's comparison constant 2^(3(n+9)^2)
    ok = all((n + 9) ** 2 - 16 * (n + 4) == n * n + 2 * n + 17 for n in range(1001))
    ok = ok and all(4 * (k + 30) ** 2 - 3 * (k + 10) ** 2 - 48 * (k + 1) > k - 1
                    for k in range(1, top + 1))
    check("S24 robustness: with 2^(3(n+9)^2) in place of 2^(3(n+8)^2) the count is"
          " <= e^(3(n+9)^2) and M < exp(4(k+30)^2) still holds", ok)


# ---------- section 8 and 9 ----------

def sections_8_9() -> None:
    check("S25 5^3 > 2^5, so (3/5) log2 5 > 1 and 5 - 3 log2 5 < 0", 5 ** 3 > 2 ** 5)
    # residue map iterated in y-coordinates (not x), 600 steps from y = 3
    y, ys = 3, [3]
    for _ in range(600):
        if y % 9 == 0:
            y = 2 * y // 3
        elif y % 3 == 0:
            y = 3 * y
        ys.append(y)
    closed = all(ys[2 * j] == 3 * 2 ** j and ys[2 * j + 1] == 9 * 2 ** j for j in range(300))
    on_x = all((2 * (x + 1) // 3 - 1 == (2 * x - 1) // 3 and (2 * x - 1) % 3 == 0
                and (2 * x - 1) // 3 > 0) if (x + 1) % 9 == 0
               else (3 * (x + 1) - 1 == 3 * x + 2) if (x + 1) % 3 == 0 else True
               for x in range(1, 2000))
    check("S26 residue map from y = 3: y_(2j) = 3 2^j, y_(2j+1) = 9 2^j (j < 300);"
          " x-forms 3x + 2 and (2x - 1)/3", closed and on_x)
    check("S27 3x-1 map: 5 -> 7 -> 10 -> 5",
          (3 * 5 - 1) // 2 == 7 and (3 * 7 - 1) // 2 == 10 and 10 // 2 == 5)
    check("S28 section 9: (25/4) 16^(2k+2) > k^2 / 10^4 for k = 1..3000",
          all(Q(25, 4) * 16 ** (2 * k + 2) > Q(k * k, 10 ** 4) for k in range(1, 3001)))


def main() -> int:
    print(f"e in [{float(E_LO)!r}, {float(E_HI)!r}], ln 2 in"
          f" [{float(LN2_LO)!r}, {float(LN2_HI)!r}]")
    section_2()
    section_4()
    section_5()
    section_6()
    section_7()
    sections_8_9()
    print("ALL PASS" if not FAILS else f"{len(FAILS)} FAILED")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
