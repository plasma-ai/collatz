#!/usr/bin/env python3
"""Checks for the density criteria for a second cycle of the shortcut map.

T is the shortcut map. The page states that a second positive cycle exists
exactly when a positive share of the starts x of [2^h, 2^(h+1)) with
x = -1 (mod 2^r), r = floor(h^(1/3)), and x = 3 (mod 6) has not visited 1
after t = 5 (h + 1) steps and has 3^(K_t) < 2^(4h - 252), K_t the number of
odd steps. Everything here is exact.

Checks:

1. The pair kernel. For two orbits X, Y with odd counts a, b, the state is
   d = a - b and I = 3^max(-d,0) X - 3^max(d,0) Y, and q is the parity of
   X. On every pair (z, z + 1) with z < 2^12, through 12 steps, the state
   computed from the two orbits is the state given by the eight rows of
   the table; the same for the pairs (u, 3^r (u + 1) - 1) with r <= 4,
   started at (-r, -(3^r - 1)).
2. Fair digits. Over the 2^10 starts z modulo 2^10 the law of the state of
   (z, z + 1) after 10 steps is the law of the kernel with fair q from
   (0, -1), and the share of merged pairs is the same.
3. The prefix. T^r(2^r (u + 1) - 1) = 3^r (u + 1) - 1 after r odd steps,
   for r <= 12 and u < 500; the starts with x = 3 (mod 6) are those of one
   class of u modulo 3.
4. The constants. (60/61)^40 >= 1/2, so 8/(3 (1 - 2^(-1/40))) <= 488/3;
   488/3 < 256 ln 2; 1 + 3.4881 ln 3 < 4.85; and the exponents
   13.3/50 - 1/3 < -1/100, 2/9 - 1/3 = -1/9 and 1/100 - 1/9 < 0.
5. The branch product. For 1 <= x < 3000 and t <= 60:
   2^t T^t(x) prod (3 x_i) = 3^(K_t) x prod (3 x_i + 1) over the odd
   x_i with i < t.
6. A sample. For h = 64, 96, 128 and 1500 starts of the sample at each
   height (300 with --quick): none has tau_1 > t together with
   3^(K_t) < 2^(4h - 252); the number with tau_1 > t is printed.
7. A control with a cycle. For x -> (3x + 5)/2, the start 19 * 2^2044
   falls into the cycle through 19 and passes the same test at its
   height; the start 2^2048 of T does not.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

State = tuple[int, int]


def step(x: int, addend: int = 1) -> int:
    """Return the shortcut step of x for the map with the given addend."""
    return x // 2 if x % 2 == 0 else (3 * x + addend) // 2


def state(x: int, y: int, a: int, b: int) -> State:
    """Return the state of two ends with their odd counts."""
    d = a - b
    return d, 3 ** max(-d, 0) * x - 3 ** max(d, 0) * y


def table(current: State, q: int) -> State:
    """Return the next state by the eight rows of the kernel with c = 1."""
    d, i = current
    if i % 2 == 0:
        return (d, i // 2) if q == 0 else (d, (3 * i + 3 ** max(-d, 0) - 3 ** max(d, 0)) // 2)
    if d > 0:
        return (d + 1, (3 * i + 1) // 2) if q == 1 else (d - 1, (i - 3 ** (d - 1)) // 2)
    if d == 0:
        return (1, (3 * i + 1) // 2) if q == 1 else (-1, (3 * i - 1) // 2)
    return (d + 1, (i + 3 ** (-d - 1)) // 2) if q == 1 else (d - 1, (3 * i - 1) // 2)


def follow(x: int, y: int, b: int, steps: int) -> tuple[bool, State]:
    """Follow two orbits and say whether every state agrees with the table; return the last state."""
    a, good = 0, True
    current = state(x, y, a, b)
    for _ in range(steps):
        q = x % 2
        a, b = a + x % 2, b + y % 2
        x, y = step(x), step(y)
        current = table(current, q)
        good = good and current == state(x, y, a, b)
    return good, current


def check_kernel(checker: Checker) -> None:
    """Check the table on literal pairs and the fair law of the first digits."""
    adjacent = all(follow(z, z + 1, 0, 12)[0] for z in range(1, 2**12))
    checker.check('pairs (z, z + 1), z < 2^12, 12 steps: the state of the two orbits follows the table', adjacent)
    planted = True
    for r in range(1, 5):
        for u in range(1, 2**10):
            good, _ = follow(u, 3**r * (u + 1) - 1, r, 12)
            planted = planted and good and state(u, 3**r * (u + 1) - 1, 0, r) == (-r, -(3**r - 1))
    checker.check('pairs (u, 3^r (u + 1) - 1), r <= 4, from the state (-r, -(3^r - 1)): the same', planted)
    steps = 10
    law: dict[State, Fraction] = {(0, -1): Fraction(1)}
    for _ in range(steps):
        following: dict[State, Fraction] = {}
        for current, weight in law.items():
            for q in (0, 1):
                target = current if current == (0, 0) else table(current, q)
                following[target] = following.get(target, 0) + weight / 2
        law = following
    counted: dict[State, Fraction] = {}
    for z in range(2**steps, 2 ** (steps + 1)):
        last = follow(z, z + 1, 0, steps)[1]
        counted[last] = counted.get(last, 0) + Fraction(1, 2**steps)
    checker.check(f'the 2^{steps} starts modulo 2^{steps}: the law of the state after {steps} steps is the'
                  f' fair law of the kernel; merged share {law.get((0, 0), 0)}', law == counted)


def check_prefix(checker: Checker) -> None:
    """Check the all-odd prefix and the class modulo 3."""
    good, classes = True, True
    for r in range(1, 13):
        seen = set()
        for u in range(500):
            x = 2**r * (u + 1) - 1
            end, odd = x, 0
            for _ in range(r):
                odd += end % 2
                end = step(end)
            good = good and odd == r and end == 3**r * (u + 1) - 1
            if x % 6 == 3:
                seen.add(u % 3)
        classes = classes and len(seen) == 1
    checker.check('r <= 12, u < 500: T^r(2^r (u + 1) - 1) = 3^r (u + 1) - 1 after r odd steps', good)
    checker.check('the starts with x = 3 (mod 6) are those of one class of u modulo 3', classes)


def check_constants(checker: Checker) -> None:
    """Check the numerical constants by integer comparisons."""
    carry = 2 * 60**40 >= 61**40 and 2**768 * 10000**488 > 27183**488
    checker.check('(60/61)^40 >= 1/2 and e^488 < 2^768: the carry of a path with distinct states is'
                  ' below 256 ln 2', carry)
    clock = 271828**11037 > 3**10000 * 100000**11037 and 1 + Fraction(34881, 10000) * Fraction(11037, 10000) < Fraction(485, 100)
    checker.check('ln 3 < 1.1037 and 1 + 3.4881 * 1.1037 < 4.85', clock)
    exponents = (Fraction(133, 500) - Fraction(1, 3) < Fraction(-1, 100)
                 and Fraction(2, 9) - Fraction(1, 3) == Fraction(-1, 9) and Fraction(1, 100) - Fraction(1, 9) < 0)
    checker.check('13.3/50 - 1/3 < -1/100, 2/9 - 1/3 = -1/9 and 1/100 - 1/9 < 0', exponents)


def check_product(checker: Checker) -> None:
    """Check the branch product along literal orbits."""
    good = True
    for x in range(1, 3000):
        end, left, right, odd = x, 1, 1, 0
        for t in range(1, 61):
            if end % 2:
                left, right, odd = left * 3 * end, right * (3 * end + 1), odd + 1
            end = step(end)
            good = good and 2**t * end * left == 3**odd * x * right
    checker.check('x < 3000, t <= 60: 2^t T^t(x) / (3^(K_t) x) is the product of 1 + 1/(3 x_i) over the odd'
                  ' x_i', good)


def stopped(x: int, height: int, addend: int = 1, home: int = 1) -> tuple[bool, bool]:
    """Return (not home after t steps, flagged) for a start of the given height."""
    clock = 5 * (height + 1)
    odd, visited = 0, x == home
    for _ in range(clock):
        odd += x % 2
        x = step(x, addend)
        visited = visited or x == home
    return not visited, not visited and 3**odd < 2 ** (4 * height - 252)


def check_sample(checker: Checker, size: int) -> None:
    """Check that no sampled start of the ordinary map is flagged."""
    generator = random.Random(526)
    for height in (64, 96, 128):
        r = round(height ** (1 / 3))
        while r**3 > height:
            r -= 1
        while (r + 1) ** 3 <= height:
            r += 1
        late, flagged, drawn = 0, 0, 0
        while drawn < size:
            u = generator.randrange(2 ** (height - r), 2 ** (height - r + 1))
            x = 2**r * (u + 1) - 1
            if x % 6 != 3 or not 2**height <= x < 2 ** (height + 1):
                continue
            drawn += 1
            away, flag = stopped(x, height)
            late, flagged = late + away, flagged + flag
        checker.check(f'h = {height}, r = {r}: {size} starts of the sample, {late} not at 1 after 5 (h + 1)'
                      ' steps, none flagged', flagged == 0)


def check_control(checker: Checker) -> None:
    """Check that a start on a cycle of a neighbouring map passes the test."""
    start = 19 * 2**2044
    height = start.bit_length() - 1
    orbit, x = [], 19
    for _ in range(5):
        orbit.append(x)
        x = step(x, 5)
    away, flag = stopped(start, height, addend=5, home=5)
    plain = stopped(2**2048, 2048)
    checker.check('x -> (3x + 5)/2 has the cycle 19, 31, 49, 76, 38; the start 19 * 2^2044 passes the test'
                  ' at its height 2048', x == 19 and orbit == [19, 31, 49, 76, 38] and away and flag)
    checker.check('the start 2^2048 of T reaches 1 and does not pass', plain == (False, False))


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_kernel(checker)
    check_prefix(checker)
    check_constants(checker)
    check_product(checker)
    check_sample(checker, 300 if args.quick else 1500)
    check_control(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
