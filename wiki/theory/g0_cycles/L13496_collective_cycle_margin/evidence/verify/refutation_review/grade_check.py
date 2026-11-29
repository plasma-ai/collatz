#!/usr/bin/env python3
"""Grader's own checks for claim L13496.

1. The section-7 certificate by a third route, distinct from the evidence's
   two constructions and from the reviewer's:
   - binomial rows by Pascal's additive rule, each row built from the one
     before (no math.comb, no multiplicative recurrence), each row checked
     to sum to 2^j;
   - o_*(j, d) located from a floating-point estimate of (j - d) log_3 2 and
     then certified by two exact comparisons: the predicate
     3^o (3 * 2^o + 1) >= V_(j-d) 2^o holds at o_* and fails at o_* - 1.
     The predicate reads 3^(o+1) + (3/2)^o >= V_(j-d), whose left side
     increases strictly in o, so the two comparisons make o_* the least o;
   - each upper tail as a suffix sum of the row, accumulated from o = j down;
   - b_j by the recursion of Lemma 7.2 with b_j = 0 through j = 66;
   - the sum compared with 683/1000 and 684/1000 by integer
     cross-multiplication, and its first 20 decimals printed.
2. The same with b_j = 0 only through j = 65 (a floor of 2^67): with the
   tail the bound must exceed ln 2.
3. ln 2 bracketed by the positive series 2 artanh(1/3) and its geometric
   remainder; 56/81 < ln 2; the total below 685/1000; the quarter.
4. Remark 1 of section 9 read without (H68): at K = 10^800 the bound
   B(K) = c (2 log2(2K) / K)^(1/380), c = 50 10^(1/19) / ln 2, lies strictly
   between 1/4 and 1, by exact comparisons: 81 < c < 82 from the ln 2
   bracket (19th powers); log2(2K) < 1 + 8000/3 from 2^10 > 10^3;
   B(K) < 1 from 82^380 * 2 * 8003 < 3 * 10^800; B(K) > 1/4 from
   324^380 * 2 > 10^800.
"""

import math
import sys
from fractions import Fraction

sys.dont_write_bytecode = True

LAST = 400
DROPS = (1, 2, 3, 4)
LOG3_2 = math.log(2) / math.log(3)
FAILURES = []
# values printed in the reviewer's report, compared at the end
REPORTED_B = {
    67: 7349199705890754448,
    68: 18700603884912861120,
    100: 29269564332015368644491292496,
}
REPORTED_DIGITS = "0.68352701449828674960"


def check(label: str, ok: bool) -> None:
    """Print one check and record a failure."""
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        FAILURES.append(label)


def reaches(j: int, d: int, o: int) -> bool:
    """Return whether 3^o (3 * 2^o + 1) >= V_(j-d) 2^o, V_i = 3 * 2^i."""
    return 3**o * ((3 << o) + 1) >= (3 << (j - d)) << o


def threshold(j: int, d: int) -> int:
    """Return o_*(j, d) from an estimate, certified by two exact comparisons."""
    o = max(0, int((j - d) * LOG3_2) - 1)
    while not reaches(j, d, o):
        o += 1
    while o > 0 and reaches(j, d, o - 1):
        o -= 1
    if not (reaches(j, d, o) and (o == 0 or not reaches(j, d, o - 1))):
        raise ArithmeticError(f"threshold not certified at j = {j}, d = {d}")
    if o > j + 1:
        raise ArithmeticError(f"threshold above j + 1 at j = {j}, d = {d}")
    return o


def certificate(zero_through: int) -> tuple[int, dict[int, int]]:
    """Return the numerator over 3 * 2^LAST and the bounds b_j."""
    row = [1]
    bounds: dict[int, int] = {}
    for j in range(1, LAST + 1):
        row = [1] + [row[o - 1] + row[o] for o in range(1, j)] + [1]
        if sum(row) != 1 << j:
            raise ArithmeticError(f"row {j} does not sum to 2^j")
        if j <= zero_through:
            continue
        suffix = [0] * (j + 2)
        for o in range(j, -1, -1):
            suffix[o] = suffix[o + 1] + row[o]
        bounds[j] = min(
            (bounds[j - d] if j - d > zero_through else 0)
            + 2 * suffix[threshold(j, d)]
            for d in DROPS
        )
    numerator = 0
    for j in range(LAST, zero_through, -1):
        numerator += bounds[j] << (LAST - j)
    return numerator, bounds


def decimals(numerator: int, denominator: int, digits: int) -> str:
    """Return the decimal truncation of a positive fraction."""
    scaled = numerator * 10**digits // denominator
    return f"{scaled // 10**digits}.{scaled % 10**digits:0{digits}d}"


def ln2_bracket(terms: int = 40) -> tuple[Fraction, Fraction]:
    """Return rationals below and above ln 2 = 2 artanh(1/3)."""
    low = sum(Fraction(2, (2 * i + 1) * 3 ** (2 * i + 1)) for i in range(terms))
    omitted = Fraction(2, (2 * terms + 1) * 3 ** (2 * terms + 1))
    return low, low + omitted * Fraction(9, 8)


def main() -> int:
    """Run every check and return the exit status."""
    denominator = 3 << LAST
    tail = Fraction(300, 2**20)
    ln2_low, ln2_high = ln2_bracket()

    print("1. Certificate, third route (Pascal rows, certified thresholds)")
    numerator, bounds = certificate(66)
    check(
        "683/1000 < sum_(j=67..400) b_j / V_j < 684/1000",
        683 * denominator < 1000 * numerator < 684 * denominator,
    )
    digits = decimals(numerator, denominator, 20)
    print(f"  sum = {digits}...")
    print(f"  b_67 = {bounds[67]}, b_68 = {bounds[68]}")
    check("first 20 decimals equal the reviewer's printed value", digits == REPORTED_DIGITS)
    check(
        "b_67, b_68, b_100 equal the reviewer's printed values",
        all(bounds[j] == value for j, value in REPORTED_B.items()),
    )
    check("first 8 decimals equal the evidence's pinned 0.68352701", digits[:10] == "0.68352701")
    total = Fraction(numerator, denominator) + tail
    print(f"  with the tail 300/2^20: {decimals(total.numerator, total.denominator, 6)}...")

    print("2. Floor 2^67: b_j = 0 only through j = 65")
    weak, _ = certificate(65)
    weak_total = Fraction(weak, denominator) + tail
    print(f"  with the tail: {decimals(weak_total.numerator, weak_total.denominator, 6)}...")
    check("the floor-2^67 bound exceeds ln 2", weak_total > ln2_high)

    print("3. ln 2, the total and the quarter")
    check("ln 2 bracket is ordered and narrow", ln2_low < ln2_high < ln2_low + Fraction(1, 10**30))
    check("56/81 < ln 2", Fraction(56, 81) < ln2_low)
    check("sum + 300/2^20 < 685/1000 < 56/81", total < Fraction(685, 1000) < Fraction(56, 81))
    check("685/1000 / (4 ln 2) < 1/4", Fraction(685, 1000) < ln2_low)
    spare = (ln2_low - total) / ln2_high
    print(f"  spare fraction of ln 2 at least {float(spare):.6f}")

    print("4. Remark 1 without (H68): 1/4 < B(10^800) < 1")
    c_above_81 = 50**19 * 10 > (81 * ln2_high) ** 19
    c_below_82 = 50**19 * 10 < (82 * ln2_low) ** 19
    check("81 < 50 10^(1/19) / ln 2 < 82 (19th powers)", c_above_81 and c_below_82)
    check("log2 10 < 10/3: 2^10 > 10^3", 2**10 > 10**3)
    check("B(10^800) < 1: 82^380 * 2 * 8003 < 3 * 10^800", 82**380 * 2 * 8003 < 3 * 10**800)
    check("B(10^800) > 1/4: 324^380 * 2 > 10^800", 324**380 * 2 > 10**800)

    print(f"{'ALL PASS' if not FAILURES else 'FAILURES: ' + str(FAILURES)}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
