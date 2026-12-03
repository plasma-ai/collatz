#!/usr/bin/env python3
"""Exact checks of the elementary steps in the proof of L13554 (maxima of top readers).

The claim rests on L5348 and L5983, which this run does not rerun, and its
conclusion is about readers that satisfy an inequality at every integer; no
such reader is known, so no instance is tested. The run checks the steps
that the proof adds. All decisive arithmetic is exact, in integers and
fractions; check 4 is a sample with a fixed seed and a stated tolerance.

Checks:

1. Bit lengths along a step, for 1 <= n < 2^16 (2^12 with --quick): with
   L(v) = floor(log2 v), L(T(n)) - L(n) is 0 or 1 at odd n and -1 at even
   n >= 2.
2. Adding one, for 2 <= v < 2^16 (2^12 with --quick) whose numeral has a
   zero below the leading one: v + 1 has as many digits as v, and the two
   numerals differ exactly in the last r + 1 digits, r the number of final
   ones of v. So a deterministic reader from the top has the same run on
   v and v + 1 before those digits, and each edge sum changes by at most
   2 M (r + 1); this is checked for 40 random readers of 2 to 5 states.
3. The constants: 3^2 > 2^3; 2 * (3/2)/(1 + 3/2) = 6/5, and
   2 x/(1 + x) increases, so q_0' > 6/5 and q_0' - 1/10 > 11/10;
   (lam - 1)/(lam + 1) = 1/21 at lam = 11/10 and increases.
4. The rate of Lemma 2.1 on a sample: for 12 random readers of 2 to 4
   states and 3 weightings, and 6 pseudo-random integers of 20000 bits
   each, the run ends in a bottom component C and
   |G(v) - rho(C) L(v)| <= L(v)/10 and |G(v + 1) - G(v)| <= 2 M (r + 1).
   The weights are integers of absolute value at most 3, and the
   stationary law of each component is computed exactly.
5. The scope, a reader from the lowest digit: three states, the lowest
   digit chooses between a state that charges 1 for every later digit and
   one that charges nothing. For every even v from 2 to 4096,
   G(v + 1) - G(v) = L(v): adding one changes the value by the whole
   length, so the second formula of Lemma 2.1 fails for it.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/evidence/main.py

Runtime: a few seconds; --quick uses shorter ranges.
"""

from __future__ import annotations

import itertools
import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

SEED = 13554


def step(n: int) -> int:
    """Return T(n) for the shortcut map."""
    return (3 * n + 1) // 2 if n & 1 else n // 2


def digits(v: int) -> list[int]:
    """Return the binary digits of v from the highest to the lowest."""
    return [int(c) for c in bin(v)[2:]]


def random_reader(rng: random.Random, states: int, readers: int) -> tuple[list[list[int]], list[list[list[int]]]]:
    """Return a transition table and edge weightings with integer values of absolute value at most 3."""
    table = [[rng.randrange(states) for _ in range(2)] for _ in range(states)]
    weights = [[[rng.randint(-3, 3) for _ in range(2)] for _ in range(states)] for _ in range(readers)]
    return (table, weights)


def run(table: list[list[int]], word: list[int]) -> list[tuple[int, int]]:
    """Return the edges (state, digit) of the run from state 0 on the word."""
    state = 0
    edges = []
    for digit in word:
        edges.append((state, digit))
        state = table[state][digit]
    return edges


def value(weights: list[list[list[int]]], edges: list[tuple[int, int]]) -> int:
    """Return max(0, f_1, ..., f_m) for the run with the given edges."""
    return max([0, *(sum(w[p][a] for p, a in edges) for w in weights)])


def bottom_rate(table: list[list[int]], weights: list[list[list[int]]], state: int) -> Fraction | None:
    """Return rho(C) for the bottom component C of the state, or None if the state is transient."""
    reach = {state}
    frontier = [state]
    while frontier:
        p = frontier.pop()
        for a in (0, 1):
            if table[p][a] not in reach:
                reach.add(table[p][a])
                frontier.append(table[p][a])
    for p in reach:
        back = {p}
        frontier = [p]
        while frontier:
            s = frontier.pop()
            for a in (0, 1):
                if table[s][a] not in back:
                    back.add(table[s][a])
                    frontier.append(table[s][a])
        if state not in back:
            return None
    order = sorted(reach)
    size = len(order)
    index = {p: i for i, p in enumerate(order)}
    # solve pi P = pi, sum pi = 1, exactly
    rows = [[Fraction(0)] * (size + 1) for _ in range(size)]
    for p in order:
        for a in (0, 1):
            rows[index[table[p][a]]][index[p]] += Fraction(1, 2)
    for i in range(size):
        rows[i][i] -= 1
    rows[-1] = [Fraction(1)] * size + [Fraction(1)]
    for col in range(size):
        pivot = next(r for r in range(col, size) if rows[r][col] != 0)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        rows[col] = [x / rows[col][col] for x in rows[col]]
        for r in range(size):
            if r != col and rows[r][col] != 0:
                rows[r] = [x - rows[r][col] * y for x, y in zip(rows[r], rows[col], strict=True)]
    law = {p: rows[index[p]][size] for p in order}
    rates = [sum((law[p] / 2 * (w[p][0] + w[p][1]) for p in order), Fraction(0)) for w in weights]
    return max([Fraction(0), *rates])


def check_lengths(checker: Checker, bits: int) -> None:
    """Check the change of the bit length at a step."""
    good = True
    for n in range(1, 1 << bits):
        change = step(n).bit_length() - n.bit_length()
        good = good and (change in (0, 1) if n & 1 else (n < 2 or change == -1))
    checker.check(
        f'for 1 <= n < 2^{bits}: L(T(n)) - L(n) is 0 or 1 at odd n and -1 at even n >= 2',
        good,
    )


def check_shift(checker: Checker, bits: int) -> None:
    """Check which digits adding one changes, and the change of the edge sums."""
    rng = random.Random(SEED)
    good = True
    for v in range(2, 1 << bits):
        word = digits(v)
        if 0 not in word[1:]:
            continue
        following = digits(v + 1)
        r = len(word) - len(bin(v)[2:].rstrip('1'))
        good = (good and len(following) == len(word) and following[:len(word) - r - 1] == word[:len(word) - r - 1]
                and all(following[i] != word[i] for i in range(len(word) - r - 1, len(word))))
    checker.check(
        f'for 2 <= v < 2^{bits} with a zero below the leading one: v + 1 has the same length and differs'
        ' from v exactly in the last r + 1 digits, r the number of final ones',
        good,
    )
    stable = True
    for _ in range(40):
        table, weights = random_reader(rng, rng.randint(2, 5), 3)
        bound = max(abs(x) for w in weights for row in w for x in row)
        for _ in range(60):
            v = rng.getrandbits(200) | (1 << 199)
            word = digits(v)
            if 0 not in word[1:]:
                continue
            r = len(word) - len(bin(v)[2:].rstrip('1'))
            before, after = (run(table, word), run(table, digits(v + 1)))
            stable = stable and before[:len(word) - r - 1] == after[:len(word) - r - 1]
            stable = stable and abs(value(weights, after) - value(weights, before)) <= 2 * bound * (r + 1)
    checker.check(
        'for 40 random readers from the top and integers of 200 bits: the runs on v and v + 1 agree before'
        ' the last r + 1 digits and |G(v + 1) - G(v)| <= 2 M (r + 1)',
        stable,
    )


def check_constants(checker: Checker) -> None:
    """Check the rational constants of Section 3."""
    grow = [Fraction(2 * x, 1 + x) for x in (Fraction(3, 2) + Fraction(i, 100) for i in range(10))]
    ratio = [Fraction(lam - 1, lam + 1) for lam in (Fraction(11, 10) + Fraction(i, 10) for i in range(10))]
    checker.check(
        '3^2 > 2^3; 2x/(1 + x) = 6/5 at x = 3/2 and increases; 6/5 - 1/10 = 11/10;'
        ' (lam - 1)/(lam + 1) = 1/21 at lam = 11/10 and increases',
        3**2 > 2**3
        and grow[0] == Fraction(6, 5) and all(a < b for a, b in itertools.pairwise(grow))
        and Fraction(6, 5) - Fraction(1, 10) == Fraction(11, 10)
        and ratio[0] == Fraction(1, 21) and all(a < b for a, b in itertools.pairwise(ratio)),
    )


def check_rate(checker: Checker) -> None:
    """Check the rate of the maximum on pseudo-random words, with a stated tolerance."""
    rng = random.Random(SEED + 1)
    good = True
    tested = 0
    for _ in range(12):
        table, weights = random_reader(rng, rng.randint(2, 4), 3)
        bound = max(abs(x) for w in weights for row in w for x in row)
        for _ in range(6):
            v = rng.getrandbits(20000) | (1 << 19999)
            word = digits(v)
            edges = run(table, word)
            last = table[edges[-1][0]][edges[-1][1]]
            rate = bottom_rate(table, weights, last)
            if rate is None:
                good = False
                continue
            length = len(word) - 1
            r = len(word) - len(bin(v)[2:].rstrip('1'))
            here = value(weights, edges)
            there = value(weights, run(table, digits(v + 1)))
            good = good and abs(here - rate * length) <= Fraction(length, 10)
            good = good and abs(there - here) <= 2 * bound * (r + 1)
            tested += 1
    checker.check(
        f'on {tested} pairs of a random reader and a pseudo-random integer of 20000 bits: the run ends in a'
        ' bottom component C, |G(v) - rho(C) L| <= L/10 and |G(v + 1) - G(v)| <= 2 M (r + 1)',
        good and tested == 72,
    )


def check_bottom_reader(checker: Checker) -> None:
    """Check the three-state reader from the lowest digit for which adding one moves the value by L."""
    def low_value(v: int) -> int:
        word = digits(v)[::-1]
        return len(word) - 1 if word[0] == 1 else 0

    checker.check(
        'a reader from the lowest digit with three states: G(v + 1) - G(v) = L(v) for every even v from 2 to 4096',
        all(low_value(v + 1) - low_value(v) == v.bit_length() - 1 for v in range(2, 4097, 2)),
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    bits = 12 if args.quick else 16
    check_lengths(checker, bits)
    check_shift(checker, bits)
    check_constants(checker)
    check_rate(checker)
    check_bottom_reader(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
