#!/usr/bin/env python3
"""Checks for L13511 (chains with a rational ratio and few defects).

A chain is a sequence of positive integers x_0, ..., x_L with
q x_(i+1) = m_i x_i + d_i, where q >= 2, each m_i lies in a finite set of
integers greater than q and coprime to q, and |d_i| <= D. The d_i are the
defects. With one numerator p and D = p + q this is the chain of the ratio
p/q.

Checks (section numbers are those of the proof page):

1. Section 2, the algebra of the chain lemma, on every chain with at most
   three non-zero defects from a range of starts, for the ratios 3/2, 5/2
   and 27/8, and on every chain with at most two for the numerators 9, 27,
   81 over 8 with D = 44. On each chain: the unfolded sum (2.1); the size
   bounds (2.2); the step inequality of section 3; for a start above
   h = D/(a - q), that no vanishing subsum holds exactly one end term,
   that after a largest vanishing set of defect terms is deleted the rest
   has no proper vanishing subsum, and the divisibilities (2.3) and (2.4)
   of the common factor; for a start at most h, the free prefix and the
   bounded state after the first non-zero defect. The numbers of chains
   are pinned.
2. Section 2, one example: at 3/2 the chain 8, 13, 18 has both end terms
   in a proper vanishing subsum, 72 - 72 + 6 - 6. This is why a vanishing
   set of defect terms is deleted first.
3. Section 4, the chain of nearest integers. For rational x and each of
   3/2, 5/2, 27/8 and 5/3, with either choice at a tie: the defect
   identity, |d| <= (p + q)/2, a zero defect between two phases within
   1/(2(p + q)) of an integer, at most twice the count non-zero defects,
   the bounded top of the chain, and x <= n_0 + 1/2.
4. Section 4, data: the least count over every integer x with
   2^17 <= x < 2^18, the first x attaining it and the number that attain
   it, pinned for 3/2, 27/8 and 5/2.
5. Section 5, the digit law. For seven laws and every rational u with
   denominator at most 48 in [0, 1]: all support phases agree exactly
   when g u is an integer, g being the gcd of the support differences.
   In double precision, with a margin: the factor bound (5.1) on a grid,
   the product against a sum over digit words, and the bound of the
   transform by the count on samples.
6. Controls. An integer ratio: at 3 every phase of 3^h is an integer, so
   the count is 0. A law on a coset: for digits 0 and 3 the phases agree
   at u = 1/3, which is not an integer. A chain allowed to reach 0
   continues for ever: 1, 0, 0, ... at 3/2. A free chain from q^L has
   length L, so the term log_q(x_0 + 2) of the lemma is needed.

What the run does not check: the constants. They come from a finiteness
theorem with no bound on its exceptional set, and no computation can test
them. Checks 1 to 4 and 6 are exact, in integers and rationals. Check 5 is
exact in its first part and in double precision in the rest.

The program reads no input and writes no file. Exit status 0 means every
check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/evidence/main.py

Runtime: under a minute in full, a few seconds with --quick.
"""

from __future__ import annotations

import cmath
import math
import sys
from fractions import Fraction
from itertools import combinations, product

from tools import Checker, evidence_parser

RATIOS = ((3, 2), (5, 2), (27, 8))
GAME = (8, (9, 27, 81), 44)
GAME_STARTS = (1, 2, 8, 44, 45, 64, 512, 4096)
# (system, defects allowed, largest start) -> chains by number of non-zero defects
CHAINS = {
    ('3/2', 3, 96): (221, 2117, 21194, 211668),
    ('5/2', 3, 96): (221, 2971, 41774, 584724),
    ('27/8', 3, 96): (140, 1351, 13555, 135532),
    ('9,27,81/8', 2, 0): (182, 9057, 452251),
    ('3/2', 2, 32): (94, 847, 8482),
    ('5/2', 2, 32): (94, 1192, 16853),
    ('27/8', 2, 32): (67, 618, 6221),
    ('9,27,81/8', 1, 0): (182, 9057),
}
LABELS = (
    'the unfolded sum (2.1)',
    'the size bounds (2.2)',
    'the step inequality of section 3',
    'a start at most h: the free prefix and the state after the first defect',
    'a start above h: no vanishing subsum holds exactly one end term',
    'a start above h: the rest has no proper vanishing subsum',
    'a start above h: the common factor divides as in section 2',
    'a start above h: (2.3), as an equality and a divisibility',
    'a start above h: (2.4) and the height of the tuple',
    'a start above h: the numerator of the free tail divides the common factor',
)
# ratio -> (least count, first integer attaining it, number attaining it)
LEAST = {(3, 2): (13, 168149, 9), (27, 8): (5, 134676, 4), (5, 2): (4, 156250, 1)}
LAWS = (
    ((0, 1), (1, 1)),
    ((-1, 1), (1, 1)),
    ((0, 1, 2), (1, 1, 1)),
    ((0, 1), (1, 3)),
    ((0, 3), (1, 1)),
    ((-7, 5, 23), (1, 2, 4)),
    ((0, 2, 5), (2, 1, 1)),
)
MARGIN = 1e-9


def prime_factors(value: int) -> set[int]:
    """Return the set of primes dividing a positive integer."""
    primes = set()
    factor = 2
    while factor * factor <= value:
        while value % factor == 0:
            primes.add(factor)
            value //= factor
        factor += 1
    if value > 1:
        primes.add(value)
    return primes


def split(value: int, primes: set[int]) -> tuple[int, int]:
    """Return the part of |value| on the given primes and the part off them."""
    value = abs(value)
    on = 1
    for prime in primes:
        while value % prime == 0:
            value //= prime
            on *= prime
    return on, value


class System:
    """The chains q x' = m x + d with m in a finite set and |d| <= bound."""

    def __init__(
        self, name: str, q: int, numerators: tuple[int, ...], bound: int
    ) -> None:
        """Record the denominator, the numerators, the defect bound and their primes."""
        self.name = name
        self.q = q
        self.numerators = numerators
        self.bound = bound
        self.low = min(numerators)
        self.high = max(numerators)
        self.q_primes = prime_factors(q)
        self.p_primes = set().union(*(prime_factors(m) for m in numerators))
        self.primes = self.q_primes | self.p_primes
        self.shift = max(Fraction(2), Fraction(bound, self.high - q))

    def outside(self, value: int) -> int:
        """Return the part of |value| prime to the primes of the system."""
        return split(value, self.primes)[1]

    def examine(
        self, xs: list[int], ms: list[int], ds: list[int], allowed: int
    ) -> list[bool]:
        """Return one flag for each entry of LABELS on one chain."""
        q, bound, low, high = self.q, self.bound, self.low, self.high
        length = len(ds)
        x, y = xs[0], xs[-1]
        flags = [True] * len(LABELS)
        products = [1]
        for m in ms:
            products.append(products[-1] * m)
        top = products[length]
        terms = [ds[i] * q**i * (top // products[i + 1]) for i in range(length)]
        flags[0] = q**length * y == top * x + sum(terms)
        # h = bound / (low - q), cleared of its denominator
        flags[1] = (
            sum(abs(term) for term in terms) * (low - q) <= top * bound
            and q**length * y * (low - q) <= top * (x * (low - q) + bound)
            and top <= high**length
        )
        if length:
            flags[2] = xs[-1] + self.shift <= Fraction(high, q) * (xs[-2] + self.shift)
        if x * (low - q) <= bound:
            first = next((i for i in range(length) if ds[i]), None)
            if first is None:
                flags[3] = x % q**length == 0
            else:
                flags[3] = (
                    x % q**first == 0
                    and q**first * (low - q) <= bound
                    and xs[first] * (low - q) * q**first <= bound * high**first
                    and q * xs[first + 1] <= high * xs[first] + bound
                )
            return flags
        head, foot = top * x, -(q**length) * y
        defects = [(i, terms[i]) for i in range(length) if ds[i]]
        places = range(len(defects))
        vanishing = []
        for size in range(len(defects) + 1):
            for chosen in combinations(places, size):
                total = sum(defects[j][1] for j in chosen)
                flags[4] &= head + total != 0 and foot + total != 0
                if total == 0:
                    vanishing.append(chosen)
        deleted = max(vanishing, key=len)
        kept = [defects[j] for j in places if j not in deleted]
        tuple_ = [head, foot] + [term for _, term in kept]
        flags[5] = sum(tuple_) == 0 and 2 <= len(tuple_) <= allowed + 2
        for size in range(1, len(tuple_)):
            for chosen in combinations(range(len(tuple_)), size):
                flags[5] &= sum(tuple_[j] for j in chosen) != 0
        common = math.gcd(*tuple_)
        reduced = [value // common for value in tuple_]
        common_q, rest = split(common, self.q_primes)
        common_p, common_out = split(rest, self.p_primes)
        x_on, x_out = split(x, self.primes)
        y_on, y_out = split(y, self.primes)
        flags[6] = (
            math.gcd(*reduced) == 1
            and x_on % common_q == 0
            and y_on % common_p == 0
            and x_out % common_out == 0
            and y_out % common_out == 0
        )
        ends = common * self.outside(reduced[0]) * self.outside(reduced[1])
        flags[7] = (
            ends * common_out == common_q * common_p * x_out * y_out
            and (x * y) % ends == 0
        )
        defect_product = 1
        outside_product = self.outside(reduced[0]) * self.outside(reduced[1])
        for (i, _), value in zip(kept, reduced[2:], strict=True):
            part = self.outside(value)
            flags[8] &= (
                part * common_out == self.outside(ds[i]) and abs(ds[i]) % part == 0
            )
            defect_product *= abs(ds[i])
            outside_product *= part
        flags[8] &= (
            (x * y * defect_product) % (common * outside_product) == 0
            and common * outside_product <= x * y * bound**allowed
            and max(abs(value) for value in reduced) * common >= q**length * y
        )
        tail = 0
        while tail < length and ds[length - 1 - tail] == 0:
            tail += 1
        free = top // products[length - tail]
        flags[9] = common % free == 0 and y % free == 0
        return flags

    def walk(
        self, start: int, allowed: int, counts: list[int], flags: list[bool]
    ) -> None:
        """Examine every chain from one start with at most the allowed defects."""
        q, bound = self.q, self.bound
        stack = [([start], [], [], 0)]
        while stack:
            xs, ms, ds, paid = stack.pop()
            counts[paid] += 1
            for place, flag in enumerate(self.examine(xs, ms, ds, allowed)):
                flags[place] &= flag
            x = xs[-1]
            if x % q == 0:
                stack.extend(
                    ([*xs, m * x // q], [*ms, m], [*ds, 0], paid)
                    for m in self.numerators
                )
            if paid == allowed:
                continue
            for m in self.numerators:
                lowest = max(1, -((bound - m * x) // q))
                for after in range(lowest, (m * x + bound) // q + 1):
                    defect = q * after - m * x
                    if defect:
                        stack.append(([*xs, after], [*ms, m], [*ds, defect], paid + 1))


def check_chains(checker: Checker, quick: bool) -> None:
    """Checks 1 and 2: the algebra of section 2 on every chain of a range."""
    allowed, largest = (2, 32) if quick else (3, 96)
    jobs = []
    for p, q in RATIOS:
        starts = [*range(1, largest + 1), q**7, 3 * q**6, 5 * q**9, q**12 + q**5]
        jobs.append((System(f'{p}/{q}', q, (p,), p + q), allowed, largest, starts))
    q, numerators, bound = GAME
    jobs.append(
        (System('9,27,81/8', q, numerators, bound), allowed - 1, 0, GAME_STARTS)
    )
    for system, defects, largest_start, starts in jobs:
        counts = [0] * (defects + 1)
        flags = [True] * len(LABELS)
        for start in starts:
            system.walk(start, defects, counts, flags)
        print(f'  {system.name}, at most {defects} defects: chains {counts}')
        checker.check(
            f'{system.name}: the chains with 0, ..., {defects} non-zero defects number '
            f'{list(CHAINS[system.name, defects, largest_start])}',
            tuple(counts) == CHAINS[system.name, defects, largest_start],
        )
        for label, flag in zip(LABELS, flags, strict=True):
            checker.check(f'{system.name}, every chain: {label}', flag)
    # the chain 8, 13, 18 at 3/2
    head, foot = 9 * 8, -4 * 18
    first, second = (2 * 13 - 3 * 8) * 3, (2 * 18 - 3 * 13) * 2
    checker.check(
        'at 3/2 the chain 8, 13, 18 has the terms 72, -72, 6, -6: both end terms '
        'lie in a proper vanishing subsum',
        (head, foot, first, second) == (72, -72, 6, -6) and 8 > 5,
    )


def nearest(value: Fraction, up: bool) -> int:
    """Return a nearest integer, the larger one at a tie when up is set."""
    floor = value.numerator // value.denominator
    twice = 2 * (value - floor)
    if twice > 1 or (twice == 1 and up):
        return floor + 1
    return floor


def far_count(x: Fraction, p: int, q: int, epsilon: Fraction) -> int:
    """Return the number of j >= 0 with x (q/p)^j >= 1 at distance >= epsilon."""
    count = 0
    phase = x
    while phase >= 1:
        floor = phase.numerator // phase.denominator
        distance = min(phase - floor, floor + 1 - phase)
        count += distance >= epsilon
        phase = phase * q / p
    return count


def samples(p: int, q: int) -> list[Fraction]:
    """Return rational test points: integers, near-integers, ties, large values."""
    points = [Fraction(n) for n in range(3, 400)]
    points += [Fraction(10) ** k + Fraction(k, 7) for k in range(1, 60)]
    points += [Fraction(p, q) ** j * n for j in (5, 20, 60) for n in (1, 2, 7, 12)]
    points += [Fraction(p**j, 2) for j in (3, 11, 40) if p % 2]
    points += [Fraction(q**j, 2) + Fraction(1, 3) for j in (9, 33)]
    state = 12345
    for _ in range(300):
        state = (state * 6364136223846793005 + 1442695040888963407) % 2**64
        points.append(Fraction(3 + (state >> 20), 1 + (state >> 50)))
    return [point for point in points if point >= 3]


def check_nearest(checker: Checker) -> None:
    """Check 3: the chain of nearest integers of section 4."""
    for p, q in (*RATIOS, (5, 3)):
        epsilon = Fraction(1, 2 * (p + q))
        flags = [True] * 6
        tested = 0
        for x, up in product(samples(p, q), (False, True)):
            phases = []
            phase = x
            while phase >= 1:
                phases.append(phase)
                phase = phase * q / p
            integers = [nearest(value, up) for value in phases]
            errors = [value - n for value, n in zip(phases, integers, strict=True)]
            defects = [
                q * integers[j] - p * integers[j + 1] for j in range(len(phases) - 1)
            ]
            flags[0] &= all(
                defect == p * errors[j + 1] - q * errors[j]
                for j, defect in enumerate(defects)
            )
            flags[1] &= all(2 * abs(defect) <= p + q for defect in defects)
            flags[2] &= all(
                defect == 0
                for j, defect in enumerate(defects)
                if abs(errors[j]) < epsilon and abs(errors[j + 1]) < epsilon
            )
            flags[3] &= sum(1 for defect in defects if defect) <= 2 * far_count(
                x, p, q, epsilon
            )
            flags[4] &= min(integers) >= 1 and q * integers[-1] < p + q
            flags[5] &= 2 * x <= 2 * integers[0] + 1
            tested += 1
        labels = (
            'the defect is p U_(j+1) - q U_j',
            'the defect is at most (p + q)/2 in absolute value',
            'the defect is 0 between two phases within 1/(2(p + q)) of an integer',
            'at most twice the count of far phases are non-zero defects',
            'the integers are positive and the last is below p/q + 1',
            'x is at most n_0 + 1/2',
        )
        for label, flag in zip(labels, flags, strict=True):
            checker.check(
                f'{p}/{q}, {tested} chains of nearest integers: {label}', flag
            )


def check_least(checker: Checker, quick: bool) -> None:
    """Check 4: the least count on a full range of integers."""
    for (p, q), pinned in LEAST.items():
        if quick and (p, q) != (27, 8):
            continue
        least, first, number = None, 0, 0
        for x in range(2**17, 2**18):
            count = 0
            value, power = x, 1
            while value >= power:
                remainder = value % power
                count += 2 * (p + q) * min(remainder, power - remainder) >= power
                value *= q
                power *= p
            if least is None or count < least:
                least, first, number = count, x, 1
            elif count == least:
                number += 1
        checker.check(
            f'{p}/{q}: over 2^17 <= x < 2^18 the least count is {pinned[0]}, first at '
            f'{pinned[1]}, attained {pinned[2]} times',
            (least, first, number) == pinned,
        )


def transform(digits: tuple, weights: tuple, u: float) -> complex:
    """Return the characteristic function of one digit at u."""
    total = sum(weights)
    return (
        sum(
            w * cmath.exp(-2j * math.pi * u * d)
            for d, w in zip(digits, weights, strict=True)
        )
        / total
    )


def distance(value: float) -> float:
    """Return the distance to the nearest integer."""
    return abs(value - round(value))


def check_laws(checker: Checker) -> None:
    """Check 5: the digit laws of section 5."""
    exact = True
    for digits, _ in LAWS:
        step = math.gcd(*(d - digits[0] for d in digits))
        for bottom in range(1, 49):
            for above in range(bottom + 1):
                u = Fraction(above, bottom)
                agree = all(((d - digits[0]) * u).denominator == 1 for d in digits)
                exact &= agree == ((step * u).denominator == 1)
    checker.check(
        'seven laws, every u = a/b in [0, 1] with b <= 48: all support phases '
        'agree exactly when g u is an integer',
        exact,
    )
    factor = True
    series = True
    counted = True
    for digits, weights in LAWS:
        step = math.gcd(*(d - digits[0] for d in digits))
        grid = [k / 4096 for k in range(1, 4096)]
        rate = min(
            (1 - abs(transform(digits, weights, v / step)) ** 2) / distance(v) ** 2
            for v in grid
        )
        rate = 0.99 * rate / 2
        for k in range(1, 20000):
            u = k / 2711
            bound = math.exp(-rate * distance(step * u) ** 2)
            factor &= abs(transform(digits, weights, u)) <= bound + MARGIN
        for p, q in RATIOS:
            beta = p / q
            epsilon = Fraction(1, 2 * (p + q))
            for xi in (3.0, 17.25, 1000.5, 3.0**9, 5.0**7 + 0.3):
                value = 1.0 + 0j
                for j in range(200):
                    value *= transform(digits, weights, xi / beta**j)
                if len(digits) == 2 and xi < 20:
                    low, high = min(digits), max(digits)
                    weight = dict(zip(digits, weights, strict=True))
                    total = sum(weights)
                    direct = 0j
                    for word in product(digits, repeat=12):
                        point = sum(d / beta**j for j, d in enumerate(word))
                        mass = math.prod(weight[d] for d in word) / total**12
                        direct += mass * cmath.exp(-2j * math.pi * xi * point)
                    tail = (
                        2
                        * math.pi
                        * xi
                        * max(abs(low), abs(high))
                        * beta**-12
                        / (1 - 1 / beta)
                    )
                    partial = 1.0 + 0j
                    for j in range(12):
                        partial *= transform(digits, weights, xi / beta**j)
                    series &= (
                        abs(direct - partial) <= MARGIN
                        and abs(partial - value) <= tail + MARGIN
                    )
                far = far_count(Fraction(xi) * step, p, q, epsilon)
                counted &= (
                    abs(value) <= math.exp(-rate * float(epsilon) ** 2 * far) + MARGIN
                )
    checker.check(
        'in double precision: the factor bound (5.1) on a grid, for each law', factor
    )
    checker.check(
        'in double precision: the product of factors equals the sum over digit words',
        series,
    )
    checker.check(
        'in double precision: the transform is at most exp(-c eps^2 count) on samples',
        counted,
    )


def check_controls(checker: Checker) -> None:
    """Check 6: where the hypotheses are needed."""
    checker.check(
        'ratio 3: every phase of 3^h is an integer, so the count is 0, for h <= 200',
        all(
            far_count(Fraction(3**h), 3, 1, Fraction(1, 8)) == 0 for h in range(1, 201)
        ),
    )
    third = Fraction(1, 3)
    checker.check(
        'digits 0 and 3: the two phases agree at u = 1/3, and g u = 1',
        (3 * third).denominator == 1 and third.denominator != 1,
    )
    chain = [1] + [0] * 50
    checker.check(
        'at 3/2 the sequence 1, 0, 0, ... satisfies the recurrence with one non-zero '
        'defect, -3, and has any length',
        2 * chain[1] - 3 * chain[0] == -3
        and all(2 * chain[i + 1] == 3 * chain[i] for i in range(1, 50)),
    )
    free = True
    for p, q in RATIOS:
        x = q**40
        for _ in range(40):
            free &= x % q == 0
            x = p * x // q
        free &= x == p**40 and x % q != 0
    checker.check(
        'from q^40 the free chain has length exactly 40, for each ratio', free
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_chains(checker, args.quick)
    check_nearest(checker)
    check_least(checker, args.quick)
    check_laws(checker)
    check_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
