#!/usr/bin/env python3
"""Independent recomputation of the section-7 certificate of claim L13496.

Route (differs from both constructions of the frozen evidence):
- binomial rows by the multiplicative recurrence C(j, o+1) = C(j, o)(j-o)/(o+1),
  not math.comb;
- the threshold o_*(j, d) by a DESCENDING search from o = j + 1, together
  with an explicit check that the defining inequality is monotone in o
  (false below o_*, true from o_* on), so the least o is certified;
- each upper tail as the complement 2^j minus a prefix sum of the row;
- the total as one integer numerator over the common denominator 3 * 2^400,
  compared with the bracket by integer cross-multiplication.

Second threshold: from the exact cap of Lemma 2.2,
2^o T^j(x) <= 3^(o+1) 2^o + 3^o - 2^o for x <= V_j, a class with o_j = o
can only reach T^j(x) > V_(j-d) if 3^(o+1) 2^o + 3^o - 2^o > V_(j-d) 2^o.
The least such o is >= the proof's o_*, so its certificate must be <= the
proof's. Both are printed.

Also: every integer comparison of the proof (Lemma 3.1, the induction, the
tail, the total, remark 1), Lemma 3.1 for j <= 1200, the floor table and
the two controls, with ln 2 bracketed by exact partial sums of
2 artanh(1/3) (lower: partial sum; upper: partial sum + geometric remainder).
"""

import sys
from fractions import Fraction

LAST = 400
DROPS = (1, 2, 3, 4)
FAILURES = []


def check(label, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        FAILURES.append(label)


def binomial_row(j):
    row = [1]
    for o in range(j):
        row.append(row[-1] * (j - o) // (o + 1))
    return row


def proof_holds(j, d, o):
    # 3^o (3 * 2^o + 1) >= V_(j-d) 2^o with V_i = 3 * 2^i
    return 3**o * (3 * 2**o + 1) >= 3 * 2 ** (j - d) * 2**o


def sharp_holds(j, d, o):
    # 3^(o+1) 2^o + 3^o - 2^o > V_(j-d) 2^o  (strict: T^j(x) > V_(j-d) possible)
    return 3 ** (o + 1) * 2**o + 3**o - 2**o > 3 * 2 ** (j - d) * 2**o


def least_by_descent(holds, j, d):
    o = j + 1
    if not holds(j, d, o):
        raise ArithmeticError(f"no threshold at o = j + 1 for j = {j}, d = {d}")
    while o > 0 and holds(j, d, o - 1):
        o -= 1
    return o


def certificate(zero_through, holds, drops=DROPS, per_class=2, monotone_check=False):
    """Return (numerator over 3 * 2^LAST, bounds dict)."""
    bounds = {}
    monotone_bad = 0
    for j in range(zero_through + 1, LAST + 1):
        row = binomial_row(j)
        prefix = [0]
        for value in row:
            prefix.append(prefix[-1] + value)
        if prefix[j + 1] != 2**j:
            raise ArithmeticError(f"row {j} does not sum to 2^j")
        best = None
        for d in drops:
            o = least_by_descent(holds, j, d)
            if monotone_check:
                monotone_bad += sum(
                    holds(j, d, t) != (t >= o) for t in range(0, j + 2)
                )
            tail = 2**j - prefix[o]
            previous = bounds[j - d] if j - d > zero_through else 0
            value = previous + per_class * tail
            best = value if best is None else min(best, value)
        bounds[j] = best
    numerator = sum(b << (LAST - j) for j, b in bounds.items())
    return numerator, bounds, monotone_bad


def decimals(numerator, denominator, digits):
    scaled = numerator * 10**digits // denominator
    return f"{scaled // 10**digits}.{scaled % 10**digits:0{digits}d}"


def ln2_bracket(terms=60):
    # ln 2 = 2 artanh(1/3) = sum_{i>=0} 2 / ((2i+1) 3^(2i+1)), positive terms
    partial = sum(Fraction(2, (2 * i + 1) * 3 ** (2 * i + 1)) for i in range(terms))
    # remainder < first omitted term / (1 - 1/9)
    first = Fraction(2, (2 * terms + 1) * 3 ** (2 * terms + 1))
    return partial, partial + first * Fraction(9, 8)


def main():
    denominator = 3 << LAST
    ln2_lo, ln2_hi = ln2_bracket()
    print("Integer comparisons of the proof")
    check("3^6309 < 2^10000 (log_3 2 > 6309/10000)", 3**6309 < 2**10000)
    check(
        "27^10000 < 2^9500 * 17^6309 * 10^3691",
        27**10000 < 2**9500 * 17**6309 * 10**3691,
    )
    check("3^19 * 2^20 >= 5^20", 3**19 * 2**20 >= 5**20)
    check("10 * (2/5) + 6 <= 10", 10 * Fraction(2, 5) + 6 <= 10)
    check("2 * (17/10)^2 = 289/50 < 6", 2 * Fraction(17, 10) ** 2 < 6)
    check("31^20 < 2 * 30^20", 31**20 < 2 * 30**20)
    check("300000 < 2^20", 300000 < 2**20)
    check("685 * 81 = 55485 < 56000", 685 * 81 == 55485 < 56000)
    check("56/81 = 2/3 + 2/81", Fraction(2, 3) + Fraction(2, 81) == Fraction(56, 81))
    check("56/81 < ln 2 (exact lower partial sum of 2 artanh(1/3))", Fraction(56, 81) < ln2_lo)
    check("324^2 > 10^5", 324**2 > 10**5)
    check("V_66 = 3*2^66 < 2^68 <= 3*2^67 = V_67", 3 * 2**66 < 2**68 <= 3 * 2**67)
    check("(20/19)(1/20) = 1/19 and (1/19)(1/20) = 1/380",
          Fraction(20, 19) * Fraction(1, 20) == Fraction(1, 19)
          and Fraction(1, 19) * Fraction(1, 20) == Fraction(1, 380))

    print("Lemma 3.1 for j = 0..1200 (twentieth powers), tightest ratio")
    bad = 0
    worst = (0.0, None)
    for j in range(0, 1201):
        # least o with 3^(o+2) > 2^j by ascending integer search
        o0 = 0
        while 3 ** (o0 + 2) <= 2**j:
            o0 += 1
        row = binomial_row(j)
        tail = sum(row[o0:])
        if not ((100 * tail) ** 20 <= 289**20 * 2 ** (19 * j)):
            bad += 1
        ratio = (100 * tail) ** 20 / (289**20 * 2 ** (19 * j)) if j < 900 else None
        if ratio is not None and ratio > worst[0]:
            worst = (ratio, j)
    check("sum_{3^(o+2) > 2^j} C(j, o) <= (289/100) 2^(19j/20), j <= 1200", bad == 0)
    print(f"  largest (tail / (2.89 * 2^(0.95 j)))^20 for j < 900: {worst[0]:.3e} at j = {worst[1]}")

    print("Certificate, proof threshold, descending search, complement tails")
    numerator, bounds, monotone_bad = certificate(66, proof_holds, monotone_check=True)
    check("threshold inequality monotone in o for every (j, d), j = 67..400", monotone_bad == 0)
    check(
        "683/1000 < sum_{j=67}^{400} b_j / V_j < 684/1000",
        683 * denominator < 1000 * numerator < 684 * denominator,
    )
    print(f"  sum = {decimals(numerator, denominator, 20)}...")
    print(f"  b_67 = {bounds[67]}, b_68 = {bounds[68]}, b_100 = {bounds[100]}")
    print(f"  b_400 has {bounds[400].bit_length()} bits; sum of all b_j = {sum(bounds.values())}")
    check("b_j nondecreasing", all(bounds[j] <= bounds[j + 1] for j in range(67, 400)))
    tail = Fraction(300, 2**20)
    total = Fraction(numerator, denominator) + tail
    check("sum + 300/2^20 < 685/1000", total < Fraction(685, 1000))
    check("685/1000 < ln 2 (so the margin total is < 1/4)", Fraction(685, 1000) < ln2_lo)
    spare_lo = (ln2_lo - total) / ln2_hi
    spare_hi = (ln2_hi - total) / ln2_lo
    print(f"  spare fraction (ln 2 - bound)/ln 2 in [{float(spare_lo):.6f}, {float(spare_hi):.6f}]")

    print("Certificate with the sharp cap of Lemma 2.2 (must be no larger)")
    sharp_numerator, sharp_bounds, _ = certificate(66, sharp_holds)
    print(f"  sharp sum = {decimals(sharp_numerator, denominator, 20)}...")
    check("sharp certificate <= proof certificate", sharp_numerator <= numerator)
    check("sharp b_j <= proof b_j for every j",
          all(sharp_bounds[j] <= bounds[j] for j in bounds))
    differ = sum(
        least_by_descent(sharp_holds, j, d) != least_by_descent(proof_holds, j, d)
        for j in range(67, LAST + 1) for d in DROPS
    )
    print(f"  (j, d) pairs where the sharp threshold exceeds the proof threshold: {differ}")

    print("Drops: which d attain the minimum")
    used = {}
    for j in range(67, LAST + 1):
        row = binomial_row(j)
        prefix = [0]
        for value in row:
            prefix.append(prefix[-1] + value)
        for d in DROPS:
            o = least_by_descent(proof_holds, j, d)
            previous = bounds[j - d] if j - d > 66 else 0
            if previous + 2 * (2**j - prefix[o]) == bounds[j]:
                used[d] = used.get(d, 0) + 1
    print(f"  number of j at which drop d attains the minimum: {dict(sorted(used.items()))}")

    print("Floor table rows (b_j = 0 through j = f - 2) and controls")
    for f in (71, 68, 67, 66, 64, 60, 50, 40, 22):
        num, _, _ = certificate(f - 2, proof_holds)
        value = Fraction(num, denominator) + tail
        below_one = value < ln2_lo
        above_one = value > ln2_hi
        below_four = value < 4 * ln2_lo
        above_four = value > 4 * ln2_hi
        decided = (below_one or above_one) and (below_four or above_four)
        print(
            f"  floor 2^{f}: {decimals(value.numerator, value.denominator, 6)}..."
            f" below ln 2: {below_one}, below 4 ln 2: {below_four}, decided: {decided}"
        )
    single, _, _ = certificate(66, proof_holds, drops=(1,))
    three, _, _ = certificate(66, proof_holds, per_class=3)
    v1 = Fraction(single, denominator) + tail
    v3 = Fraction(three, denominator) + tail
    print(f"  control d = 1 only: {decimals(v1.numerator, v1.denominator, 6)}..., above ln 2: {v1 > ln2_hi}")
    print(f"  control 3 per class: {decimals(v3.numerator, v3.denominator, 6)}..., above ln 2: {v3 > ln2_hi}")
    pair, _, _ = certificate(66, proof_holds, drops=(1, 2))
    print(f"  drops (1, 2) alone give the same sum: {pair == numerator}")

    print(f"{'ALL PASS' if not FAILURES else 'FAILURES: ' + str(FAILURES)}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
