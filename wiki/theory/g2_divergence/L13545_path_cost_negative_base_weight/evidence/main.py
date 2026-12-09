#!/usr/bin/env python3
"""Checks for L13545 (the cost of a path and the digits in base -3/2).

A path is a sequence of positive integers x_0 = 1, ..., x_J with
2 x_i = 3 x_(i-1) + a_i and |a_i| <= 2; its cost is the number of non-zero
a_i, and d(m) is the least cost of a path that ends at m. The division is
G(v) = -floor(2v/3) with digit delta(v) = 2v - 3 floor(2v/3), so that
2v = sum_j delta(G^j v) (-3/2)^j, and w(m) is the number of non-zero digits.
U(m, H) counts the places at which some square (m + h)^2, 0 <= h < H, has a
non-zero digit. Integers and rationals are exact; logarithms in base 3/2 are certified in
256-bit python-flint ball arithmetic (arb).

Checks:

1. The division: the expansion, the strict decrease of |G(v)| for |v| >= 3,
   and uniqueness on every digit string of length at most 9.
2. The roundoff -4/5 < G^j(e) - (-2/3)^j e < 6/5 and the two bounds on the
   time tau(e) to reach 0.
3. Carries: for polynomials with coefficients of modulus at most 2 the
   carries stay in [-2, 2] and at most 5 s digits are non-zero; for families
   the number of occupied places is at most the sum of 7 + log_(3/2)(1 + B_n)
   over the input places; and the carries of a polynomial whose value is 2u
   give the digits of u.
4. Theorem 3.1 for every m up to the limit, with d(m) from a search over all
   paths: d(m) + 1 <= w(m) <= 5 (d(m) + 1); the digits of m read upward are a
   path of cost w(m) - 1; a least path, written as a polynomial, carries to
   the digits of m; and the two size bounds (3.2) on least paths.
5. Theorem 4.1: w(m m') <= 34 (d(m) + 1)(d(m') + 1) on a grid, and the
   polynomial -(1 + Z) K K' carries to the digits of m m'.
6. Theorem 5.1: U(m, H) is at most the stated bound on a grid of roots and
   H in {1, 2, 3, 8, 30, 100}, and the family -(1 + Z)(K + 2h)^2 carries to
   the digits of the squares.
7. Theorem 5.2: wherever two neighbouring places are unoccupied, the row
   G^j((m + h)^2) is affine in h with values and slope divisible by 9 and
   (2/3)^j l^2 < 2; and U(m, H) >= floor(N/2) + 1.
8. The scalar steps: e^(2/5) < 3/2, (3/2)^2 > 11/5, and the three
   inequalities used in the proof of Theorem 6.3.
9. The nearest-integer division in base 3/2: the carry 1 reproduces itself,
   and the first L digits of 3^L + 1 are all -1.
10. One shell of the census of the least U(m, b(m)) (full run only): over
   the 19-bit roots the least value is 49, first at 276691, and over those
   divisible by 6^5 it is 54, first at 279936.
"""

from __future__ import annotations

import itertools
import math
import random
import sys
from collections import deque
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ALPHA = Fraction(-3, 2)
Q = Fraction(2, 3)

ctx.prec = 256
LN_RHO = (arb(3) / 2).log()


def step(v: int) -> tuple[int, int]:
    """Return the digit of v and the next state of the division."""
    floor = (2 * v) // 3
    return 2 * v - 3 * floor, -floor


def digits(v: int) -> list[int]:
    """Return the digits of v, from the lowest place, down to the last non-zero state."""
    out = []
    while v != 0:
        digit, v = step(v)
        out.append(digit)
    return out


def weight(v: int) -> int:
    """Return the number of non-zero digits of v."""
    return sum(1 for digit in digits(v) if digit)


def lifetime(e: int) -> int:
    """Return the number of steps of the division that take e to 0."""
    return len(digits(e))


def carry_digits(coefficients: list[int]) -> tuple[list[int], list[int]]:
    """Return the digits and the carries of an integer polynomial at -3/2."""
    out, carries, e, n = [], [], 0, 0
    while n < len(coefficients) or e != 0:
        carries.append(e)
        total = 2 * e + (coefficients[n] if n < len(coefficients) else 0)
        quotient = total // 3
        out.append(total - 3 * quotient)
        e = -quotient
        n += 1
    return out, carries


def trimmed(values: list[int]) -> list[int]:
    """Return the list without its trailing zeros."""
    end = len(values)
    while end and values[end - 1] == 0:
        end -= 1
    return values[:end]


def multiply(left: list[int], right: list[int]) -> list[int]:
    """Return the product of two polynomials given by their coefficients."""
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                out[i + j] += a * b
    return out


def path_polynomial(steps: list[int]) -> list[int]:
    """Return K with K(-3/2) = 2 x_J for the path with the given a_1, ..., a_J."""
    length = len(steps)
    coefficients = [0] * (length + 1)
    coefficients[length] = 2 * (-1) ** length
    for i, a in enumerate(steps, start=1):
        coefficients[length - i] = a * (-1) ** (length - i)
    return coefficients


def least_costs(limit: int) -> tuple[list[int], list[tuple[int, int]]]:
    """Return d(m) for m <= limit and, for each m, the last state and step of a least path."""
    infinity = 10**9
    best = [infinity] * (limit + 1)
    parent = [(0, 0)] * (limit + 1)
    best[1] = 0
    queue = deque([1])
    while queue:
        x = queue.popleft()
        for a in (0, 2, -2) if x % 2 == 0 else (1, -1):
            y = (3 * x + a) // 2
            if not 1 <= y <= limit:
                continue
            cost = best[x] + (a != 0)
            if cost < best[y]:
                best[y] = cost
                parent[y] = (x, a)
                if a == 0:
                    queue.appendleft(y)
                else:
                    queue.append(y)
    return best, parent


def least_path(m: int, parent: list[tuple[int, int]]) -> list[int]:
    """Return the steps a_1, ..., a_J of a least path to m."""
    steps = []
    while m != 1:
        m, a = parent[m]
        steps.append(a)
    return steps[::-1]


def log_rho(x: int) -> arb:
    """Return the certified 256-bit arb logarithm of x in base 3/2."""
    return arb(x).log() / LN_RHO


def occupied(m: int, count: int) -> set[int]:
    """Return the places at which some square (m + h)^2, h < count, has a non-zero digit."""
    places = set()
    for h in range(count):
        places.update(i for i, digit in enumerate(digits((m + h) ** 2)) if digit)
    return places


def check_division(checker: Checker) -> None:
    """Check the expansion, the decrease and the uniqueness of Lemma 1.1."""
    expansion = all(
        sum(d * ALPHA**j for j, d in enumerate(digits(v))) == 2 * v
        for v in range(-3000, 3001)
    )
    decrease = all(abs(step(v)[1]) < abs(v) for v in range(-3000, 3001) if abs(v) >= 3)
    small = [lifetime(v) for v in (0, 1, -1, 2, -2)] == [0, 1, 2, 3, 4]
    checker.check(
        '2v = sum of delta(G^j v) (-3/2)^j for |v| <= 3000; |G(v)| < |v| for |v| >= 3; and the'
        ' states 1, -1, 2, -2 reach 0 in 1, 2, 3, 4 steps',
        expansion and decrease and small,
    )
    unique, hits = True, 0
    for length in range(1, 10):
        for word in itertools.product((0, 1, 2), repeat=length):
            value = sum(d * ALPHA**j for j, d in enumerate(word))
            if value.denominator == 1 and value.numerator % 2 == 0:
                hits += 1
                unique = unique and trimmed(list(word)) == digits(value.numerator // 2)
    checker.check(
        f'uniqueness: each of the {hits} digit strings of length at most 9 whose value is twice an'
        ' integer is the expansion of that integer',
        unique and hits > 100,
    )


def check_roundoff(checker: Checker) -> None:
    """Check Lemma 1.2 and Lemma 1.3."""
    inside = True
    for e in range(-400, 401):
        state = e
        for j in range(26):
            error = state - (-Q) ** j * e
            inside = inside and Fraction(-4, 5) < error < Fraction(6, 5)
            state = step(state)[1]
    checker.check(
        'roundoff: -4/5 < G^j(e) - (-2/3)^j e < 6/5 for |e| <= 400 and j <= 25', inside
    )
    lower, upper = True, True
    for e in range(-20000, 20001):
        tau = lifetime(e)
        size = 1 + abs(e)
        lower = lower and 11 * 3**tau > 5 * size * 2**tau
        j = 0
        while 3**j < size * 2**j:
            j += 1
        upper = upper and tau <= j + 3
    checker.check(
        'the time to die: (3/2)^tau(e) > (5/11)(1 + |e|) and tau(e) <= ceil(log_(3/2)(1 + |e|)) + 3'
        ' for |e| <= 20000',
        lower and upper,
    )


def check_carries(checker: Checker) -> None:
    """Check Lemmas 2.1 to 2.3 on random polynomials and families."""
    rng = random.Random(13545)
    bounded, sparse = True, True
    for _ in range(3000):
        degree = rng.randrange(1, 60)
        coefficients = [
            rng.choice((-2, -1, 1, 2)) if rng.random() < 0.3 else 0
            for _ in range(degree)
        ]
        out, carries = carry_digits(coefficients)
        support = sum(1 for c in coefficients if c)
        bounded = bounded and all(abs(e) <= 2 for e in carries)
        sparse = sparse and sum(1 for d in out if d) <= 5 * support
    checker.check(
        'height 2: on 3000 random polynomials every carry lies in [-2, 2] and at most 5 s digits'
        ' are non-zero',
        bounded and sparse,
    )
    family_ok, value_ok, fullest = True, True, 0.0
    for _ in range(600):
        degree = rng.randrange(1, 40)
        size = rng.randrange(1, 6)
        height = rng.choice((1, 3, 50, 10**6))
        family = [
            [
                rng.randrange(-height, height + 1) if rng.random() < 0.4 else 0
                for _ in range(degree)
            ]
            for _ in range(size)
        ]
        places = set()
        for member in family:
            out, _ = carry_digits(member)
            places.update(i for i, d in enumerate(out) if d)
            value = sum(c * ALPHA**n for n, c in enumerate(member))
            value_ok = value_ok and value == sum(
                d * ALPHA**n for n, d in enumerate(out)
            )
        bound = arb(0)
        for n in range(degree):
            biggest = max(abs(member[n]) for member in family)
            if biggest:
                bound += 7 + log_rho(1 + biggest)
        family_ok = family_ok and bool(arb(len(places)) <= bound)
        if bool(bound > 0):
            fullest = max(fullest, len(places) / float(bound.mid()))
    checker.check(
        f'families (largest count/bound {fullest:.3f}): on 600 random families the carries keep the value, and the number of occupied'
        ' places is at most the sum of 7 + log_(3/2)(1 + B_n) over the input places',
        family_ok and value_ok,
    )


def check_cost_and_weight(
    checker: Checker, limit: int
) -> tuple[list[int], list[tuple[int, int]]]:
    """Check Theorem 3.1, the path read from the digits, and the bounds (3.2)."""
    best, parent = least_costs(limit)
    reached = all(cost < 10**9 for cost in best[1:])
    both, largest, where = True, Fraction(0), 1
    for m in range(1, limit + 1):
        d, w = best[m], weight(m)
        both = both and d + 1 <= w <= 5 * (d + 1)
        ratio = Fraction(w, d + 1)
        if ratio > largest:
            largest, where = ratio, m
    checker.check(
        f'Theorem 3.1: d(m) + 1 <= w(m) <= 5 (d(m) + 1) for every m <= {limit}; the largest'
        f' w(m)/(d(m) + 1) is {largest} at m = {where}',
        reached and both,
    )
    upward, carried, sizes = True, True, True
    for m in itertools.chain(range(1, 3001), range(limit - 3000, limit + 1)):
        states = [m]
        while states[-1] != 0:
            states.append(step(states[-1])[1])
        chain = [abs(v) for v in states[:-1]][::-1]
        steps = [2 * chain[i] - 3 * chain[i - 1] for i in range(1, len(chain))]
        upward = (
            upward
            and chain[0] == 1
            and all(abs(a) <= 2 for a in steps)
            and sum(1 for a in steps if a) == weight(m) - 1
        )
        least = least_path(m, parent)
        out, _ = carry_digits(path_polynomial(least))
        carried = (
            carried
            and trimmed(out) == digits(m)
            and sum(1 for a in least if a) == best[m]
        )
        length, cost = len(least), best[m]
        sizes = (
            sizes
            and 3**length <= m * 2 ** (length + cost)
            and (m + 2) * 2**length <= 3 * 3**length
        )
    checker.check(
        'on 6001 integers: the digits read upward are a path of cost w(m) - 1; a least path, as the'
        ' polynomial K, carries to the digits of m; and (3/2)^J 2^(-k) <= m, m + 2 <= 3 (3/2)^J',
        upward and carried and sizes,
    )
    return best, parent


def check_products(
    checker: Checker, best: list[int], parent: list[tuple[int, int]]
) -> None:
    """Check Theorem 4.1 on a grid of pairs."""
    top = math.isqrt(len(best) - 1)
    bound_ok, carried, largest = True, True, Fraction(0)
    for m in range(1, top + 1, 7):
        for n in range(m, top + 1, 11):
            w = weight(m * n)
            scale = (best[m] + 1) * (best[n] + 1)
            bound_ok = bound_ok and w <= 34 * scale
            largest = max(largest, Fraction(w, scale))
    for m, n in ((5, 7), (27, 64), (97, 101), (255, 257), (341, 427)):
        product = multiply(
            [-1, -1],
            multiply(
                path_polynomial(least_path(m, parent)),
                path_polynomial(least_path(n, parent)),
            ),
        )
        out, _ = carry_digits(product)
        carried = carried and trimmed(out) == digits(m * n)
    checker.check(
        f"Theorem 4.1: w(m m') <= 34 (d(m) + 1)(d(m') + 1) for m, m' <= {top} on a grid (largest"
        f" ratio {float(largest):.3f}), and -(1 + Z) K K' carries to the digits of m m'",
        bound_ok and carried,
    )


def check_squares(
    checker: Checker, best: list[int], parent: list[tuple[int, int]]
) -> None:
    """Check Theorem 5.1 on a grid and the family of polynomials on a few roots."""
    top = math.isqrt(len(best) - 1)
    bound_ok, largest = True, 0.0
    for m in range(1, top + 1, 5):
        k = best[m]
        for count in (1, 2, 3, 8, 30, 100):
            bound = (
                34 * (k + 1) ** 2
                + (k + 1) * (14 + 2 * log_rho(16 * count))
                + 14
                + 2 * log_rho(4 * count**2)
            )
            size = len(occupied(m, count))
            bound_ok = bound_ok and bool(arb(size) <= bound)
            largest = max(largest, size / float(bound.mid()))
    carried = True
    for m in (5, 64, 97, 255, 341):
        base = path_polynomial(least_path(m, parent))
        for h in range(6):
            shifted = base[:]
            shifted[0] += 2 * h
            out, _ = carry_digits(multiply([-1, -1], multiply(shifted, shifted)))
            carried = carried and trimmed(out) == digits((m + h) ** 2)
    checker.check(
        f'Theorem 5.1: U(m, H) is at most the bound for m <= {top} on a grid and H in'
        f' {{1, 2, 3, 8, 30, 100}} (largest U/bound {largest:.3f}), and -(1 + Z)(K + 2h)^2 carries to'
        ' the digits of (m + h)^2',
        bound_ok and carried,
    )


def check_empty_columns(checker: Checker) -> None:
    """Check Theorem 5.2 on roots with long runs of unoccupied places."""
    roots = [
        3**40,
        3**64,
        2**20 * 3**30,
        6**25,
        3**40 + 1,
        10**12 + 7,
        2**50,
        123456789,
        7 * 3**33,
    ]
    affine, count_ok, pairs = True, True, 0
    for m in roots:
        for count in (3, 9, 30, 100):
            ell = (count - 1) // 2
            rows = [(m + h) ** 2 for h in range(count)]
            places = occupied(m, count)
            for j in range(max(places) + 1):
                if j not in places and j + 1 not in places:
                    pairs += 1
                    slope = rows[1] - rows[0]
                    affine = (
                        affine
                        and all(
                            row == rows[0] + slope * h for h, row in enumerate(rows)
                        )
                        and rows[0] % 9 == 0
                        and slope % 9 == 0
                        and 2**j * ell**2 < 2 * 3**j
                    )
                rows = [step(row)[1] for row in rows]
            if ell * ell >= 2:
                order = 0
                while 2 * 3 ** (order + 1) <= ell * ell * 2 ** (order + 1):
                    order += 1
                count_ok = count_ok and len(places) >= order // 2 + 1
    checker.check(
        f'Theorem 5.2: at each of the {pairs} pairs of neighbouring unoccupied places found on 9'
        ' roots, the row is affine in h with values and slope divisible by 9 and (2/3)^j l^2 < 2;'
        ' and U(m, H) >= floor(N/2) + 1',
        affine and count_ok and pairs > 50,
    )


def check_scalars(checker: Checker) -> None:
    """Check the scalar inequalities of sections 4 to 6."""
    exponential = sum(
        Fraction(2, 5) ** i / math.factorial(i) for i in range(12)
    ) + Fraction(1, 10**9)
    constants = exponential < Fraction(3, 2) and Fraction(9, 4) > Fraction(11, 5)
    # (100/6) sqrt(J) - 1/2 >= sqrt(J + 3) + 1 is 100 sqrt(J) - 9 >= 6 sqrt(J + 3); squared twice it reads
    # (9964 J - 27)^2 >= 1800^2 J, both sides being positive for J >= 1.
    roots = all((9964 * j - 27) ** 2 >= 1800**2 * j for j in range(1, 20001))
    # (J/2) log2(3/2) - sqrt(J)/100 >= J/4 follows from log2(3/2) > 0.58 and 0.04 J >= sqrt(J)/100.
    halves = 3**100 > 2**158 and all(16 * j * j >= j for j in range(1, 20001))
    square = all(
        34 * x * x + 14 * x + 2 * x * lam + 14 + 4 * lam <= 34 * (x + lam) ** 2
        for x in range(1, 200)
        for lam in range(6, 200)
    )
    checker.check(
        'scalars: e^(2/5) < 3/2 and (3/2)^2 > 11/5; (100/6) sqrt(J) - 1/2 >= sqrt(J + 3) + 1 and'
        ' (J/2) log2(3/2) - sqrt(J)/100 >= J/4 for 1 <= J <= 20000; 34 X^2 + 14 X + 2 X L + 14 + 4 L'
        ' <= 34 (X + L)^2 for integers 1 <= X < 200, 6 <= L < 200',
        constants and roots and halves and square,
    )


def check_nearest_division(checker: Checker) -> None:
    """Check the remark on the division by the nearest integer in base 3/2."""
    carries, out, e = [], [], 0
    for c in (-1, 2) + (0,) * 30:
        carries.append(e)
        total = 2 * e + c
        digit = (total + 1) % 3 - 1
        out.append(digit)
        e = (total - digit) // 3
    repeats = carries == [0, 0] + [1] * 30 and out == [-1] * 32
    powers = True
    for length in range(2, 41):
        v, found = 3**length + 1, []
        for _ in range(length):
            digit = (2 * v + 1) % 3 - 1
            found.append(digit)
            v = (2 * v - digit) // 3
        nearest = [
            (2 * (3**length + 1) * 2**j + 3**j) // (2 * 3**j) for j in range(length + 1)
        ]
        along = [2 * nearest[j] - 3 * nearest[j + 1] for j in range(length)]
        powers = (
            powers and found == [-1] * length and along == [-1, 2] + [0] * (length - 2)
        )
    checker.check(
        'nearest-integer division in base 3/2: the polynomial -1 + 2Z has carries 0, 0, 1, 1, ...'
        ' and digits all -1; the first L digits of 3^L + 1 are all -1 while the nearest integers'
        ' to (3^L + 1)(2/3)^j give -1, 2, 0, ..., 0, for 2 <= L <= 40',
        repeats and powers,
    )


def check_shell(checker: Checker) -> None:
    """Recompute the least U(m, b) over the 19-bit roots, all and those divisible by 6^5."""
    bits = 19
    low, high = 2 ** (bits - 1), 2**bits
    masks = []
    for m in range(low, high + bits):
        mask, v, place = 0, m * m, 0
        while v != 0:
            digit, v = step(v)
            if digit:
                mask |= 1 << place
            place += 1
        masks.append(mask)
    least, first, least_six, first_six = 10**9, 0, 10**9, 0
    for index in range(high - low):
        union = 0
        for mask in masks[index : index + bits]:
            union |= mask
        size = union.bit_count()
        m = low + index
        if size < least:
            least, first = size, m
        if m % 6**5 == 0 and size < least_six:
            least_six, first_six = size, m
    checker.check(
        f'the 19-bit shell: the least U(m, 19) is {least}, first at {first}; over the roots divisible'
        f' by 6^5 it is {least_six}, first at {first_six}',
        (least, first, least_six, first_six) == (49, 276691, 54, 279936),
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_division(checker)
    check_roundoff(checker)
    check_carries(checker)
    best, parent = check_cost_and_weight(checker, 20000 if args.quick else 200000)
    check_products(checker, best, parent)
    check_squares(checker, best, parent)
    check_empty_columns(checker)
    check_scalars(checker)
    check_nearest_division(checker)
    if not args.quick:
        check_shell(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
