#!/usr/bin/env python3
"""Exact checks of the steps in the proof of L13552 (runs that return to a low head).

The claim rests on Theorem 3 of Bugeaud and Laurent (1996) at the prime 3
and on L13496 (a), which this run does not rerun. It checks the arithmetic
around them. Integer and rational arithmetic is exact; logarithms are taken
in ball arithmetic (python-flint arb, 256 bits), where a comparison counts
only when it is certain for every real number in the balls.

Checks:

1. The constants: 54.29 < c = 72/(ln 3)^3 < 54.31; 10 ln 3 > 10; and, for
   1 <= g <= 200 and odd y from 5 to 2001 prime to 3, the quantity
   b' = g/ln y + 1/ln 3 of the theorem has
   ln b' + ln ln 3 + 2/5 < ln(g + 1) + 2/5.
2. One run, on the orbits of the odd starts below 2^16 (2^12 with
   --quick): at every maximal odd run with head x, d odd terms, g even
   terms after them and next head y, x + 1 = 2^d a with a odd,
   3^d a = 2^g y + 1, and 3 does not divide y.
3. The bound of the theorem as the proof uses it, on a box: for
   1 <= g <= 400 (100 with --quick) and odd y from 5 to 4001 prime to 3,
   v_3(2^g y + 1) <= c max(ln b' + ln ln 3 + 2/5, 10 ln 3)^2 ln y. The
   largest valuation in the box and the least value of the bound are
   printed: the theorem is far from sharp there, so this guards against a
   misreading and proves nothing. Control, the excluded pair y = 1:
   v_3(2^g + 1) is 1 + v_3(g) at odd g and 0 at even g, for g <= 2000.
4. Cycles. For the cycles of x -> x/2, (3x + q)/2 on the positive integers
   that the starts up to 3000 reach, q among 1, 5, 7, 11, 13, 17, 23, and
   for the three known cycles of the shortcut map on the negative integers:
   2^n is the product of 3 + q/x over the odd elements; every head has one
   incoming run; and the number of odd elements whose next head is at most
   Y, counted from the definition, is the sum of the depths of the runs
   that come into the heads up to Y, for every Y. On the negative cycles
   n < 2K.
5. The threshold of (c). With t_0 = 4400 ln 2: t_0 + 2/5 > 10 ln 3;
   10 c (t_0 + 2/5)^2 t_0 < e^(t_0/100); and 1/100 - 2/(t + 2/5) - 1/t > 0
   at t = 300, so the difference of the logarithms increases from there
   on. Control: at 4300 ln 2 the inequality fails.

What the run does not check: Theorem 3 and L13496 (a), which are consumed
as stated; and the claim, which is about cycles that are not known to
exist. Finite checks accompany the proof and do not replace it.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13552_low_head_return_count/evidence/main.py

Runtime: a few seconds; --quick uses shorter ranges.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ORBIT_BITS = 16
QUICK_ORBIT_BITS = 12
BOX_GAPS = 400
QUICK_BOX_GAPS = 100
BOX_HEADS = 4001
MULTIPLIERS = (1, 5, 7, 11, 13, 17, 23)
NEGATIVE_STARTS = (-1, -5, -17)
THRESHOLD_BITS = 4400
CONTROL_BITS = 4300


def v3(n: int) -> int:
    """Return the 3-adic valuation of the nonzero integer n."""
    count = 0
    while n % 3 == 0:
        n //= 3
        count += 1
    return count


def step(x: int, q: int = 1) -> int:
    """Return x/2 at even x and (3x + q)/2 at odd x."""
    return (3 * x + q) // 2 if x & 1 else x // 2


def runs_of(terms: list[int]) -> list[tuple[int, int, int, int]]:
    """Return (head, depth, gap, next head) for each complete run of a list that ends at a head."""
    out = []
    i = 0
    while i < len(terms) - 1:
        head = i
        while terms[i] & 1:
            i += 1
        depth = i - head
        while not terms[i] & 1:
            i += 1
        out.append((terms[head], depth, i - head - depth, terms[i]))
    return out


def cycle_through(start: int, q: int) -> list[int] | None:
    """Return the cycle that the orbit of start enters, from its least odd head, or None."""
    seen = {}
    x = start
    while x not in seen:
        if abs(x) > 10**30:
            return None
        seen[x] = len(seen)
        x = step(x, q)
    cycle = []
    first = x
    while True:
        cycle.append(x)
        x = step(x, q)
        if x == first:
            break
    n = len(cycle)
    heads = [i for i in range(n) if cycle[i] & 1 and not cycle[i - 1] & 1]
    if not heads:
        return cycle if n == 1 else None
    pivot = min(heads, key=lambda i: cycle[i])
    return cycle[pivot:] + cycle[:pivot]


def check_constants(checker: Checker) -> None:
    """Check the constants of the proof and the bound on b'."""
    ln3 = arb(3).log()
    c = 72 / ln3**3
    checker.check(
        "54.29 < c = 72/(ln 3)^3 < 54.31 and 10 ln 3 > 10",
        bool(c > arb("54.29")) and bool(c < arb("54.31")) and bool(10 * ln3 > 10),
    )
    good = True
    for g in range(1, 201):
        for y in range(5, 2002, 2):
            if y % 3 == 0:
                continue
            b_prime = g / arb(y).log() + 1 / ln3
            good = good and bool(b_prime.log() + ln3.log() < arb(g + 1).log())
    checker.check(
        "for 1 <= g <= 200 and odd y in [5, 2001] prime to 3: ln b' + ln ln 3 < ln(g + 1)",
        good,
    )


def check_runs(checker: Checker, bits: int) -> None:
    """Check the identity of one run on real orbits."""
    good = True
    count = 0
    for start in range(3, 1 << bits, 2):
        terms = [start]
        while terms[-1] != 1:
            terms.append(step(terms[-1]))
        for head, depth, gap, following in runs_of(terms):
            a, rest = divmod(head + 1, 1 << depth)
            good = (good and rest == 0 and a & 1 == 1
                    and 3**depth * a == (following << gap) + 1 and following % 3 != 0)
            count += 1
    checker.check(
        f"on the orbits of the odd starts below 2^{bits}: x + 1 = 2^d a with a odd,"
        f" 3^d a = 2^g y + 1 and 3 does not divide y, at each of {count} runs",
        good,
    )


def check_box(checker: Checker, gaps: int) -> None:
    """Check the theorem's bound on a box, and the excluded pair exactly."""
    ln3 = arb(3).log()
    c = 72 / ln3**3
    floor_term = 10 * ln3
    good = True
    largest = 0
    least_bound = None
    for g in range(1, gaps + 1):
        power = 1 << g
        for y in range(5, BOX_HEADS + 1, 2):
            if y % 3 == 0:
                continue
            valuation = v3(power * y + 1)
            largest = max(largest, valuation)
            lny = arb(y).log()
            inner = (g / lny + 1 / ln3).log() + ln3.log() + arb("0.4")
            if bool(inner < floor_term):
                inner = floor_term
            bound = c * inner**2 * lny
            good = good and bool(bound > valuation)
            if least_bound is None or bool(bound < least_bound):
                least_bound = bound
    print(f"  the box: largest valuation {largest}; least value of the bound {float(least_bound.mid()):.1f}")
    checker.check(
        f"for 1 <= g <= {gaps} and odd y in [5, {BOX_HEADS}] prime to 3:"
        " v_3(2^g y + 1) is below the bound of the theorem",
        good,
    )
    checker.check(
        "the excluded pair: v_3(2^g + 1) = 1 + v_3(g) at odd g and 0 at even g, for g <= 2000",
        all(v3((1 << g) + 1) == (1 + v3(g) if g & 1 else 0) for g in range(1, 2001)),
    )


def check_cycles(checker: Checker) -> None:
    """Check the product identity and the count on cycles of the maps with 3x + q."""
    cycles = {}
    for q in MULTIPLIERS:
        for start in range(1, 3001):
            cycle = cycle_through(start, q)
            if cycle is not None and len(cycle) > 2:
                cycles[(q, min(cycle))] = (q, cycle)
    for start in NEGATIVE_STARTS:
        cycle = cycle_through(start, 1)
        cycles[(1, min(cycle))] = (1, cycle)
    product_ok = one_run_ok = count_ok = negative_ok = True
    for q, cycle in cycles.values():
        n = len(cycle)
        odd = [x for x in cycle if x & 1]
        value = Fraction(1)
        for x in odd:
            value *= 3 + Fraction(q, x)
        product_ok = product_ok and value == 2**n
        if cycle[0] < 0:
            negative_ok = negative_ok and n < 2 * len(odd)
        if n == 1:
            continue
        runs = runs_of([*cycle, cycle[0]])
        heads = [following for _, _, _, following in runs]
        one_run_ok = one_run_ok and len(set(heads)) == len(heads) and sum(d for _, d, _, _ in runs) == len(odd)
        next_head = {}
        for head, depth, _, following in runs:
            position = cycle.index(head)
            for k in range(depth):
                next_head[cycle[position + k]] = following
        for bound in sorted(set(heads)):
            direct = sum(1 for x in odd if next_head[x] <= bound)
            by_heads = sum(d for _, d, _, following in runs if following <= bound)
            count_ok = count_ok and direct == by_heads
    checker.check(
        f"on {len(cycles)} cycles of the maps with 3x + q: 2^n is the product of 3 + q/x over the odd elements",
        product_ok and len(cycles) >= 10,
    )
    checker.check(
        "on those cycles every head has one incoming run, and the count from the definition is the"
        " sum of the depths of the runs that come into the low heads, at every cutoff",
        one_run_ok and count_ok,
    )
    checker.check("on the three negative cycles of the shortcut map n < 2K", negative_ok)


def check_threshold(checker: Checker) -> None:
    """Check the inequality behind (c) at its threshold and the control below it."""
    c = 72 / arb(3).log() ** 3

    def margin(bits: int) -> arb:
        t = bits * arb(2).log()
        return t / 100 - (10 * c).log() - 2 * (t + arb("0.4")).log() - t.log()

    t0 = THRESHOLD_BITS * arb(2).log()
    print(
        f"  the threshold: ln(K^(1/100)) - ln(10 c (ln K + 2/5)^2 ln K) is"
        f" {float(margin(THRESHOLD_BITS).mid()):.4f} at K = 2^{THRESHOLD_BITS}"
        f" and {float(margin(CONTROL_BITS).mid()):.4f} at K = 2^{CONTROL_BITS}"
    )
    checker.check(
        f"at K = 2^{THRESHOLD_BITS}: ln K + 2/5 > 10 ln 3 and 10 c (ln K + 2/5)^2 ln K < K^(1/100),"
        " with the difference of the logarithms above 0.13",
        bool(t0 + arb("0.4") > 10 * arb(3).log()) and bool(margin(THRESHOLD_BITS) > arb("0.13")),
    )
    checker.check(
        "1/100 - 2/(t + 2/5) - 1/t > 0 at t = 300, and 300 < 4400 ln 2",
        Fraction(1, 100) - Fraction(2 * 5, 1502) - Fraction(1, 300) > 0 and bool(t0 > 300),
    )
    checker.check(
        f"control: at K = 2^{CONTROL_BITS} the inequality fails",
        bool(margin(CONTROL_BITS) < 0),
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    check_constants(checker)
    check_runs(checker, QUICK_ORBIT_BITS if args.quick else ORBIT_BITS)
    check_box(checker, QUICK_BOX_GAPS if args.quick else BOX_GAPS)
    check_cycles(checker)
    check_threshold(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
