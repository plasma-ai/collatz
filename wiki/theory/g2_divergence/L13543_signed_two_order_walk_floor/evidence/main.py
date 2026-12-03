#!/usr/bin/env python3
"""Checks for L13543 (a signed two-order estimate and a floor for one-ratio walks).

A walk is a sequence of positive integers with 2 x' = 3 x + a, |a| <= 2;
an edge is paid when a is not 0. q = 2/3 and alpha = log2 3. Everything
here is exact: integers and rational numbers, with 3/2 < alpha < 317/200
certified by 2^3 < 3^2 and 3^200 < 2^317.

Checks:

1. The steps. For 1 <= x <= 3000 and every admissible a:
   x' + 2 <= (3/2)(x + 2) and x' - 2 >= (3/2)(x - 2); from 1 the next
   state is 1 or 2 and the edge is paid; from 2 it is 2, 3 or 4 and only
   the edge to 3 is free; from x >= 3 it is at least 4.
2. The telescoped identity 2 q^T y_T = 2 y + sum a_i q^i on 300 walks of
   60 steps drawn with a fixed seed.
3. The signed polynomial. On 200 walks from y >= 3 with at most 3 paid
   edges and several strides d: with R the largest |r_j|, B = 6^R,
   Z = 2 B y and S = sum B a q^(r_j) X^(l_j): the coefficients of S are
   integers of absolute value at most 2 f 9^R; Z + S(q^d) = 2 B q^T y_T;
   its valuation at 2 is at least T + 1; and it is at least Z/3.
4. The margins of the two orders, from 3/2 < alpha < 317/200 and
   m d >= 800: (D_2 - D_1)/m > 0, mu/m > 0.9872 > (D_1 + D_2)/m, and
   0.99 (1 - alpha/2) > 0.2002.
5. The sizes of the local count at L >= 1000: m/d and (L + 10)/d below
   2^-40; the left side of (iv) over m d below 10^-4; H/m below 0.2001;
   and 5 (2 + alpha) + 5 (alpha - 1) s < 3 s for s >= 240.
6. A control for hypothesis (ii): m = 100, Z = 1, beta = 0,
   S = X^100 - 1, d = 100000 satisfy (i), (iii) and (iv), and
   Z + S(x) = x^100 is below Z/3.
7. Least costs. d(m) for 1 <= m <= 20000 (4000 with --quick) by exact
   recursion over predecessors; a least path has at least
   log_(3/2)((m + 2)/3) edges; with eps = 1/10 and D(m) the number of j
   with m q^j >= 1 at distance at least eps from the integers:
   d(m) <= 2 D(m) + 1, and the rounded path is a walk from 1 to m whose
   cost is at most 2 D(m) + 1. The largest d(m) is printed.
8. The explicit form: (m + 2)/3 >= sqrt(m) for 4 <= m <= 10^6 and
   [v - 2]_+^2 >= v^2/2 - 4 on a grid of v in [0, 40].
9. The constants of Remark 5.1 (real x), with ln 2 < 0.693148:
   160000 (ln 2)^2 < 76873; 1000404/80000 + 3/2 <= 14.006;
   1/4 + 9/500 = 0.268 and (9/5)(101/100) = 1.818;
   76873 * 0.268 < 20602; 14.006 + 1.818 < 60 * 0.268;
   2 * 14.006 <= 28.02 and 76873/2 <= 38437. On a grid of real x from 4
   to 400 the count D_eps(x) and the sum S(x) satisfy the two
   inequalities of L13516 that the remark uses.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

Q = Fraction(2, 3)
ALPHA_LOW = Fraction(3, 2)
ALPHA_HIGH = Fraction(317, 200)
W = Fraction(1, 10000)


def successors(x: int) -> list[tuple[int, int]]:
    """Return the pairs (a, x') with 2 x' = 3 x + a, |a| <= 2 and x' positive."""
    return [(a, (3 * x + a) // 2) for a in range(-2, 3) if (3 * x + a) % 2 == 0 and 3 * x + a > 0]


def valuation(value: Fraction) -> int:
    """Return the valuation at 2 of a nonzero rational with odd denominator."""
    count, numerator = 0, value.numerator
    while numerator % 2 == 0:
        numerator //= 2
        count += 1
    return count


def lcg(seed: int) -> int:
    """Return the next state of a fixed linear congruential generator."""
    return (1103515245 * seed + 12345) % 2**31


def check_steps(checker: Checker) -> None:
    """Check the two step inequalities and the three kinds of start."""
    good, low = True, True
    for x in range(1, 3001):
        for _, y in successors(x):
            good = good and 2 * (y + 2) <= 3 * (x + 2) and 2 * (y - 2) >= 3 * (x - 2)
            if x >= 3:
                low = low and y >= 4
    low = low and sorted(successors(1)) == [(-1, 1), (1, 2)] and sorted(successors(2)) == [(-2, 2), (0, 3), (2, 4)]
    checker.check('1 <= x <= 3000: x\' + 2 <= (3/2)(x + 2) and x\' - 2 >= (3/2)(x - 2) on every edge', good)
    checker.check('from 1 the next state is 1 or 2, paid; from 2 only the edge to 3 is free; from x >= 3 the'
                  ' next state is at least 4', low)


def random_walk(seed: int, start: int, length: int, paid: int | None) -> tuple[int, list[int], list[int]]:
    """Return a seed, the states and the corrections of a walk; paid caps the number of paid edges."""
    states, corrections, used = [start], [], 0
    for _ in range(length):
        options = successors(states[-1])
        free = [option for option in options if option[0] == 0]
        seed = lcg(seed)
        if paid is not None and (used >= paid or seed % 16) and free:
            a, y = free[0]
        elif paid is not None and used >= paid:
            a, y = min(options, key=lambda option: abs(option[0]))
        else:
            a, y = options[seed % len(options)]
        used += a != 0
        states.append(y)
        corrections.append(a)
    return seed, states, corrections


def check_identity(checker: Checker) -> None:
    """Check the telescoped identity on walks drawn with a fixed seed."""
    seed, good = 7, True
    for _ in range(300):
        seed, states, corrections = random_walk(seed, 1 + seed % 50, 60, None)
        total = 2 * states[0] + sum(a * Q ** (i + 1) for i, a in enumerate(corrections))
        good = good and 2 * Q**60 * states[-1] == total
    checker.check('300 walks of 60 steps: 2 q^T y_T = 2 y + sum a_i q^i', good)


def check_polynomial(checker: Checker) -> None:
    """Check the signed polynomial of a walk with few paid edges."""
    seed, good, signed, built = 11, True, False, 0
    for _ in range(200):
        seed, states, corrections = random_walk(seed, 3 + seed % 40, 96, 3)
        length = len(corrections)
        paid = [(i + 1, a) for i, a in enumerate(corrections) if a]
        for d in (8, 12, 16):
            labels = [(t, a, round(Fraction(t, d))) for t, a in paid]
            residues = [t - d * label for t, _, label in labels]
            radius = max((abs(r) for r in residues), default=0)
            scale = 6**radius
            coefficients: dict[int, Fraction] = {}
            for (_, a, label), r in zip(labels, residues):
                coefficients[label] = coefficients.get(label, 0) + scale * a * Q**r
            value = 2 * scale * states[0] + sum(c * (Q**d) ** label for label, c in coefficients.items())
            target = 2 * scale * Q**length * states[-1]
            integral = all(c.denominator == 1 and abs(c) <= 2 * max(1, len(paid)) * 9**radius
                           for c in coefficients.values())
            good = good and integral and value == target and valuation(target) >= length + 1
            good = good and 3 * value >= 2 * scale * states[0]
            signed = signed or any(c < 0 for c in coefficients.values())
            built += 1
    checker.check(f'{built} polynomials of walks with at most 3 paid edges: integer coefficients within'
                  ' 2 f 9^R, Z + S(q^d) = 2 B q^T y_T of valuation at least T + 1, and at least Z/3;'
                  ' some have negative coefficients', good and signed)


def check_margins(checker: Checker) -> None:
    """Check the numerical margins of the comparison of the two orders."""
    certified = 2**3 < 3**2 and 3**200 < 2**317
    slack = ALPHA_HIGH / 800
    p_low = 1 - 1 / ALPHA_LOW
    difference = p_low / 100 - 3 * W - slack
    contact = Fraction(99, 100) - 2 * W - slack
    total = Fraction(199, 100) - (Fraction(199, 100) - Fraction(4002, 10000)) / ALPHA_HIGH + 2 * W
    first = Fraction(99, 100) * (1 - ALPHA_HIGH / 2)
    checker.check('3/2 < alpha < 317/200; with m d >= 800: (D_2 - D_1)/m > 0, mu/m > 0.9872 >'
                  ' (D_1 + D_2)/m, and 0.99 (1 - alpha/2) > 0.2002',
                  certified and difference > 0 and contact > Fraction(9872, 10000) > total
                  and first > Fraction(2002, 10000))


def check_sizes(checker: Checker) -> None:
    """Check the size inequalities of the local count at L >= 1000."""
    grid = Fraction(1, 2**20)
    tiny = Fraction(1, 2**40)
    ratios = Fraction(40000, 2**600) < tiny and Fraction(400, 2**700) < tiny and 1010 <= 2**100
    growth = all((length + 11) * 2**10 <= (length + 10) * 2**11 for length in (1000, 2000, 10**6))
    fourth = Fraction(101, 100) * (8 * grid + tiny) + tiny + tiny / 100 < W
    third = Fraction(1, 5) + tiny / 5 + 2 * (1 + ALPHA_HIGH) * grid / 100 < Fraction(2001, 10000)
    window = all(5 * (2 + ALPHA_HIGH) + 5 * (ALPHA_HIGH - 1) * s < 3 * s for s in (240, 241, 1000, 2**1000))
    checker.check('L >= 1000: m/d and (L + 10)/d are below 2^-40; (iv) holds with room; H/m < 0.2001; and'
                  ' 5 (2 + alpha) + 5 (alpha - 1) s < 3 s from s = 240 on',
                  ratios and growth and fourth and third and window)


def check_control(checker: Checker) -> None:
    """Check that the four hypotheses minus (ii) are compatible."""
    m, d = 100, 100000
    k_bound = m * 8 + 1 + 1
    fourth = k_bound + 0 + 9 + 2 <= W * m * d and 2 * m + 2 <= 2**8 and 4 * (m + 1) <= 2**9
    below = 3 * 2 ** (d * m) < 3 ** (d * m)
    checker.check('S = X^100 - 1, Z = 1, d = 100000: (i), (iii), (iv) hold, Z + S(x) = x^100 has valuation'
                  ' 100 d, and it is below Z/3', fourth and below)


def phase_count(m: int) -> int:
    """Return the number of j with m q^j >= 1 at distance at least 1/10 from the integers."""
    count, value = 0, Fraction(m)
    while value >= 1:
        distance = abs(value - round(value))
        count += distance >= Fraction(1, 10)
        value *= Q
    return count


def rounded_path(m: int) -> tuple[bool, int]:
    """Return whether the rounded path of m is a walk from 1 to m, and its cost."""
    rounded, value = [], Fraction(m)
    while True:
        nearest = (2 * value.numerator + value.denominator) // (2 * value.denominator)
        rounded.append(nearest)
        if nearest == 1:
            break
        value *= Q
    rounded.reverse()
    corrections = [2 * later - 3 * earlier for earlier, later in itertools.pairwise(rounded)]
    valid = rounded[0] == 1 and rounded[-1] == m and all(abs(a) <= 2 for a in corrections)
    return valid, sum(a != 0 for a in corrections)


def check_costs(checker: Checker, top: int) -> None:
    """Check the least costs, the lengths of least paths and the comparison with the phase count."""
    cost, length = {1: 0}, {1: 0}
    for m in range(2, top + 1):
        best = None
        for a in range(-2, 3):
            if (2 * m - a) % 3 == 0 and 1 <= (2 * m - a) // 3 < m:
                x = (2 * m - a) // 3
                candidate = (cost[x] + (a != 0), length[x] + 1)
                best = candidate if best is None or candidate < best else best
        cost[m], length[m] = best
    long_enough = all(3 * 3 ** length[m] >= (m + 2) * 2 ** length[m] for m in range(2, top + 1))
    compared, rounded = True, True
    for m in range(1, top + 1):
        phases = phase_count(m)
        compared = compared and cost[m] <= 2 * phases + 1
        if m >= 2:
            valid, paid = rounded_path(m)
            rounded = rounded and valid and cost[m] <= paid <= 2 * phases + 1
    largest = max(cost.values())
    first = min(m for m in cost if cost[m] == largest)
    checker.check(f'1 <= m <= {top}: a least path to m has at least log_(3/2)((m + 2)/3) edges; the largest'
                  f' d(m) is {largest}, first at m = {first}', long_enough and cost[2] == 1 and cost[3] == 1)
    checker.check(f'1 <= m <= {top}, eps = 1/10: d(m) <= 2 D(m) + 1, and the rounded path is a walk from 1 to'
                  ' m of cost between d(m) and 2 D(m) + 1', compared and rounded)


def check_explicit(checker: Checker) -> None:
    """Check the two elementary inequalities behind the explicit form."""
    roots = all((m + 2) ** 2 >= 9 * m for m in range(4, 10**6 + 1, 7)) and (4 + 2) ** 2 >= 36
    squares = all(max(v - 2, 0) ** 2 >= v * v / 2 - 4 for v in (Fraction(i, 8) for i in range(321)))
    checker.check('(m + 2)/3 >= sqrt(m) for m >= 4 on a sample to 10^6, and [v - 2]_+^2 >= v^2/2 - 4 for'
                  ' v in [0, 40]', roots and squares)


def check_real(checker: Checker) -> None:
    """Check the constants of Remark 5.1 and the two inequalities of L13516 it uses, on a grid."""
    ln2 = Fraction(693148, 10**6)
    lower = Fraction(1000404, 80000) + Fraction(3, 2)
    slope = Fraction(1, 4) + Fraction(9, 500)
    shift = Fraction(9, 5) * Fraction(101, 100)
    checker.check(
        'Remark 5.1: 160000 (ln 2)^2 < 76873; 1000404/80000 + 3/2 <= 14.006; 1/4 + 9/500 = 0.268;'
        ' (9/5)(101/100) = 1.818; 76873 * 0.268 < 20602; 14.006 + 1.818 < 60 * 0.268;'
        ' 2 * 14.006 <= 28.02; 76873/2 <= 38437',
        160000 * ln2**2 < 76873
        and lower <= Fraction(14006, 1000)
        and slope == Fraction(268, 1000)
        and shift == Fraction(1818, 1000)
        and 76873 * slope < 20602
        and Fraction(14006, 1000) + shift < 60 * slope
        and 2 * Fraction(14006, 1000) <= Fraction(2802, 100)
        and Fraction(76873, 2) <= 38437,
    )
    q = Fraction(2, 3)
    good = True
    for numerator in range(4 * 37, 400 * 37 + 1, 5):
        x = Fraction(numerator, 37)
        nearest = int(x + Fraction(1, 2))
        sums = []
        for start in (x, Fraction(nearest)):
            total, value = (Fraction(0), start)
            for _ in range(60):
                total += min(value % 1, 1 - value % 1) ** 2
                value *= q
            sums.append(total)
        good = good and abs(sums[0] - sums[1]) <= Fraction(3, 2)
        for eps in (Fraction(1, 10), Fraction(1, 25)):
            count, value = (0, x)
            while value >= 1:
                count += min(value % 1, 1 - value % 1) >= eps
                value *= q
            tail = Fraction(4, 9) ** 60 / (1 - Fraction(4, 9)) * x**2
            good = (good and eps**2 * count <= sums[0]
                    and sums[0] <= Fraction(count, 4) + (eps**2 * (count + 1) + 1) * Fraction(9, 5) + tail)
    checker.check(
        'for real x on a grid from 4 to 400 and eps = 1/10, 1/25: eps^2 D_eps(x) <= S(x) <='
        ' D_eps(x)/4 + (eps^2 (D_eps(x) + 1) + 1)/(1 - q^2), and |S(x) - S(m)| <= 3/2 at the nearest integer m',
        good,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_steps(checker)
    check_identity(checker)
    check_polynomial(checker)
    check_margins(checker)
    check_sizes(checker)
    check_control(checker)
    check_costs(checker, 4000 if args.quick else 20000)
    check_explicit(checker)
    check_real(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
