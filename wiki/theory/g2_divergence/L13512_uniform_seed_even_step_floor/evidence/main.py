#!/usr/bin/env python3
"""Exact checks for L13512 (an even-step floor uniform in the seed).

T is the shortcut map: T(x) = x/2 for even x and (3x + 1)/2 for odd x.
E_t(n) counts the even terms among n, T(n), ..., T^(t-1)(n). In the game
of L13506 a state is a positive integer, a free move takes x to 27x/8 when
8 divides x, and a paid move takes x to a positive y with
|8y - 3^b x| <= 44 for some b in {2, 3, 4}. R_k is the set of states
reached from 1 with at most k paid moves, and M_k is its largest element.

Checks (section numbers are those of the proof page):

1. Section 2, the game as a family of chains. Every move from every state
   up to 4000 is a step 8 y = m x + d with m in {9, 27, 81} and
   |d| <= 44, with d = 0 on a free move, and y + 2 <= (81/8)(x + 2).
2. The sets. R_0, ..., R_5 are built from the definition; their sizes and
   largest elements are those of L13506 (e), and R_k contains every
   integer from 1 to 10^k.
3. Section 4, the walk of L13506 (b). For seeds 1 to 3000 and seven large
   seeds, and every number of triples up to 40: the walk from p_0 to
   T^(3N)(n) + 1 is a chain with the numerators 27, with defect 0, and 9,
   with defect at most 26; its non-zero defects number at most E_(3N)(n);
   and 1 <= p_0 <= n + 1 <= 10^r with r the number of decimal digits.
4. Section 4, the endpoint in the built sets. Wherever
   k = E_(3N)(n) + r is at most 5, T^(3N)(n) + 1 lies in R_k, so it is at
   most M_k. The number of cases tested is pinned.
5. Section 4, the growth inequality of L982 (i) and the bookkeeping. For
   the same seeds and every t from 2 to 120, with s = 3 floor(t/3) and
   e = E_s(n): 3^(s-e) (n + 1) <= 2^s (T^s(n) + 1), t <= s + 2 and
   E_t(n) >= e.
6. The seed term. For n = 2^t - 1 and t up to 300, E_t(n) = 0: no floor
   that grows with t can be independent of the seed.
7. A control. At n = -1 every step is odd and the shifted state is 0,
   which is not a state of the game.

What the run does not check: clause (a) and the constants of clause (b).
They rest on L13511, whose constants are not effective, and no computation
can test them. All arithmetic is exact, in integers and rationals. The
program reads no input and writes no file. Exit status 0 means every check
passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13512_uniform_seed_even_step_floor/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

NUMERATORS = (9, 27, 81)
WINDOW = 44
# sizes and largest elements of R_0, ..., R_5, as on L13506's card
SIZES = (1, 16, 184, 2097, 24153, 280639)
LARGEST = (1, 27, 1458, 531441, 18160335, 704848230)
LARGE_SEEDS = (
    2**64 - 1,
    2**100 + 1,
    10**30 - 1,
    3**50,
    7 * 2**90 - 1,
    10**24 + 7,
    2**200 - 1,
)
# number of pairs (seed, triples) of check 4 whose endpoint is looked up
LOOKED_UP = {True: 1044, False: 5647}


def step(x: int) -> int:
    """Return T(x)."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def digits(n: int) -> int:
    """Return ceil(log10(n + 1)), the least r with 10^r >= n + 1."""
    r = 0
    while 10**r < n + 1:
        r += 1
    return r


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


def check_moves(checker: Checker) -> None:
    """Check 1: every move is a step of a chain, and the step inequality."""
    chain = True
    growth = True
    for x in range(1, 4001):
        for y in successors(x):
            chain &= any(abs(8 * y - m * x) <= WINDOW for m in NUMERATORS)
            growth &= 8 * (y + 2) <= 81 * (x + 2)
        if x % 8 == 0:
            y = 27 * x // 8
            chain &= 8 * y - 27 * x == 0
            growth &= 8 * (y + 2) <= 81 * (x + 2)
    checker.check(
        'every move from a state up to 4000 is a step 8 y = m x + d with m in '
        '{9, 27, 81} and |d| <= 44, and d = 0 on a free move',
        chain,
    )
    checker.check('every such move has y + 2 <= (81/8)(x + 2)', growth)


def check_sets(checker: Checker, sets: list[set[int]]) -> None:
    """Check 2: the sets against L13506 (e) and Lemma 2.2 of its proof."""
    levels = len(sets)
    checker.check(
        f'R_0, ..., R_{levels - 1} have {list(SIZES[:levels])} elements',
        tuple(len(states) for states in sets) == SIZES[:levels],
    )
    checker.check(
        f'M_0, ..., M_{levels - 1} are {list(LARGEST[:levels])}',
        tuple(max(states) for states in sets) == LARGEST[:levels],
    )
    checker.check(
        'R_k contains every integer from 1 to 10^k',
        all(
            all(x in states for x in range(1, 10**k + 1))
            for k, states in enumerate(sets)
        ),
    )


def walk(n: int, triples: int) -> tuple[list[int], list[int], int]:
    """Return the states p_0..p_N, the flags s_i and E_(3N)(n) of the inclusion."""
    shifted = [n + 1]
    evens = []
    x = n
    for _ in range(triples):
        even = 0
        for _ in range(3):
            even += x % 2 == 0
            x = step(x)
        evens.append(even)
        shifted.append(x + 1)
    queue = [0] * (triples + 1)
    paid = [0] * triples
    for i in reversed(range(triples)):
        paid[i] = min(1, queue[i + 1] + evens[i])
        queue[i] = queue[i + 1] + evens[i] - paid[i]
    states = []
    for i in range(triples + 1):
        scaled = Fraction(shifted[i], 3 ** queue[i])
        states.append(
            max(
                1,
                (2 * scaled.numerator + scaled.denominator) // (2 * scaled.denominator),
            )
        )
    return states, paid, sum(evens)


def check_inclusion(checker: Checker, sets: list[set[int]], quick: bool) -> None:
    """Checks 3 and 4: the walk of L13506 (b) and the endpoint in the sets."""
    seeds = [*range(1, 601 if quick else 3001), *LARGE_SEEDS]
    chain = True
    count = True
    ends = True
    member = True
    looked_up = 0
    for n in seeds:
        r = digits(n)
        for triples in range(41):
            states, paid, even = walk(n, triples)
            orbit = n
            for _ in range(3 * triples):
                orbit = step(orbit)
            ends &= states[-1] == orbit + 1 and 1 <= states[0] <= n + 1 <= 10**r
            for i, flag in enumerate(paid):
                if flag:
                    chain &= abs(8 * states[i + 1] - 9 * states[i]) <= 26
                else:
                    chain &= 8 * states[i + 1] == 27 * states[i]
            count &= sum(paid) <= even
            if even + r < len(sets):
                looked_up += 1
                member &= orbit + 1 in sets[even + r] and orbit + 1 <= LARGEST[even + r]
    checker.check(
        f'{len(seeds)} seeds, up to 40 triples: the walk is a chain with numerator '
        f'27 and defect 0, or numerator 9 and defect at most 26',
        chain,
    )
    checker.check('its non-zero defects number at most E_(3N)(n)', count)
    checker.check('it ends at T^(3N)(n) + 1, and 1 <= p_0 <= n + 1 <= 10^r', ends)
    print(f'  endpoints looked up in the built sets: {looked_up}')
    checker.check(
        f'the {LOOKED_UP[quick]} endpoints with E_(3N)(n) + r <= {len(sets) - 1} lie '
        f'in R_k and are at most M_k',
        member and looked_up == LOOKED_UP[quick],
    )


def check_growth(checker: Checker, quick: bool) -> None:
    """Check 5: L982 (i) and the bookkeeping of section 4."""
    seeds = [*range(1, 601 if quick else 3001), *LARGE_SEEDS]
    growth = True
    books = True
    for n in seeds:
        orbit = [n]
        for _ in range(122):
            orbit.append(step(orbit[-1]))
        even = [0]
        for x in orbit[:-1]:
            even.append(even[-1] + (x % 2 == 0))
        for t in range(2, 121):
            s = 3 * (t // 3)
            e = even[s]
            growth &= 3 ** (s - e) * (n + 1) <= 2**s * (orbit[s] + 1)
            books &= t <= s + 2 and even[t] >= e
    checker.check(
        f'{len(seeds)} seeds, 2 <= t <= 120, s = 3 floor(t/3), e = E_s(n): '
        f'3^(s-e) (n + 1) <= 2^s (T^s(n) + 1)',
        growth,
    )
    checker.check('for the same cases, t <= s + 2 and E_t(n) >= e', books)


def check_seed_term(checker: Checker) -> None:
    """Checks 6 and 7: the seed term is needed, and the seed -1."""
    silent = True
    for t in range(1, 301):
        x = 2**t - 1
        for _ in range(t):
            silent &= x % 2 == 1
            x = step(x)
        silent &= x == 3**t - 1
    checker.check(
        'for n = 2^t - 1 and t <= 300 the first t steps are odd: E_t(n) = 0', silent
    )
    checker.check(
        'at n = -1 the step is odd and returns -1, and the shifted state is 0',
        (3 * -1 + 1) // 2 == -1 and -1 % 2 == 1 and -1 + 1 == 0,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_moves(checker)
    sets = reachable(4 if args.quick else 5)
    check_sets(checker, sets)
    check_inclusion(checker, sets, args.quick)
    check_growth(checker, args.quick)
    check_seed_term(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
