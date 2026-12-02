#!/usr/bin/env python3
"""Checks for L13535: equivalent forms of the uniform linear floor for even steps.

T is the shortcut map: x/2 for even x and (3x + 1)/2 for odd x, on all
integers. E_t(n) is the number of even terms among n, T(n), ..., T^(t-1)(n),
alpha = log2 3, p = 1/alpha, kappa = 1/(2 - alpha), L* = kappa/(1 - p). The
statements of the claim are open and the implications between them are
asymptotic, so the run checks the finite facts that the proofs use.

Checks:

1. The constants: 1 + alpha kappa = 2 kappa; L* - kappa = L* p;
   L* = 6.52835... > 2 kappa = 4.81884...; D(z)/log2 z is above 1/2 and
   tends to 1/2 as z tends to 1, with D(z) = log2((1 + z)/2), and
   D(z) < p log2 z at z = 8/5; H_2(1/100) < 0.081.
2. Clause (a) on every start below 2^12 and every t <= 300, in exact
   integers: 2^t 3^(-E_t) (n + 1) <= ... written without logarithms as
   3^(t - E) (n + 1) <= 2^t (T^t(n) + 1) and
   2^t 9^E (T^t(n) + 1) <= 3^t 4^E (n + 1).
3. Lemma 2.1: the cycle 1, 2 has 3^1 < 2^2; and on the rational cycles of
   every word of at most 12 parities whose cycle value is positive,
   3^U < 2^P.
4. Clause (b), its counting: on every start below 2^12 and every t <= 300,
   the runs of odd terms started before t number at most E_t + 1.
5. Lemma 5.1 and its proof: for h <= 12 and every 0 <= n < 2^h,
   0 <= T^h(n) < 3^a; the integers n and n - 2^h have the same first h
   parities and T^h(n - 2^h) = T^h(n) - 3^a; and T sends negative integers
   to negative integers.
6. Clause (e) by direct enumeration, with small parameters in place of
   h/100 and of the formulas for r and tau (budgets s = 1, 2; h = 8, 10,
   12; D = 2, 3; every tau from 1 to the least number of odd letters): the
   fine end of the sum is the number P of starts 1 <= n < 2^h with
   E_(Dh)(n) <= s, the sum telescopes to P minus the coarse end, and the
   coarse end is at most W times the largest mean of a class, each class
   mean being at most (number of residues modulo 2^r with at most s even
   terms among r) times ceil(3^tau/2^r) / 3^tau for every r <= h.
7. The arithmetic of clause (e): with r = ceil(3 log2 W) + 5,
   2 W^2/2^r <= 1/(16 W), for W up to 10^6; and for h = 10^4, 10^5 and
   10^6, with s = floor(h/100): r <= h and tau <= h - s.
8. The mirror interval: for h = 8, 10, 12, budgets 1 and 2 and D = 2, 3,
   the start -1 has no even term, so the count over [-2^h, -1] is at
   least 1.
9. Clause (f), the staircase: for every list of positions below 10 and
   every y <= 300, the 2-adic valuation of 3^(a_N) y + D_N (of y for the
   empty list) is the first position at which the parity of the orbit of
   y - 1 differs from the word that is even exactly at the listed
   positions; the valuation of the rational sum agrees with it; and on
   every start n < 2^10, with the first N even positions of the orbit of
   n and y = n + 1, N < 20, it is the position of the next even term.
10. Clause (g), its arithmetic: 6h >= 5 (1 + h) for h >= 5; for h = 2^20,
   log2(100 (2 + h)) <= sqrt h and sqrt h >= 1000; and
   (3 x - 2)^2 - x^2 > 4 x^2 for x > 3, checked as 4 x^2 - 12 x + 4 > 0.
11. Sizes that can be computed, as data: for h = 12, 14, 16, the least
   E_(Dh)(n) over 1 <= n < 2^h at D = 2, 5, 7, against h/100.

What the run cannot show. Clauses (c) and (d) are statements about all
large h and rest on the proof of L13523 and on L13522; nothing here tests
them. Check 6 uses small parameters, at which the bound of clause (e) on
the coarse end need not be below 1; it checks the identity and the two
counting steps, not the sizes. Check 9 tests the lemma of clause (f), not
the bound (SV), which is open.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/evidence/main.py

Runtime: about half a minute; a little less with --quick, which shortens
the last check.
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction
from itertools import combinations, product

from flint import arb, ctx

from tools import Checker, evidence_parser


def shortcut(x: int) -> int:
    """Return T(x), for any integer x."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def log2_ball(x: arb) -> arb:
    """Return the base-2 logarithm of a ball."""
    return x.log() / arb(2).log()


def check_constants(checker: Checker) -> None:
    """Check 1: the constants of the setting."""
    alpha = log2_ball(arb(3))
    p = 1 / alpha
    kappa = 1 / (2 - alpha)
    horizon = kappa / (1 - p)
    good = bool(abs(1 + alpha * kappa - 2 * kappa) < arb('1e-60'))
    good = good and bool(abs(horizon - kappa - horizon * p) < arb('1e-60'))
    good = good and bool(abs(horizon - arb('6.528353')) < arb('1e-6'))
    good = good and bool(abs(2 * kappa - arb('4.818841')) < arb('1e-6')) and bool(horizon > 2 * kappa)
    for z in (arb('1.000001'), arb('1.01'), arb('1.6'), arb(3)):
        ratio = log2_ball((1 + z) / 2) / log2_ball(z)
        good = good and bool(ratio > arb('0.5'))
    near = log2_ball((1 + arb('1.000001')) / 2) / log2_ball(arb('1.000001'))
    good = good and bool(near < arb('0.5000002'))
    z = arb(8) / 5
    good = good and bool(log2_ball((1 + z) / 2) < p * log2_ball(z))
    x = arb(1) / 100
    entropy = -(x * log2_ball(x) + (1 - x) * log2_ball(1 - x))
    good = good and bool(entropy < arb('0.081'))
    checker.check(
        'the constants: 1 + alpha kappa = 2 kappa; L* - kappa = L* p; L* = 6.52835... > 2 kappa = 4.81884...;'
        ' D(z)/log2 z > 1/2, close to 1/2 near z = 1; D(8/5) < p log2(8/5); H_2(1/100) < 0.081',
        good,
    )


def check_orbits(checker: Checker) -> None:
    """Checks 2 and 4: clause (a) and the count of runs, on real orbits."""
    bad_height = bad_runs = 0
    for n in range(1, 1 << 12):
        x, evens, runs, previous_odd = n, 0, 0, False
        for t in range(1, 301):
            if x % 2:
                runs += not previous_odd
                previous_odd = True
            else:
                evens += 1
                previous_odd = False
            x = shortcut(x)
            bad_height += 3 ** (t - evens) * (n + 1) > 2**t * (x + 1)
            bad_height += 2**t * 9**evens * (x + 1) > 3**t * 4**evens * (n + 1)
            bad_runs += runs > evens + 1
    checker.check(
        'clause (a) on every start below 2^12 and every t <= 300, in exact integers',
        bad_height == 0,
        f'{bad_height} failures',
    )
    checker.check(
        'on the same orbits, the runs of odd terms started before t number at most E_t + 1',
        bad_runs == 0,
        f'{bad_runs} failures',
    )


def check_cycles(checker: Checker) -> None:
    """Check 3: Lemma 2.1 on the cycle of 1 and on rational cycles."""
    good = shortcut(1) == 2 and shortcut(2) == 1 and 3**1 < 2**2
    positive = 0
    for length in range(1, 13):
        for word in product((0, 1), repeat=length):
            odd = sum(word)
            if odd == 0:
                continue
            # the rational x with x = T_w(x): 2^P x = 3^U x + C, with C the offset of the word
            offset, seen = 0, 0
            for i, letter in enumerate(word):
                if letter:
                    offset = 3 * offset + 2**i
                    seen += 1
            denominator = 2**length - 3**odd
            if denominator > 0:
                positive += 1
                value = Fraction(offset, denominator)
                # the value is positive and follows the word under the rational map
                x = value
                for letter in word:
                    good = good and x > 0 and (x.numerator % 2 == letter) and x.denominator % 2 == 1
                    x = (3 * x + 1) / 2 if letter else x / 2
                good = good and x == value
            else:
                good = good and Fraction(offset, denominator) < 0
    checker.check(
        f'Lemma 2.1: the cycle 1, 2; and of the words of at most 12 parities with an odd letter, the {positive}'
        ' with 3^U < 2^P are exactly those whose rational cycle is positive',
        good and positive > 0,
    )


def check_endpoint(checker: Checker) -> None:
    """Check 5: Lemma 5.1 and the steps of its proof."""
    bad = 0
    for h in range(1, 13):
        for n in range(1 << h):
            x, y, odd = n, n - (1 << h), 0
            for _ in range(h):
                bad += (x % 2) != (y % 2)
                odd += x % 2
                x, y = shortcut(x), shortcut(y)
                bad += y >= 0
            bad += not 0 <= x < 3**odd
            bad += y != x - 3**odd
    checker.check(
        'Lemma 5.1 for h <= 12: 0 <= T^h(n) < 3^a; n and n - 2^h have the same first h parities;'
        ' T^h(n - 2^h) = T^h(n) - 3^a; and the terms of a negative start are negative',
        bad == 0,
        f'{bad} failures',
    )


def evens(start: int, steps: int) -> int:
    """Return the number of even terms among the first `steps` terms of a start."""
    x, count = start, 0
    for _ in range(steps):
        count += x % 2 == 0
        x = shortcut(x)
    return count


def check_signed_sum(checker: Checker) -> None:
    """Checks 6 and 8: the identity of clause (e) by enumeration, and the mirror interval."""
    bad = cases = 0
    mirror = True
    for h in (8, 10, 12):
        for budget in (1, 2):
            width = sum(math.comb(h, j) for j in range(budget + 1))
            for depth in (2, 3):
                words = []
                for n in range(1, 1 << h):
                    x, zeros = n, 0
                    for _ in range(h):
                        zeros += x % 2 == 0
                        x = shortcut(x)
                    if zeros <= budget:
                        words.append((n, zeros, h - zeros, x))
                bad += len(words) > width
                count = sum(1 for n in range(1, 1 << h) if evens(n, depth * h) <= budget)
                least_odd = min(a for _, _, a, _ in words)
                fine = Fraction(0)
                table = {}
                for _, zeros, a, y in words:
                    key = (zeros, a)
                    if key not in table:
                        table[key] = [int(evens(v, (depth - 1) * h) <= budget - zeros) for v in range(3**a)]
                    fine += table[key][y]
                bad += fine != count
                for tau in range(1, least_odd + 1):
                    cases += 1
                    coarse = Fraction(0)
                    total = Fraction(0)
                    largest = Fraction(0)
                    for _, zeros, a, y in words:
                        marks = table[(zeros, a)]
                        means = []
                        for k in range(a - tau, a + 1):
                            modulus = 3**k
                            members = range(y % modulus, 3**a, modulus)
                            means.append(Fraction(sum(marks[v] for v in members), len(members)))
                        coarse += means[0]
                        largest = max(largest, means[0])
                        total += sum((means[j + 1] - means[j] for j in range(tau)), Fraction(0))
                    bad += total != count - coarse or coarse < 0 or coarse > width * largest
                    # each class mean: at most (residues modulo 2^r with at most `budget` even terms) per period
                    for r in range(1, h + 1):
                        residues = sum(1 for v in range(1 << r) if evens(v, r) <= budget)
                        bad += residues != sum(math.comb(r, j) for j in range(budget + 1))
                        bad += largest > Fraction(residues * -(-(3**tau) // 2**r), 3**tau)
                for start in range(-(1 << h), 0):
                    if evens(start, depth * h) <= budget:
                        break
                else:
                    mirror = False
                mirror = mirror and evens(-1, depth * h) == 0
    checker.check(
        f'clause (e) by enumeration in {cases} cases (h = 8, 10, 12; budgets 1, 2; D = 2, 3; every tau): the fine'
        ' end is the count P, the sum is P minus the coarse end, and the coarse end is within the counting bound',
        bad == 0,
        f'{bad} failures',
    )
    checker.check(
        'on the mirror interval [-2^h, -1] the same count is at least 1, from the start -1',
        mirror,
    )


def valuation(m: int) -> int:
    """Return the 2-adic valuation of a positive integer."""
    return (m & -m).bit_length() - 1


def staircase(y: int, positions: tuple[int, ...]) -> int:
    """Return V(y; p), as the valuation of the integer 3^(a_N) y + D_N."""
    if not positions:
        return valuation(y)
    unlisted = [p - j for j, p in enumerate(positions)]
    last = unlisted[-1]
    return valuation(3**last * y + sum(2**p * 3 ** (last - a) for p, a in zip(positions, unlisted, strict=True)))


def first_mismatch(y: int, positions: tuple[int, ...], limit: int) -> int:
    """Return the first position where the orbit of y - 1 leaves the word, or -1 if none below the limit."""
    listed = set(positions)
    x = y - 1
    for t in range(limit):
        if (x % 2 == 0) != (t in listed):
            return t
        x = shortcut(x)
    return -1


def check_staircase(checker: Checker) -> None:
    """Check 9: the valuation of the staircase is the first mismatch."""
    bad = cases = 0
    for size in range(11):
        for positions in combinations(range(10), size):
            for y in range(1, 301):
                cases += 1
                bad += staircase(y, positions) != first_mismatch(y, positions, 400)
    for positions in combinations(range(8), 3):
        for y in range(1, 40):
            total = y + sum(Fraction(3**j * 2**p, 3**p) for j, p in enumerate(positions))
            bad += total.denominator % 2 == 0 or valuation(total.numerator) != staircase(y, positions)
    for n in range(1, 1 << 10):
        even_positions: list[int] = []
        x, t = n, 0
        while len(even_positions) < 21:
            if x % 2 == 0:
                even_positions.append(t)
            x = shortcut(x)
            t += 1
        bad += sum(staircase(n + 1, tuple(even_positions[:count])) != even_positions[count] for count in range(20))
    checker.check(
        f'clause (f): in {cases} cases (every list of positions below 10, y <= 300) the valuation of the staircase'
        ' is the first mismatch of the orbit of y - 1; the rational sum has the same valuation; and on real'
        ' orbits it is the position of the next even term',
        bad == 0,
        f'{bad} failures',
    )


def check_arithmetic(checker: Checker) -> None:
    """Checks 7 and 10: the arithmetic of clauses (e) and (g)."""
    good = True
    for width in (1, 2, 3, 7, 10, 100, 12345, 10**6):
        r = math.ceil(3 * math.log2(width)) + 5
        good = good and 2**r >= 32 * width**3 and Fraction(2 * width**2, 2**r) <= Fraction(1, 16 * width)
    alpha = log2_ball(arb(3))
    for h in (10**4, 10**5, 10**6):
        s = h // 100
        width = sum(math.comb(h, j) for j in range(s + 1))
        bits = (width - 1).bit_length()  # ceil(log2 width)
        r = 3 * bits + 5  # at least ceil(3 log2 W) + 5
        tau_up = arb(r) / alpha + 1
        good = good and r <= h and bool(tau_up <= h - s)
        good = good and Fraction(2 * width**2, 2**r) <= Fraction(1, 16 * width)
    checker.check(
        'clause (e): 2 W^2/2^r <= 1/(16 W) with r = ceil(3 log2 W) + 5; and r <= h, tau <= h - s at h = 10^4,'
        ' 10^5, 10^6',
        good,
    )
    good = all(6 * h >= 5 * (1 + h) for h in range(5, 2000))
    h = 2**20
    good = good and math.isqrt(h) ** 2 == h and math.isqrt(h) >= 1000
    good = good and 100 * (2 + h) <= 2 ** math.isqrt(h)
    # (3x - 2)^2 - x^2 - 4x^2 = 4x^2 - 12x + 4, positive for x > 3 (its larger root is below 3)
    good = good and all(4 * x * x - 12 * x + 4 > 0 for x in range(3, 2000)) and 4 * 9 - 36 + 4 > 0
    checker.check(
        'clause (g): 6h >= 5 (1 + h) for h >= 5; at h = 2^20, sqrt h >= 1000 and log2(100 (2 + h)) <= sqrt h;'
        ' and (3x - 2)^2 - x^2 > 4 x^2 for x >= 3',
        good,
    )


def check_small_sizes(checker: Checker, sizes: tuple[int, ...]) -> None:
    """Check 11: the least number of even terms at computable sizes, as data."""
    rows = []
    good = True
    for h in sizes:
        for depth in (2, 5, 7):
            least = min(evens(n, depth * h) for n in range(1, 1 << h))
            rows.append(f'h = {h}, D = {depth}: {least}')
            good = good and least > h / 100
    checker.check(
        'data: the least E_(Dh)(n) over 1 <= n < 2^h is above h/100 at every size tried (' + '; '.join(rows) + ')',
        good,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    ctx.prec = 300
    checker = Checker()
    check_constants(checker)
    check_orbits(checker)
    check_cycles(checker)
    check_endpoint(checker)
    check_signed_sum(checker)
    check_staircase(checker)
    check_arithmetic(checker)
    check_small_sizes(checker, (10, 12) if args.quick else (12, 14, 16))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
