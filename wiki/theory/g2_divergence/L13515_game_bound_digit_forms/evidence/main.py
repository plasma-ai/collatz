#!/usr/bin/env python3
"""Exact checks for L13515 (forms of the bounds for the paid-move game).

In the game of L13506 a state is a positive integer, a free move takes x to
27x/8 when 8 divides x, and a paid move takes x to a positive y with
|8y - 3^b x| <= 44 for some b in {2, 3, 4}. R_k is the set of states
reached from 1 with at most k paid moves, and K(u) is the least k with u
in R_k. rho = 8/27, and S_b(z) is the integer nearest to 8z/3^b.

Checks (section numbers are those of the proof page):

1. Section 3. R_0, ..., R_4 are built from the definition, which gives
   K(u) for every u in R_4. For each such u: B(u) <= 7 K(u) and
   K(u) <= B(u) + 2. For every n up to 300000: |B(n+1) - B(n)| <= 1.
2. Section 2, from a path to a sum. For sampled walks of the game from 1:
   the sum built from the walk is a representation; each of its prefixes
   has the value 8 * 3^(H - s_i) rho^i x_i; its cost is at most 2k + 1;
   and its valuation is 3 (N + 1) + v_2(x_N).
3. Section 2, from a sum to a path. For the same sums: the integers X_i
   exist for i up to floor(v/3), 3^(H_(i-1)) divides X_i, and the
   quotients Y_i satisfy 8 Y_(i+1) = 3^b Y_i + a with b in {2, 3, 4}.
4. Section 4. For every m up to 20000: m is reached by reversing its
   division, with one paid move for each non-zero digit, and
   m <= (13/19)((27/8)^L(m) - 1). For every u in R_k, k <= 3:
   D(3^k u) <= 8 (k + 1)^2.
5. Section 5. For every m up to 5000 the polynomial of its digits has the
   value 8^L m / 27^(L-1) at rho. The maxima V(1), ..., V(8) of
   3 L(m) + v_2(m) over D(m) <= k are pinned. The polynomial
   8 - 27 X + X^N has valuation 3N at rho for 2 <= N <= 60.
6. Section 8, the example on relative error: the stated coefficients give
   positive prefixes, a gap of 3, valuation at least 21 and the stated
   ratio, which exceeds 396/729.

What the run cannot show: the bounds, which are open, and the
equivalences as wholes, which are proofs. The run tests the constructions
and inequalities the proofs use, on data. Sections 6 and 7 are not
exercised. All arithmetic is exact, in integers and rationals. The program
reads no input and writes no file. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13515_game_bound_digit_forms/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from functools import cache
from itertools import pairwise

from tools import Checker, evidence_parser

NUMERATORS = (9, 27, 81)
WINDOW = 44
RHO = Fraction(8, 27)
# V(1), ..., V(8): the largest 3 L(m) + v_2(m) over m with D(m) <= k
MAXIMA = (3, 8, 13, 17, 22, 31, 35, 41)


class Stream:
    """A fixed pseudo-random sequence."""

    def __init__(self, seed: int) -> None:
        """Start the sequence at a seed."""
        self.state = seed

    def below(self, bound: int) -> int:
        """Return the next value, reduced modulo a bound."""
        self.state = (self.state * 6364136223846793005 + 1442695040888963407) % 2**64
        return (self.state >> 33) % bound


def nearest(z: int, b: int) -> int:
    """Return S_b(z), the integer nearest to 8z/3^b."""
    return (8 * z + (3**b - 1) // 2) // 3**b


def valuation(value: int | Fraction) -> int:
    """Return the 2-adic valuation of a non-zero rational of odd denominator."""
    numerator = Fraction(value).numerator
    return (numerator & -numerator).bit_length() - 1


@cache
def cost(n: int) -> int:
    """Return B(n)."""
    if n <= 100:
        return 0
    return min(
        1 + cost(nearest(n, 2)),
        (n % 27 != 0) + cost(nearest(n, 3)),
        1 + cost(nearest(n, 4)),
    )


def successors(x: int) -> set[int]:
    """Return the paid successors of a state."""
    found = set()
    for m in NUMERATORS:
        lowest = max(1, -((WINDOW - m * x) // 8))
        found.update(range(lowest, (m * x + WINDOW) // 8 + 1))
    return found


def reachable(levels: int) -> list[set[int]]:
    """Return R_0, ..., R_levels, built from the definition."""
    sets = [{1}]
    for _ in range(levels):
        current = set(sets[-1])
        stack = [y for x in sets[-1] for y in successors(x)]
        while stack:
            x = stack.pop()
            if x in current:
                continue
            current.add(x)
            if x % 8 == 0:
                stack.append(27 * x // 8)
        sets.append(current)
    return sets


def division(m: int) -> list[int]:
    """Return the digits 8 q_j - 27 q_(j+1) of the division of m, to the first zero."""
    digits = []
    while m:
        after = nearest(m, 3)
        digits.append(8 * m - 27 * after)
        m = after
    return digits


def check_recursion(checker: Checker, sets: list[set[int]], quick: bool) -> None:
    """Check 1: the two inequalities of section 3 and the Lipschitz property."""
    level = {}
    for k, states in enumerate(sets):
        for u in states:
            level.setdefault(u, k)
    checker.check(
        f'for each of the {len(level)} states u of R_{len(sets) - 1}: B(u) <= 7 K(u) and '
        f'K(u) <= B(u) + 2',
        all(cost(u) <= 7 * k <= 7 * (cost(u) + 2) for u, k in level.items()),
    )
    top = 60000 if quick else 300000
    checker.check(
        f'|B(n+1) - B(n)| <= 1 for every n up to {top}',
        all(abs(cost(n + 1) - cost(n)) <= 1 for n in range(top)),
    )


def walks(count: int) -> list[tuple[list[int], list[int], list[int]]]:
    """Return sampled walks from 1 as (states, exponents b_i, defects d_i)."""
    stream = Stream(20261130)
    found = []
    for _ in range(count):
        states, exponents, defects = [1], [], []
        for _ in range(4 + stream.below(40)):
            x = states[-1]
            if x % 8 == 0 and stream.below(3):
                states.append(27 * x // 8)
                exponents.append(3)
                defects.append(0)
                continue
            b = 2 + stream.below(3)
            lowest = max(1, (3**b * x - WINDOW + 7) // 8)
            highest = (3**b * x + WINDOW) // 8
            y = lowest + stream.below(highest - lowest + 1)
            states.append(y)
            exponents.append(b)
            defects.append(8 * y - 3**b * x)
        found.append((states, exponents, defects))
    return found


def check_sparse(checker: Checker, quick: bool) -> None:
    """Checks 2 and 3: the two constructions of section 2."""
    flags = [True] * 6
    tested = 0
    for states, exponents, defects in walks(60 if quick else 300):
        steps = len(exponents)
        paid = sum(1 for b, d in zip(exponents, defects, strict=True) if b != 3 or d)
        slopes = [0]
        for b in exponents:
            slopes.append(slopes[-1] + b - 3)
        height = max(slopes)
        # coefficients c_i 3^(H_i) at every exponent i, zeros kept
        full = [(8, height)] + [
            (defects[i], height - slopes[i + 1]) for i in range(steps)
        ]
        terms = [(i, a, h) for i, (a, h) in enumerate(full) if a]
        tested += 1
        flags[0] &= all(1 <= abs(a) <= WINDOW and h >= 0 for _, a, h in terms) and all(
            abs(h2 - h1) <= e2 - e1 for (e1, _, h1), (e2, _, h2) in pairwise(terms)
        )
        prefix = Fraction(0)
        for i, (a, h) in enumerate(full):
            prefix += a * 3**h * RHO**i
            flags[1] &= (
                prefix == 8 * Fraction(3) ** (height - slopes[i]) * RHO**i * states[i]
            )
        variation = sum(abs(h2 - h1) for (_, _, h1), (_, _, h2) in pairwise(terms))
        flags[2] &= len(terms) + variation <= 2 * paid + 1
        total = prefix
        value = valuation(total)
        flags[3] &= value == 3 * (steps + 1) + valuation(states[-1])
        # from the sum back to a path: heights interpolated as in the proof
        heights = [h for _, h in full]
        lifted = [0]
        partial = Fraction(0)
        for i in range(1, value // 3 + 1):
            if i - 1 < len(full):
                a, h = full[i - 1]
                partial += a * 3**h * RHO ** (i - 1)
            point = Fraction(27) ** (i - 1) / Fraction(8) ** i * partial
            flags[4] &= point.denominator == 1
            lifted.append(int(point))
        for i in range(1, min(len(lifted), len(full)) - 1):
            scale = 3 ** heights[i - 1]
            flags[4] &= lifted[i] % scale == 0 and lifted[i + 1] % 3 ** heights[i] == 0
            here, after = lifted[i] // scale, lifted[i + 1] // 3 ** heights[i]
            b = 3 + heights[i - 1] - heights[i]
            flags[5] &= b in (2, 3, 4) and 8 * after == 3**b * here + full[i][0]
    labels = (
        'the sum built from a walk is a representation',
        'its prefix through exponent i is 8 * 3^(H - s_i) rho^i x_i',
        'its cost is at most 2k + 1',
        'its valuation is 3 (N + 1) + v_2(x_N)',
        'the lifted X_i are integers, and 3^(H_(i-1)) divides X_i',
        'the quotients satisfy 8 Y_(i+1) = 3^b Y_i + a with b in {2, 3, 4}',
    )
    for label, flag in zip(labels, flags, strict=True):
        checker.check(f'{tested} sampled walks: {label}', flag)


def check_division(checker: Checker, sets: list[set[int]], quick: bool) -> None:
    """Check 4: one division."""
    top = 4000 if quick else 20000
    reverse = True
    size = True
    member = True
    looked_up = 0
    for m in range(1, top + 1):
        digits = division(m)
        state = 0
        for digit in reversed(digits):
            state, remainder = divmod(27 * state + digit, 8)
            reverse &= remainder == 0 and abs(digit) <= 13
        reverse &= state == m and digits[-1] == 8
        used = sum(1 for digit in digits if digit)
        if used < len(sets):
            member &= m in sets[used]
            looked_up += 1
        size &= 19 * m * 8 ** len(digits) <= 13 * (27 ** len(digits) - 8 ** len(digits))
    checker.check(
        f'for every m up to {top}: the division reverses from 1 with digits within 13, '
        f'the last being 8',
        reverse,
    )
    checker.check(f'for every m up to {top}: m <= (13/19)((27/8)^L(m) - 1)', size)
    checker.check(
        f'each of the {looked_up} integers m up to {top} with D(m) <= {len(sets) - 1} lies '
        f'in R_(D(m))',
        member and looked_up > 0,
    )
    bounded = True
    count = 0
    for k, states in enumerate(sets[:4]):
        for u in states:
            count += 1
            bounded &= (
                sum(1 for digit in division(3**k * u) if digit) <= 8 * (k + 1) ** 2
            )
    checker.check(
        f'for each of the {count} pairs (k, u) with k <= 3 and u in R_k: '
        f'D(3^k u) <= 8 (k + 1)^2',
        bounded,
    )


def check_polynomials(checker: Checker, quick: bool) -> None:
    """Check 5: polynomials with free exponents."""
    identity = True
    for m in range(1, 1001 if quick else 5001):
        digits = division(m)
        length = len(digits)
        value = sum(digit * RHO**i for i, digit in enumerate(reversed(digits)))
        identity &= value == Fraction(8**length * m, 27 ** (length - 1))
        identity &= valuation(value) == 3 * length + valuation(m)
    checker.check(
        'the polynomial of the digits of m has the value 8^L m / 27^(L-1) at rho, of '
        'valuation 3 L + v_2(m)',
        identity,
    )
    budget = 6 if quick else 8
    # states by least number of non-zero digits, with the length of their division
    best = {1: 1}
    lengths = {1: 1}
    frontier = [1]
    maxima = []
    for used in range(1, budget + 1):
        stack = list(frontier)
        while stack:
            x = stack.pop()
            if x % 8 == 0:
                y = 27 * x // 8
                if y not in best:
                    best[y] = used
                    lengths[y] = lengths[x] + 1
                    stack.append(y)
                    frontier.append(y)
        maxima.append(max(3 * lengths[x] + valuation(x) for x in best))
        following = []
        for x in frontier:
            for digit in range(-13, 14):
                if digit and (27 * x + digit) % 8 == 0:
                    y = (27 * x + digit) // 8
                    if y >= 1 and y not in best:
                        best[y] = used + 1
                        lengths[y] = lengths[x] + 1
                        following.append(y)
        frontier = following
    print(
        f'  states with at most {budget} non-zero digits: {sum(1 for v in best.values() if v <= budget)}'
    )
    checker.check(
        f'V(1), ..., V({budget}) are {list(MAXIMA[:budget])}',
        tuple(maxima) == MAXIMA[:budget],
    )
    checker.check(
        '8 - 27 X + X^N has valuation 3N at rho, for 2 <= N <= 60',
        all(valuation(8 - 27 * RHO + RHO**n) == 3 * n for n in range(2, 61)),
    )


def check_example(checker: Checker) -> None:
    """Check 6: the example of section 8 on relative error."""
    terms = [(0, 8), (1, -11), (2, -6), (3, -10), (4, -1)]
    terms += [(i, -44 * 3 ** (i - 4)) for i in range(7, 17)]
    prefixes = []
    total = Fraction(0)
    for exponent, coefficient in terms:
        total += coefficient * RHO**exponent
        prefixes.append(total)
    head = prefixes[4]
    checker.check(
        'the example of section 8: positive prefixes, valuation at least 21, and '
        '|P - A| / |P| = 106173873388/176255663093 > 396/729',
        all(value > 0 for value in prefixes)
        and valuation(total) >= 21
        and abs(total - head) / abs(total) == Fraction(106173873388, 176255663093)
        and Fraction(106173873388, 176255663093) > Fraction(396, 729),
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    sets = reachable(3 if args.quick else 4)
    check_recursion(checker, sets, args.quick)
    check_sparse(checker, args.quick)
    check_division(checker, sets, args.quick)
    check_polynomials(checker, args.quick)
    check_example(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
