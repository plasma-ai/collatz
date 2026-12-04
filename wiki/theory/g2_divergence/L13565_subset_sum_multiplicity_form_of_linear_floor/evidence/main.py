#!/usr/bin/env python3
"""Exact checks of the steps in the proof of L13565, and counts of binary sums of powers of 3/2.

The run checks the identities and the elementary steps of the proof on real
orbits, and the lower bound of clause (a) on every start it tries. Clause
(b) and one direction of clause (c) rest on a theorem in print, which no
finite run tests; the run prints the counts A_h that the theorem bounds, for
the reader to see, and checks nothing about their growth. All arithmetic is
exact, in integers and fractions.

Checks:

1. The product formula (1.1): y_i = gamma_i (y_0 + S_i) with
   gamma_i = 3^(i - E_i) / 2^i, for every start n < 2^10 (n < 2^7 with
   --quick) and i <= 60.
2. Clause (a): M_N(n), the largest number of masks with one sum, computed
   by adding one value at a time, satisfies 3 (n + 1) 3^N M_N(n) >= 4^N,
   for 1 <= n <= 60 and N <= 18 (n <= 20 and N <= 14 with --quick). The
   run prints the largest M_N met.
3. Section 4: for the starts n = 2^s a - 1 with a odd below 2^6 and
   s = 10, 14 (s = 10 with --quick), and every N <= 24 with
   1 <= m <= 12 for m = max(0, min(N, floor(log2(n + 1) - E log2 3))),
   found with integers as the largest m with 2^m 3^E <= n + 1: the 2^m
   sums of the first m values are distinct, the remainders R of the proof
   lie between 0 and (3/2)(3^(E_m) - 1), and the sums of the gamma_i of
   two masks differ by at least 2^(1 - m).
4. Section 5: for every start n < 2^10 (n < 2^7 with --quick) and
   N = 80: at most 4 E_N boundaries are bad, and at every good boundary
   the earlier values add up to less than 8 y_i. Also r^4 = 16/27 is
   below (8/9)^4, and 15 (2/3)^7 <= 1.
5. With no even step: for n = 2^N - 1 the N values are y_0 (3/2)^i and
   M_N(n) = 1, for N <= 16.
6. The constants of clause (c): for kappa = 1/4, (4/3)^7 < 2^6, so
   q = (4/3)^(7/6) < 2; and 3/8 >= 1/4.

Data, not a check: A_h, the largest number of masks of length h whose
binary sum of the powers (3/2)^j lies in one closed interval of length 8,
for h up to 20 (16 with --quick), with A_h^(1/h). The theorem in print
gives A_h <= q^h for large h, for each q > 4/3.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/evidence/main.py

Runtime: about 8 seconds; about 4 with --quick.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import pairwise, product

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def shifted_orbit(n: int, length: int) -> list[int]:
    """Return y_0, ..., y_length with y_i = T^i(n) + 1."""
    out = [n + 1]
    x = n
    for _ in range(length):
        x = step(x)
        out.append(x + 1)
    return out


def even_counts(values: list[int]) -> list[int]:
    """Return E_0, ..., E_length from the shifted values: a payment is an odd shifted value."""
    out = [0]
    for value in values[:-1]:
        out.append(out[-1] + (value & 1))
    return out


def largest_multiplicity(values: list[int]) -> int:
    """Return the largest number of masks with one subset sum."""
    counts = {0: 1}
    for value in values:
        new = dict(counts)
        for total, count in counts.items():
            new[total + value] = new.get(total + value, 0) + count
        counts = new
    return max(counts.values())


def check_product(checker: Checker, top: int) -> None:
    """Check (1.1) on every start below top."""
    good = True
    for n in range(1, top):
        values = shifted_orbit(n, 60)
        evens = even_counts(values)
        tail = Fraction(0)
        for i, value in enumerate(values):
            gamma = Fraction(3 ** (i - evens[i]), 2**i)
            good = good and value == gamma * (values[0] + tail)
            if value & 1:
                tail += 1 / gamma
    checker.check(f'(1.1): y_i = gamma_i (y_0 + S_i) for every n < {top} and i <= 60', good)


def check_lower(checker: Checker, top: int, longest: int) -> None:
    """Check clause (a) by computing M_N(n)."""
    good = True
    largest = (0, 0, 0)
    for n in range(1, top + 1):
        values = shifted_orbit(n, longest)
        for length in range(longest + 1):
            most = largest_multiplicity(values[:length])
            good = good and 3 * (n + 1) * 3**length * most >= 4**length
            largest = max(largest, (most, n, length))
    print(f'  largest M_N(n) met: {largest[0]} at n = {largest[1]}, N = {largest[2]}')
    checker.check(
        f'clause (a): 3 (n + 1) 3^N M_N(n) >= 4^N for 1 <= n <= {top} and N <= {longest}',
        good,
    )


def check_prefix(checker: Checker, shifts: tuple[int, ...]) -> None:
    """Check section 4 on starts with a long first run of odd terms."""
    good = True
    cases = 0
    for shift in shifts:
        for odd in range(1, 2**6, 2):
            n = 2**shift * odd - 1
            values = shifted_orbit(n, 24)
            evens = even_counts(values)
            for length in range(1, 25):
                total = evens[length]
                prefix = 0
                while prefix < length and 2 ** (prefix + 1) * 3**total <= n + 1:
                    prefix += 1
                if prefix == 0 or prefix > 12:
                    continue
                cases += 1
                gammas = [Fraction(3 ** (i - evens[i]), 2**i) for i in range(prefix)]
                tails = [values[i] / gammas[i] - values[0] for i in range(prefix)]
                last = Fraction(values[prefix]) * 2**prefix / 3 ** (prefix - evens[prefix]) - values[0]
                sums = set()
                leading = []
                for mask in product((0, 1), repeat=prefix):
                    lead = sum(g for bit, g in zip(mask, gammas, strict=True) if bit)
                    rest = sum(g * (last - t) for bit, g, t in zip(mask, gammas, tails, strict=True) if bit)
                    value = sum(v for bit, v in zip(mask, values, strict=False) if bit)
                    good = good and value == (values[0] + last) * lead - rest
                    good = good and 0 <= rest <= Fraction(3, 2) * (3 ** evens[prefix] - 1)
                    sums.add(value)
                    leading.append(lead)
                leading.sort()
                gap = min(b - a for a, b in pairwise(leading))
                good = good and len(sums) == 2**prefix and gap >= Fraction(2, 2**prefix)
    print(f'  prefixes checked: {cases}')
    checker.check(
        f'section 4, for n = 2^s a - 1 with s in {shifts}: the first m values have distinct sums, 0 <= R <='
        ' (3/2)(3^(E_m) - 1), and the leading sums are 2^(1 - m) apart',
        good and cases > 0,
    )


def check_boundaries(checker: Checker, top: int) -> None:
    """Check Lemmas 5.1 and 5.2 and two constants."""
    good = Fraction(16, 27) < Fraction(8, 9) ** 4 and 15 * Fraction(2, 3) ** 7 <= 1
    length = 80
    most = 0
    for n in range(1, top):
        values = shifted_orbit(n, length)
        evens = even_counts(values)
        bad = 0
        running = 0
        for i in range(length + 1):
            if any(4 * (evens[i] - evens[j]) > i - j for j in range(i)):
                bad += 1
            else:
                good = good and running < 8 * values[i]
            running += values[i]
        good = good and bad <= 4 * evens[length]
        most = max(most, bad)
    print(f'  most bad boundaries met: {most}')
    checker.check(
        f'section 5, for n < {top} and N = 80: at most 4 E bad boundaries, and the earlier values add up to less'
        ' than 8 y_i at every good one; (8/9)^4 > 16/27; 15 (2/3)^7 <= 1',
        good,
    )


def check_free(checker: Checker) -> None:
    """Check the case with no even step and the constants of clause (c)."""
    good = True
    for length in range(1, 17):
        values = shifted_orbit(2**length - 1, length)
        good = good and all(values[i] * 2**i == values[0] * 3**i for i in range(length))
        good = good and largest_multiplicity(values[:length]) == 1
    checker.check('with no even step, n = 2^N - 1 and N <= 16: y_i = y_0 (3/2)^i and M_N(n) = 1', good)
    checker.check(
        'clause (c): (4/3)^7 < 2^6, so (4/3)^(7/6) < 2; and 3/8 >= 1/4',
        4**7 < 2**6 * 3**7 and Fraction(3, 8) >= Fraction(1, 4),
    )


def print_counts(longest: int) -> None:
    """Print the counts A_h of binary sums of powers of 3/2 in an interval of length 8."""
    print('  A_h, the most masks of length h with sum of (3/2)^j in an interval of length 8:')
    for length in range(4, longest + 1, 4):
        sums = [0]
        for j in range(length):
            term = 3**j * 2 ** (length - 1 - j)
            sums = sums + [value + term for value in sums]
        sums.sort()
        window = 8 * 2 ** (length - 1)
        best = 0
        low = 0
        for high, value in enumerate(sums):
            while value - sums[low] > window:
                low += 1
            best = max(best, high - low + 1)
        print(f'    h = {length}: A_h = {best}, A_h^(1/h) = {best ** (1 / length):.4f}')


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_product(checker, 2**7 if args.quick else 2**10)
    if args.quick:
        check_lower(checker, 20, 14)
        check_prefix(checker, (10,))
    else:
        check_lower(checker, 60, 18)
        check_prefix(checker, (10, 14))
    check_boundaries(checker, 2**7 if args.quick else 2**10)
    check_free(checker)
    print_counts(16 if args.quick else 20)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
