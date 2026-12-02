#!/usr/bin/env python3
"""Checks for L13536: starts with few even steps, in an interval and in a fiber.

T is the shortcut map on all integers: x/2 for even x and (3x + 1)/2 for odd
x. E_t(n) is the number of even terms among n, T(n), ..., T^(t-1)(n), the
even positions of n are p_0 < p_1 < ..., and the staircase is
S_a(n) = sum over p_j < a of 3^j (2/3)^(p_j). alpha = log2 3 and
beta = alpha - 1. The claim's bounds for large sizes are not tested; the run
checks the finite statements that the proofs use.

Checks:

1. Lemma 0.1 in exact rationals, on every integer of [-300, 300] and every
   a <= 40: T^a(n) + 1 = 3^(a - i) 2^(-a) (n + 1 + S_a(n)) with i = E_a(n);
   3^a S_a(n) is an integer; and 0 <= S_a(n) <= 2^i - 1.
2. Clause (a) by enumeration: for h = 6, 8, 10, intervals of 2^h integers
   at five places (two of them negative), a = 0, ..., 6 and the least b
   with 2^b >= 3^a 2^(h+1): the integers of the interval with one number
   i of even positions below a and one word on [a, b) have one state at
   the time a and lie within 2^i - 1 of each other.
3. The bound (0.2) by enumeration on the same intervals: with
   a_0 = 0, a_(j+1) = ceil(alpha a_j) + h + 2, k = 1, 2, 3, N = a_k and
   every s <= h: C_I(N, s) <= 2^s k (s + 1) (N + 1)^floor(s/k).
4. Fibers, exactly. D(s, o, u), the number of integers n with
   T^(s+o)(n) = u, s even positions and o odd ones, depends on u modulo
   3^o and satisfies D(s, o, u) = D(s - 1, o, 2u) + [u = 2 mod 3]
   D(s, o - 1, (2u - 1)/3). For s <= 24 and o <= 10: the sum over the
   residues is binomial(s + o, o); the largest value is at most 2^s and
   at most 1 + v^(s+1)/(1 - (1 + v^(-beta))/v) at v = 9/5; and at
   s = 2m, o = m it is at least binomial(3m, m)/3^m and at least
   (3/2)^(2m)/(3m + 1).
5. The shell inequality (3.1) and the constancy of n + S_t(n), on the
   fibers found among the integers of [-2^11, 2^11) at the clocks
   t = 8, 12, 16: for S_t(n) >= 1 and H = floor(log2 S_t(n)),
   2^(s - H + 1 + o) >= 3^o with o the number of odd positions below H.
6. The endpoints of the lower bound: for m = 1, ..., 5 the integers of
   [0, 2^(3m)) with m odd positions among the first 3m end in [0, 3^m),
   and the same integers less 2^(3m) end 3^m lower.
7. The constants: gamma lies in (0.661186, 0.661188), by an enclosure
   of H_2(p) (1 - alpha p)/(1 - p) on cells in ball arithmetic;
   2^gamma lies in (1.58138, 1.58139); z_0 lies in (1.72654, 1.72655);
   and Lemma 4.2: 7^500 < 5^500 2^243, 5^500 < 2^1161, 3^12 > 2^19, and
   the quadratic has a negative leading coefficient and a negative
   discriminant.
8. The spread of the images in the stages of section 4: for h <= 10 and
   windows of 2^h integers at four places, the integers of a window with
   o odd positions among their first h have images under T^h within
   less than 2 * 3^o of each other.
9. The numbers of section 5: alpha^2 + alpha + 1 < 5.1 and
   5.1 * 12 <= 63; 4 <= h^(1/12) at h = 2^24; 11 alpha/2 > 87/10;
   (8/5)^3 > 4; 2^(2/3) < 127/80 < 15999/10000 < 8/5; (127/80)^9 > 64;
   ln(15999/10000) < 12/25; 124/15999 > 12/1600; alpha^9 < 64; and
   2^gamma < 127/80.
10. The largest fibers, as data: the largest D(s, o, u) for o <= 10 at
   s = 6, 12, 18, 24, with the base of its growth per even position.

What the run cannot show. Theorem 4.1, clause (d) and clause (e) concern
large sizes: nothing here tests them. Check 4 computes exact fibers only
for at most 10 odd positions, so its largest values are lower bounds for
M_s, not M_s.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/evidence/main.py

Runtime: a few seconds; less with --quick, which shortens checks 4 and 5.
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser


def shortcut(x: int) -> int:
    """Return T(x), for any integer x."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def log2_ball(x: arb) -> arb:
    """Return the base-2 logarithm of a ball."""
    return x.log() / arb(2).log()


def staircase(n: int, steps: int) -> tuple[Fraction, int, int]:
    """Return S_a(n), E_a(n) and T^a(n) for a = steps."""
    total = Fraction(0)
    x, evens = n, 0
    for position in range(steps):
        if x % 2 == 0:
            total += Fraction(3**evens * 2**position, 3**position)
            evens += 1
        x = shortcut(x)
    return total, evens, x


def check_identity(checker: Checker) -> None:
    """Check 1: Lemma 0.1."""
    bad = 0
    for n in range(-300, 301):
        for a in range(41):
            total, evens, x = staircase(n, a)
            bad += x + 1 != Fraction(3 ** (a - evens), 2**a) * (n + 1 + total)
            bad += (3**a * total).denominator != 1 or not 0 <= total <= 2**evens - 1
    checker.check(
        'Lemma 0.1 on every integer of [-300, 300] and every a <= 40, in exact rationals',
        bad == 0,
        f'{bad} failures',
    )


def words(n: int, steps: int) -> list[int]:
    """Return the first parities of n, 1 for an odd term."""
    out = []
    x = n
    for _ in range(steps):
        out.append(x % 2)
        x = shortcut(x)
    return out


def check_interval(checker: Checker) -> None:
    """Checks 2 and 3: clause (a) and the bound (0.2), by enumeration."""
    alpha = log2_ball(arb(3))
    bad_meet = bad_count = groups = cases = 0
    for h in (6, 8, 10):
        size = 1 << h
        for left in (0, -size, 12345, -7 * size + 3, 3**9):
            stretch = [0]
            for _ in range(3):
                stretch.append(math.ceil(float(alpha * stretch[-1])) + h + 2)
                bad_count += 3 ** stretch[-2] * 2 ** (h + 1) > 2 ** stretch[-1]
            parities = {n: words(n, stretch[3]) for n in range(left, left + size)}
            for a in range(7):
                b = a
                while 2**b < 3**a * 2 ** (h + 1):
                    b += 1
                classes: dict[tuple[int, tuple[int, ...]], list[int]] = {}
                for n, word in parities.items():
                    classes.setdefault((a - sum(word[:a]), tuple(word[a:b])), []).append(n)
                for (evens, _), members in classes.items():
                    groups += 1
                    states = {staircase(n, a)[2] for n in members}
                    bad_meet += len(states) != 1 or max(members) - min(members) > 2**evens - 1
            for k in (1, 2, 3):
                horizon = stretch[k]
                counts = [0] * (horizon + 2)
                for word in parities.values():
                    counts[horizon - sum(word[:horizon])] += 1
                running = 0
                for s in range(h + 1):
                    running += counts[s]
                    cases += 1
                    bad_count += running > 2**s * k * (s + 1) * (horizon + 1) ** (s // k)
    checker.check(
        f'clause (a) by enumeration on {groups} classes of 15 intervals, 12 of them away from [0, 2^h): one state'
        ' at the time a, and a spread of at most 2^i - 1',
        bad_meet == 0,
        f'{bad_meet} failures',
    )
    checker.check(
        f'the bound (0.2) in {cases} cases on the same intervals, with k = 1, 2, 3 and N = a_k',
        bad_count == 0,
        f'{bad_count} failures',
    )


def fiber_table(most_even: int, most_odd: int) -> list[list[list[int]]]:
    """Return D[s][o][u mod 3^o], the exact sizes of the fibers."""
    table = [[[0] * 3**o for o in range(most_odd + 1)] for _ in range(most_even + 1)]
    table[0][0][0] = 1
    for s in range(most_even + 1):
        for o in range(most_odd + 1):
            if s == 0 and o == 0:
                continue
            modulus = 3**o
            row = table[s][o]
            for u in range(modulus):
                value = table[s - 1][o][2 * u % modulus] if s else 0
                if o and u % 3 == 2:
                    value += table[s][o - 1][(2 * u - 1) // 3 % (modulus // 3)]
                row[u] = value
    return table


def check_fibers(checker: Checker, most_even: int, most_odd: int) -> None:
    """Checks 4 and 10: exact fibers with a bounded number of odd positions."""
    table = fiber_table(most_even, most_odd)
    beta = log2_ball(arb(3)) - 1
    v = arb(9) / 5
    shell = 1 - (1 + (-beta * v.log()).exp()) / v
    good = bool(shell > 0)
    largest = [0] * (most_even + 1)
    for s in range(most_even + 1):
        for o in range(most_odd + 1):
            row = table[s][o]
            good = good and sum(row) == math.comb(s + o, o)
            largest[s] = max(largest[s], max(row))
            if s == 2 * o and o:
                good = good and max(row) * 3**o >= math.comb(3 * o, o)
                good = good and max(row) * (3 * o + 1) * 4**o >= 9**o
        good = good and largest[s] <= 2**s and bool(arb(largest[s]) <= 1 + v ** (s + 1) / shell)
    checker.check(
        f'fibers with s <= {most_even} even and o <= {most_odd} odd positions, exactly: the sizes sum to'
        ' binomial(s + o, o) over the residues; the largest is at most 2^s and at most the shell bound at v = 9/5;'
        ' and at s = 2m, o = m it is at least binomial(3m, m)/3^m and (3/2)^(2m)/(3m + 1)',
        good,
    )
    rows = [f's = {s}: {largest[s]} (base {largest[s] ** (1 / s):.3f})' for s in (6, 12, 18, 24) if s <= most_even]
    checker.check(
        f'data: the largest fibers with at most {most_odd} odd positions (' + '; '.join(rows) + '); the limit of'
        ' the base lies between 3/2 and 2^gamma = 1.5814, and these sizes are far from it',
        all(largest[s] >= 1 for s in range(most_even + 1)),
    )


def check_shells(checker: Checker, bits: int) -> None:
    """Check 5: the constancy of n + S_t(n) on a fiber, and the shell inequality (3.1)."""
    bad = fibers = 0
    for clock in (8, 12, 16):
        groups: dict[tuple[int, int], list[tuple[int, Fraction]]] = {}
        for n in range(-(1 << bits), 1 << bits):
            total, evens, x = staircase(n, clock)
            groups.setdefault((x, evens), []).append((n, total))
        for (_, evens), members in groups.items():
            fibers += 1
            bad += len({n + total for n, total in members}) != 1
            for n, total in members:
                if total >= 1:
                    height = (total.numerator // total.denominator).bit_length() - 1
                    odd = sum(words(n, height))
                    bad += 2 ** (evens - height + 1 + odd) < 3**odd if evens - height + 1 + odd >= 0 else 1
    checker.check(
        f'on {fibers} fibers found in [-2^{bits}, 2^{bits}) at the clocks 8, 12, 16: n + S_t(n) is constant on a'
        ' fiber, and every member satisfies the shell inequality (3.1)',
        bad == 0,
        f'{bad} failures',
    )


def check_endpoints(checker: Checker) -> None:
    """Checks 6 and 8: the endpoints of the lower bound, and the spread of the images."""
    bad = 0
    for m in range(1, 6):
        length = 3 * m
        for n in range(1 << length):
            if sum(words(n, length)) == m:
                end = staircase(n, length)[2]
                bad += not 0 <= end < 3**m
                bad += staircase(n - (1 << length), length)[2] != end - 3**m
    checker.check(
        'the integers of [0, 2^(3m)) with m odd positions among the first 3m end in [0, 3^m), and 2^(3m) lower'
        ' they end 3^m lower, for m <= 5',
        bad == 0,
        f'{bad} failures',
    )
    bad = 0
    for h in range(1, 11):
        for left in (0, -(1 << h), 9**5, -(7**6)):
            ends: dict[int, list[int]] = {}
            for y in range(left, left + (1 << h)):
                ends.setdefault(sum(words(y, h)), []).append(staircase(y, h)[2])
            bad += sum(max(values) - min(values) >= 2 * 3**odd for odd, values in ends.items())
    checker.check(
        'the stages of section 4: in a window of 2^h integers, h <= 10, the integers with o odd positions among'
        ' their first h have images under T^h within less than 2 * 3^o of each other',
        bad == 0,
        f'{bad} failures',
    )


def entropy(p: arb) -> arb:
    """Return the binary entropy of a ball inside (0, 1)."""
    return -(p * log2_ball(p) + (1 - p) * log2_ball(1 - p))


def gamma_above(low: Fraction, high: Fraction, alpha: arb, target: arb, depth: int) -> bool:
    """Return whether H_2(p) (1 - alpha p)/(1 - p) < target on [low, high], by bisection."""
    half = Fraction(1, 2)
    if high <= half:
        top = entropy(arb(high.numerator) / high.denominator)
    elif low >= half:
        top = entropy(arb(low.numerator) / low.denominator)
    else:
        top = arb(1)
    left = arb(low.numerator) / low.denominator
    factor = (1 - alpha * left) / (1 - left)
    if bool(factor < 0) or bool(top * factor < target):
        return True
    if depth == 0:
        return False
    middle = (low + high) / 2
    return gamma_above(low, middle, alpha, target, depth - 1) and gamma_above(middle, high, alpha, target, depth - 1)


def check_constants(checker: Checker) -> None:
    """Checks 7 and 9: gamma, z_0, Lemma 4.2 and the numbers of section 5."""
    alpha = log2_ball(arb(3))
    beta = alpha - 1
    point = arb('0.287769')
    value = entropy(point) * (1 - alpha * point) / (1 - point)
    good = bool(value > arb('0.661186'))
    cells = 64
    edge = Fraction(64, 100)
    good = good and bool(1 / alpha < arb(edge.numerator) / edge.denominator)
    for i in range(cells):
        low = max(Fraction(1, 10**9), edge * i / cells)
        good = good and gamma_above(low, edge * (i + 1) / cells, alpha, arb('0.661188'), 24)
    tiny = arb(1) / 10**9
    good = good and bool(entropy(tiny) < arb('0.6'))
    good = good and bool(arb(2) ** arb('0.661186') > arb('1.58138')) and bool(arb(2) ** arb('0.661188') < arb('1.58139'))
    for z, sign in ((arb('1.72654'), -1), (arb('1.72655'), 1)):
        good = good and bool(sign * (z - 1 - (-beta * z.log()).exp()) > 0)
    good = good and 7**500 < 5**500 * 2**243 and 5**500 < 2**1161 and 3**12 > 2**19
    lead = -Fraction(661 * 19, 500 * 12)
    linear = Fraction(661, 500) - Fraction(243 * 19, 500 * 12) + Fraction(2, 3)
    constant = Fraction(243, 500) - Fraction(2, 3)
    good = good and lead < 0 and linear**2 - 4 * lead * constant < 0
    checker.check(
        'the constants: gamma in (0.661186, 0.661188) by an enclosure on cells; 2^gamma in (1.58138, 1.58139);'
        ' z_0 in (1.72654, 1.72655); and the tangent and the quadratic of Lemma 4.2',
        good,
    )
    good = bool(alpha**2 + alpha + 1 < arb('5.1')) and Fraction(51, 10) * 12 <= 63
    good = good and (2**24) == 4**12 and bool(11 * alpha / 2 > arb('8.7')) and Fraction(8, 5) ** 3 > 4
    v, w = Fraction(127, 80), Fraction(15999, 10000)
    good = good and v**3 > 4 and v < w < Fraction(8, 5) and v**9 > 64
    good = good and bool((arb(w.numerator) / w.denominator).log() < arb(12) / 25)
    good = good and Fraction(124, 15999) > Fraction(12, 1600) and (w - v) / w == Fraction(124, 15999)
    good = good and bool(alpha**9 < 64) and bool(arb(2) ** arb('0.661188') < arb(127) / 80)
    checker.check(
        'the numbers of section 5: alpha^2 + alpha + 1 < 5.1; 11 alpha/2 > 87/10; (8/5)^3 > 4;'
        ' 2^(2/3) < 127/80 < 15999/10000 < 8/5; (127/80)^9 > 64; ln(15999/10000) < 12/25; 124/15999 > 12/1600;'
        ' alpha^9 < 64; 2^gamma < 127/80',
        good,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    ctx.prec = 200
    checker = Checker()
    check_identity(checker)
    check_interval(checker)
    check_fibers(checker, *((12, 8) if args.quick else (24, 10)))
    check_shells(checker, 9 if args.quick else 11)
    check_endpoints(checker)
    check_constants(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
