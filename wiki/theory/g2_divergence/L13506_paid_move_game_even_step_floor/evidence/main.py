#!/usr/bin/env python3
"""Exact checks for L13506 (a finite game bounds the even steps of every orbit).

Notation: T sends an odd x to (3x + 1)/2 and an even x to x/2; E_t(n) counts
the even terms among n, T(n), ..., T^(t-1)(n). The game is played on the
positive integers from 1. A free move sends x to 27x/8 when 8 divides x. A
paid move sends x to any positive y with |8y - 3^b x| <= 44 for some b in
{2, 3, 4}. R_k is the set reachable with at most k paid moves and M_k is its
largest element. The letters b = 2, 3, 4 have weights 1/4, 1/2, 1/4,
g(z) = (3 + cos(2 pi z))/4, and phi(u) is the mean of the product of
g(z_i) along z_0 = u, z_(i+1) = 8 z_i / 3^(b_i) with independent letters.

What is checked (section numbers are those of the proof page):

 1. Section 2, the sets. R_k is built exhaustively for k up to 6. Its size,
    its largest element and the end of its initial run of consecutive
    integers are pinned; [1, 10^k] lies in R_k and M_(k+1) >= 10 M_k. The
    value of M_7 is certified from R_6. A stored path with k paid moves
    reaches the stated value at every k up to 14, and 70^14 < M_13. The
    two bounds and the valuation count of Remark 8.1 hold on those paths.
 2. Section 3, the inclusion. The eight carries of a triple of steps are
    7, 6, 7, 4, 9, 6, 9, 0. For every seed and length in a range, the path
    of the proof from 1 to T^(3N)(n) + 1 is built and replayed under the
    rules of the game; it uses at most E + ceil(log10(n + 1)) paid moves,
    and its paid moves after the launch have b = 2 and defect at most 26.
    For small budgets the endpoint is found in the exhaustive set.
 3. Section 4, the growth inequality used with the inclusion.
 4. Section 5, the function phi. The two inequalities for g hold on a
    grid. The dilation equation holds at sample points. Enclosures of phi
    at M_8, M_10 and M_14 are pinned, and the least value of
    -ln phi(M_k) / ln M_k over 1 <= k <= 14 is at k = 6.
 5. Section 6, from a path to a lower bound for phi. On the reversed stored
    paths the contraction above 100 holds, each free stretch starts at a
    multiple of 3^(3 l), every assignment of letters with sum 3 l tested
    keeps integer states and the endpoint, and the errors obey the two
    bounds. The central binomial inequality holds through l = 2000.
 6. Section 7, from a large value of phi to a short path. On sampled random
    paths the rounded states have defects at most 44, a non-zero defect
    has a neighbouring frequency at distance at least 1/89 from the
    integers, and the path built from the rounded states is legal and uses
    at most 2 + D + sum |Delta| paid moves.
 7. Controls. The identity of a triple fails for 3x - 1 and for 5x + 1. The
    seed -1 has no even step and its shifted values are 0. For the rational
    seed 1/7 rounding breaks a free move. The window 44 cannot be 43 in the
    rounding of section 7.

With --quick, check 1 stops the exhaustive sets at 5 and skips M_7, and
checks 2 and 6 use fewer seeds.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13506_paid_move_game_even_step_floor/evidence/main.py

Dependencies: the repository environment (python-flint). The program reads
no input and writes no file. Exit status 0 means every check passed.

Check 1 contains the finite computation that the statement's clause (e)
reports. The other checks confirm identities and constructions; they
accompany the proof and do not replace it.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import pairwise
from math import comb

from flint import arb, ctx

from tools import Checker, evidence_parser

WINDOW = 44
POWERS = {2: 9, 3: 27, 4: 81}
EXHAUSTIVE = 6
QUICK_EXHAUSTIVE = 5
# budget -> (size of R_k, M_k, end of the initial run of consecutive integers)
SETS = {
    0: (1, 1, 1),
    1: (16, 27, 15),
    2: (184, 1458, 157),
    3: (2097, 531441, 1595),
    4: (24153, 18160335, 16154),
    5: (280639, 704848230, 163574),
    6: (3279963, 80517031587, 1656202),
}
MAXIMUM_7 = 9286060974642
# budget -> (endpoint, path); a path lists (b, d, f): pay from x to
# (3^b x + d) / 8, then take f free moves
PATHS = {
    0: (1, []),
    1: (27, [(4, -17, 1)]),
    2: (1458, [(4, 23, 0), (4, -29, 2)]),
    3: (531441, [(4, 15, 0), (4, -12, 1), (4, -37, 4)]),
    4: (18160335, [(4, 15, 0), (4, -12, 1), (4, -37, 4), (4, -1, 1)]),
    5: (704848230, [(4, 23, 0), (4, 35, 1), (4, 37, 0), (4, 20, 3), (4, 44, 3)]),
    6: (
        80517031587,
        [(4, 15, 0), (4, -12, 1), (4, -37, 4), (4, -1, 1), (3, -21, 0), (4, 8, 4)],
    ),
    7: (
        9286060974642,
        [
            (4, 15, 0),
            (4, -12, 1),
            (4, -37, 4),
            (3, 37, 0),
            (4, 14, 2),
            (4, -12, 1),
            (4, -15, 4),
        ],
    ),
    8: (
        2033206935003873,
        [
            (4, -25, 0),
            (4, 41, 0),
            (4, -12, 2),
            (4, 20, 3),
            (4, 41, 1),
            (4, 3, 3),
            (4, 30, 1),
            (4, -13, 4),
        ],
    ),
    9: (
        416859448439691900,
        [
            (4, 15, 0),
            (4, -12, 1),
            (4, -37, 4),
            (4, 31, 0),
            (4, 20, 0),
            (4, -24, 4),
            (4, -17, 1),
            (4, 41, 1),
            (3, 16, 6),
        ],
    ),
    10: (
        57897821691807866694,
        [
            (4, -41, 0),
            (4, -21, 1),
            (4, 30, 0),
            (4, 20, 1),
            (4, 21, 2),
            (4, -33, 2),
            (4, 39, 0),
            (4, 4, 3),
            (4, 22, 0),
            (4, 44, 10),
        ],
    ),
    11: (
        3118956667413107126283,
        [
            (4, -25, 0),
            (4, 41, 0),
            (4, -12, 2),
            (4, 20, 3),
            (4, 41, 1),
            (4, 3, 3),
            (4, 30, 1),
            (4, -13, 4),
            (4, 15, 1),
            (4, -23, 1),
            (4, -24, 4),
        ],
    ),
    12: (
        228177921466827504565065,
        [
            (4, -41, 0),
            (4, -21, 1),
            (4, 30, 0),
            (4, 20, 1),
            (4, 21, 2),
            (4, -33, 2),
            (4, 39, 0),
            (4, 4, 3),
            (4, 22, 0),
            (4, 44, 10),
            (4, 26, 1),
            (4, 25, 2),
        ],
    ),
    13: (
        70009623362344166281288449,
        [
            (4, 23, 0),
            (4, -29, 2),
            (4, 6, 0),
            (4, 29, 0),
            (4, -23, 3),
            (4, -28, 0),
            (4, 39, 3),
            (4, -19, 2),
            (4, 20, 3),
            (4, 23, 1),
            (4, -16, 2),
            (4, -43, 5),
            (4, 35, 3),
        ],
    ),
    14: (
        3189582581688881313151055742,
        [
            (4, 15, 0),
            (4, -12, 1),
            (4, -37, 4),
            (4, 31, 0),
            (4, 20, 1),
            (4, 7, 0),
            (4, 5, 1),
            (3, 10, 4),
            (3, -6, 3),
            (4, 18, 4),
            (4, 41, 0),
            (4, 41, 1),
            (4, -10, 4),
            (3, 40, 5),
        ],
    ),
}
CARRIES = (7, 6, 7, 4, 9, 6, 9, 0)
INCLUSION_DEFECT = 26
SEEDS = 3000
QUICK_SEEDS = 300
TRIPLES = 40
# enclosures of phi at M_8, M_10 and M_14, as decimal strings
PHI_PINS = {
    8: ('0.00175396670874053', '0.00175396670874057'),
    10: ('0.000890690172163115', '0.000890690172163127'),
    14: ('0.0000479464350597264', '0.0000479464350597272'),
}
LEAST_EXPONENT = (6, '0.15065219', '0.15065220')
SMALL_FREQUENCY = Fraction(1, 2**40)
BINOMIAL_END = 2000


class Sequence:
    """A fixed pseudo-random sequence of integers."""

    def __init__(self, seed: int) -> None:
        """Start the sequence at the given state."""
        self.state = seed

    def below(self, bound: int) -> int:
        """Return the next value in range(bound)."""
        value = 0
        for _ in range(bound.bit_length() // 24 + 1):
            self.state = (
                self.state * 6364136223846793005 + 1442695040888963407
            ) % 2**64
            value = (value << 24) | (self.state >> 40)
        return value % bound

    def letter(self) -> int:
        """Return a letter 2, 3 or 4 with weights 1/4, 1/2, 1/4."""
        return 2 + (self.below(4) + 1) // 2


def valuation(x: int) -> int:
    """Return the exponent of 2 in a positive integer."""
    return (x & -x).bit_length() - 1


def free_closure(values: set[int]) -> set[int]:
    """Return the set with every free descendant added."""
    closed = set(values)
    stack = [x for x in values if x % 8 == 0]
    while stack:
        y = 27 * stack.pop() // 8
        if y not in closed:
            closed.add(y)
            if y % 8 == 0:
                stack.append(y)
    return closed


def paid_range(x: int, power: int) -> range:
    """Return the positive integers y with |8y - power * x| <= 44."""
    low = max(1, -((WINDOW - power * x) // 8))
    return range(low, (power * x + WINDOW) // 8 + 1)


def reachable_sets(largest: int) -> list[set[int]]:
    """Return R_0, ..., R_largest."""
    sets = [free_closure({1})]
    for _ in range(largest):
        successors = set(sets[-1])
        for x in sets[-1]:
            for power in POWERS.values():
                successors.update(paid_range(x, power))
        sets.append(free_closure(successors))
    return sets


def is_paid(x: int, y: int) -> bool:
    """Return True when y is a paid successor of x."""
    return y > 0 and any(abs(8 * y - power * x) <= WINDOW for power in POWERS.values())


def replay(path: list[tuple[int, int, int]]) -> int:
    """Return the endpoint of a path of (b, d, f) records started at 1."""
    x = 1
    for b, d, free in path:
        numerator = POWERS[b] * x + d
        if numerator % 8 or abs(d) > WINDOW or numerator <= 0:
            return 0
        x = numerator // 8
        for _ in range(free):
            if x % 8:
                return 0
            x = 27 * x // 8
    return x


def walk(states: list[int]) -> int:
    """Return the number of paid moves of a legal walk, or -1 if a move is illegal."""
    paid = 0
    for x, y in pairwise(states):
        if x % 8 == 0 and y == 27 * x // 8:
            continue
        if not is_paid(x, y):
            return -1
        paid += 1
    return paid


def launch(target: int) -> list[int]:
    """Return a walk from 1 to the target with at most ceil(log10 target) paid moves."""
    states = [target]
    while states[-1] != 1:
        p = states[-1]
        if p <= 4:
            states.append(1)
        else:
            states.append(max(1, (16 * p + 81) // 162))
    return states[::-1]


def digits_bound(value: int) -> int:
    """Return the least r with value <= 10^r."""
    r = 0
    while 10**r < value:
        r += 1
    return r


def shortcut(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def inclusion_walk(seed: int, triples: int) -> tuple[list[int], int, int, int]:
    """Return the walk of section 3 with its counts.

    The result is (walk from 1 to T^(3N)(n) + 1, even steps, paid moves
    after the launch, largest defect of those paid moves).
    """
    orbit = [seed]
    for _ in range(3 * triples):
        orbit.append(shortcut(orbit[-1]))
    evens = [sum(1 - orbit[3 * i + j] % 2 for j in range(3)) for i in range(triples)]
    queue = [0] * (triples + 1)
    service = [0] * triples
    for i in range(triples - 1, -1, -1):
        service[i] = min(1, queue[i + 1] + evens[i])
        queue[i] = queue[i + 1] + evens[i] - service[i]
    rounded = []
    for i in range(triples + 1):
        scaled = Fraction(orbit[3 * i] + 1, 3 ** queue[i])
        rounded.append(
            max(
                1,
                (2 * scaled.numerator + scaled.denominator) // (2 * scaled.denominator),
            )
        )
    defect = 0
    for i in range(triples):
        if service[i]:
            defect = max(defect, abs(8 * rounded[i + 1] - 9 * rounded[i]))
        elif 8 * rounded[i + 1] != 27 * rounded[i]:
            defect = WINDOW + 1
    return launch(rounded[0]) + rounded[1:], sum(evens), sum(service), defect


def mask(z: arb) -> arb:
    """Return g(z) = (3 + cos(2 pi z))/4."""
    return (3 + (2 * arb.pi() * z).cos()) / 4


def phi(numerator: int, exponent: int = 0) -> arb:
    """Return an enclosure of phi(numerator / 3^exponent)."""
    weights = {exponent: arb(1)}
    total = arb(0)
    step = 0
    tail = arb(1, 2**-75)
    while weights:
        following: dict[int, arb] = {}
        for total_exponent, weight in weights.items():
            modulus = 3**total_exponent
            scaled = 8**step * numerator
            if Fraction(abs(scaled), modulus) <= SMALL_FREQUENCY:
                total += weight * tail
                continue
            weight = weight * mask(arb(scaled % modulus) / arb(modulus))
            for letter, share in ((2, 4), (3, 2), (4, 4)):
                key = total_exponent + letter
                following[key] = following.get(key, arb(0)) + weight / share
        weights = following
        step += 1
    return total


def check_sets(checker: Checker, quick: bool) -> list[set[int]]:
    """Check 1: the reachable sets and the stored paths."""
    largest = QUICK_EXHAUSTIVE if quick else EXHAUSTIVE
    sets = reachable_sets(largest)
    measured = {}
    for k, reachable in enumerate(sets):
        run = 1
        while run + 1 in reachable:
            run += 1
        measured[k] = (len(reachable), max(reachable), run)
    checker.check(
        f'R_k for k <= {largest}: the size, the largest element and the initial run are as pinned',
        all(measured[k] == SETS[k] for k in range(largest + 1)),
    )
    checker.check(
        f'[1, 10^k] lies in R_k and M_(k+1) >= 10 M_k for k <= {largest}',
        all(measured[k][2] >= 10**k for k in range(largest + 1))
        and all(measured[k + 1][1] >= 10 * measured[k][1] for k in range(largest)),
    )
    checker.check(
        'floor(81 x / 8) is a paid successor of x and is at least 10 x, for x up to 10^5',
        all(
            is_paid(x, 81 * x // 8) and 81 * x // 8 >= 10 * x
            for x in range(1, 10**5 + 1)
        ),
    )
    if not quick:
        best = 0
        for x in sets[EXHAUSTIVE]:
            for power in POWERS.values():
                high = (power * x + WINDOW) // 8
                y = high - high % 512
                if y > 0 and 8 * y >= power * x - WINDOW:
                    free = valuation(y) // 3
                    best = max(best, y * 27**free // 8**free)
        short = 729 * (81 * SETS[EXHAUSTIVE][1] + WINDOW) < 512 * MAXIMUM_7
        checker.check(
            'M_7 = 9286060974642: no endpoint with at most two last free moves reaches it, and the others are enumerated from R_6',
            short and best == MAXIMUM_7,
        )
    endpoints = {k: replay(path) for k, (_, path) in PATHS.items()}
    checker.check(
        'for every k <= 14 the stored path has k paid moves and reaches the stated value',
        all(endpoints[k] == PATHS[k][0] and len(PATHS[k][1]) == k for k in PATHS),
    )
    checker.check(
        'the stored values equal M_k where M_k is computed, and grow by a factor at least 10',
        all(PATHS[k][0] == SETS[k][1] for k in SETS)
        and PATHS[7][0] == MAXIMUM_7
        and all(PATHS[k + 1][0] >= 10 * PATHS[k][0] for k in range(14)),
    )
    checker.check(
        '70^14 < M_13, so no A <= 70 has M_k <= A^(k+1) for every k; and 71^(k+1) exceeds the stored value at every k <= 14',
        PATHS[13][0] > 70**14 and all(71 ** (k + 1) > PATHS[k][0] for k in PATHS),
    )
    bounds = True
    for k, (endpoint, path) in PATHS.items():
        free = sum(moves for _, _, moves in path)
        gain, x = 0, 1
        for b, d, moves in path:
            y = (POWERS[b] * x + d) // 8
            gain += valuation(y) - valuation(x)
            x = y * 27**moves // 8**moves
        bounds = bounds and gain == 3 * free + valuation(endpoint)
        bounds = bounds and 9**k * 27**free <= endpoint * 52**k * 8**free
        bounds = bounds and endpoint * 8**k * 8**free <= 125**k * 27**free
    checker.check(
        'on every stored walk the paid moves gain 3t + v_2(u) in valuation, and (9/52)^k (27/8)^t <= u <= (125/8)^k (27/8)^t',
        bounds,
    )
    return sets


def check_inclusion(checker: Checker, sets: list[set[int]], quick: bool) -> None:
    """Check 2: the inclusion of every endpoint."""
    exact = []
    for index in range(8):
        parities = [(index >> j) & 1 for j in range(3)]
        # 2 y' = 3^w y + (1 - w) at each step; compose three steps
        carry = (
            3 ** (parities[1] + parities[2]) * (1 - parities[0])
            + 2 * 3 ** parities[2] * (1 - parities[1])
            + 4 * (1 - parities[2])
        )
        exact.append(carry)
    checker.check(
        'the carries of the eight triples of parities are 7, 6, 7, 4, 9, 6, 9, 0',
        tuple(exact) == CARRIES,
    )
    identity = True
    for seed in range(1, 2000):
        x = seed
        parities = []
        for _ in range(3):
            parities.append(x % 2)
            x = shortcut(x)
        index = parities[0] + 2 * parities[1] + 4 * parities[2]
        identity = (
            identity and 8 * (x + 1) == 3 ** sum(parities) * (seed + 1) + CARRIES[index]
        )
    checker.check(
        'for every seed below 2000, 8 (x_3 + 1) = 3^(odd steps) (x_0 + 1) + carry',
        identity,
    )
    launches = True
    for target in range(1, 20001):
        states = launch(target)
        launches = launches and 0 <= walk(states) <= digits_bound(target)
    checker.check(
        'the launch reaches every target up to 20000 by a legal walk with at most ceil(log10 target) paid moves',
        launches,
    )
    seeds = list(range(1, (QUICK_SEEDS if quick else SEEDS) + 1))
    source = Sequence(11)
    for bits in (64, 200, 700):
        seeds.extend(2 ** (bits - 1) + source.below(2 ** (bits - 1)) for _ in range(10))
    seeds.extend(2**m + offset for m in (40, 333, 1024) for offset in (-1, 0, 1))
    legal, budget, defects, found = True, True, 0, True
    for seed in seeds:
        for triples in (0, 1, 2, 5, 13, TRIPLES):
            states, evens, service, defect = inclusion_walk(seed, triples)
            orbit_end = seed
            for _ in range(3 * triples):
                orbit_end = shortcut(orbit_end)
            paid = walk(states)
            allowed = evens + digits_bound(seed + 1)
            legal = (
                legal and states[0] == 1 and states[-1] == orbit_end + 1 and paid >= 0
            )
            budget = budget and paid <= allowed and service <= evens
            defects = max(defects, defect)
            if allowed < len(sets):
                found = found and orbit_end + 1 in sets[allowed]
    checker.check(
        'the walk of the proof is legal and ends at T^(3N)(n) + 1, for every seed and length tried',
        legal,
    )
    checker.check(
        'it uses at most E + ceil(log10(n + 1)) paid moves, and at most E after the launch',
        budget,
    )
    checker.check(
        'after the launch a paid move has b = 2 and defect at most 26, and a move without payment is free',
        defects <= INCLUSION_DEFECT,
    )
    checker.check(
        'where the budget is small enough, the endpoint is in the exhaustive set', found
    )


def check_growth(checker: Checker) -> None:
    """Check 3: the growth inequality."""
    holds = True
    for seed in [*range(1, 400), 2**90 - 1, 2**90 + 7, 3**50]:
        x, evens = seed, 0
        for time in range(1, 200):
            evens += 1 - x % 2
            x = shortcut(x)
            holds = holds and 2**time * (x + 1) >= 3 ** (time - evens) * (seed + 1)
    checker.check('2^t (x_t + 1) >= 3^(t - E_t) (n + 1) on every orbit tried', holds)


def check_transform(checker: Checker) -> None:
    """Check 4: the masks and the function phi."""
    slack = arb(2) ** -100
    grid = True
    for j in range(1001):
        z = arb(j) / 1000
        distance = arb(min(j, 1000 - j)) / 1000
        cost = -mask(z).log()
        square = arb.pi() ** 2 * distance**2
        grid = grid and bool(mask(z) > arb(1) / 2 - slack) and bool(mask(z) < 1 + slack)
        grid = grid and bool(cost < square + slack)
        grid = grid and bool(square < arb.pi() ** 2 * distance + slack)
    checker.check(
        'on a grid, 1/2 <= g <= 1 and -ln g(z) <= pi^2 ||z||^2 <= pi^2 ||z||', grid
    )
    dilation = True
    for numerator, exponent in ((1, 0), (5, 0), (7, 1), (100, 2), (12345, 0), (1, 3)):
        left = phi(numerator, exponent)
        right = (
            mask(arb(numerator) / arb(3**exponent))
            * (
                phi(8 * numerator, exponent + 4)
                + 2 * phi(8 * numerator, exponent + 3)
                + phi(8 * numerator, exponent + 2)
            )
            / 4
        )
        dilation = (
            dilation and left.overlaps(right) and bool(left > 0) and bool(left <= 1)
        )
    checker.check(
        'phi(u) = g(u) [phi(8u/81) + 2 phi(8u/27) + phi(8u/9)] / 4 and 0 < phi <= 1 at the sample points',
        dilation,
    )
    values = {k: phi(PATHS[k][0]) for k in range(1, 15)}
    checker.check(
        'the enclosures of phi at M_8, M_10 and M_14 lie in the pinned intervals',
        all(
            bool(values[k] > arb(low)) and bool(values[k] < arb(high))
            for k, (low, high) in PHI_PINS.items()
        ),
    )
    exponents = {k: -values[k].log() / arb(PATHS[k][0]).log() for k in values}
    least, low, high = LEAST_EXPONENT
    checker.check(
        'over 1 <= k <= 14 the least value of -ln phi(M_k) / ln M_k is at k = 6 and lies in the pinned interval',
        all(bool(exponents[k] > exponents[least]) for k in exponents if k != least)
        and bool(exponents[least] > arb(low))
        and bool(exponents[least] < arb(high)),
    )
    checker.check(
        'phi is bounded below by 2^(-43) exp(-81 pi^2 / 17) at every integer from 0 to 144',
        all(
            bool(phi(u) > arb(2) ** -43 * (-81 * arb.pi() ** 2 / 17).exp())
            for u in range(145)
        ),
    )


def check_lower_bound(checker: Checker) -> None:
    """Check 5: from a path to a lower bound for phi."""
    checker.check(
        'binomial(2l, l) (2l + 1) >= 4^l for l <= 2000',
        all(
            comb(2 * length, length) * (2 * length + 1) >= 4**length
            for length in range(BINOMIAL_END + 1)
        ),
    )
    source = Sequence(5)
    contraction, divisible, endpoint, errors = True, True, True, True
    for k, (_, path) in PATHS.items():
        # the reversed walk: states with the letter and the defect of each edge
        forward = [(1, 0, 0)]
        x = 1
        for b, d, free in path:
            x = (POWERS[b] * x + d) // 8
            forward.append((x, b, d))
            for _ in range(free):
                x = 27 * x // 8
                forward.append((x, 3, 0))
        states = [entry[0] for entry in forward][::-1]
        edges = [(entry[1], entry[2]) for entry in forward[:0:-1]]
        stop = next(i for i, n in enumerate(states) if n <= 100)
        states, edges = states[: stop + 1], edges[:stop]
        for i, (b, d) in enumerate(edges):
            contraction = contraction and 8 * states[i] == POWERS[b] * states[i + 1] + d
            contraction = contraction and 100 * states[i + 1] < 94 * states[i]
        paid = sum(1 for b, d in edges if (b, d) != (3, 0))
        error, total = Fraction(0), Fraction(0)
        i = 0
        while i < len(edges):
            if edges[i] != (3, 0):
                b, d = edges[i]
                total += abs(error)
                error = (8 * error + d) / POWERS[b]
                i += 1
                continue
            length = 0
            while i + length < len(edges) and edges[i + length] == (3, 0):
                length += 1
            start = states[i]
            divisible = divisible and start % 27**length == 0
            for trial in range(3):
                letters = [3] * length
                for _ in range(length):
                    first, second = source.below(length), source.below(length)
                    if first != second and letters[first] < 4 and letters[second] > 2:
                        letters[first] += 1
                        letters[second] -= 1
                state = start
                for letter in letters:
                    endpoint = endpoint and (8 * state) % POWERS[letter] == 0
                    state = 8 * state // POWERS[letter]
                endpoint = endpoint and state == states[i + length]
                if trial == 0:
                    for letter in letters:
                        total += abs(error)
                        error = 8 * error / POWERS[letter]
            i += length
        errors = (
            errors and total <= WINDOW * paid and abs(error) <= WINDOW and paid <= k
        )
    checker.check(
        "on every reversed stored path, each edge reads 8 n = 3^b n' + d and n' < 0.94 n above 100",
        contraction,
    )
    checker.check(
        'each free stretch of length l starts at a multiple of 3^(3 l)', divisible
    )
    checker.check(
        'with any letters of sum 3 l tried, the states stay integers and the stretch ends where it did',
        endpoint,
    )
    checker.check(
        'the errors sum to at most 44 k and the last error is at most 44 in absolute value',
        errors,
    )


def check_short_path(checker: Checker, quick: bool) -> None:
    """Check 6: from a random path to a walk of the game."""
    source = Sequence(23)
    defects, masks, legal, cost = True, True, True, True
    starts = [PATHS[k][0] for k in (5, 9, 14)] + [10**30 + 7, 3**70, 2**100 + 1]
    for start in starts:
        for _ in range(4 if quick else 20):
            letters, states, frequency = [], [start], Fraction(start)
            while frequency >= 16:
                letter = source.letter()
                letters.append(letter)
                frequency = 8 * frequency / POWERS[letter]
                states.append(
                    (2 * frequency.numerator + frequency.denominator)
                    // (2 * frequency.denominator)
                )
            frequencies = [Fraction(start)]
            for letter in letters:
                frequencies.append(8 * frequencies[-1] / POWERS[letter])
            deltas = [
                8 * states[i] - POWERS[letters[i]] * states[i + 1]
                for i in range(len(letters))
            ]
            defects = (
                defects
                and all(abs(d) <= WINDOW for d in deltas)
                and 2 <= states[-1] <= 16
            )
            for i, d in enumerate(deltas):
                if d:
                    far = max(abs(frequencies[j] - states[j]) for j in (i, i + 1))
                    masks = masks and 89 * far >= 1
            # rebuild the walk: exact stretches get threes and extreme letters
            walk_states = [states[-1]]
            paid_bound = sum(1 for d in deltas if d)
            i = len(letters)
            while i > 0:
                if deltas[i - 1]:
                    walk_states.append(states[i - 1])
                    i -= 1
                    continue
                j = i
                while j > 0 and deltas[j - 1] == 0:
                    j -= 1
                length = i - j
                surplus = sum(letters[j:i]) - 3 * length
                paid_bound += abs(surplus)
                extreme = 3 + (1 if surplus > 0 else -1)
                new = [3] * (length - abs(surplus)) + [extreme] * abs(surplus)
                state = states[j]
                inner = [state]
                for letter in new:
                    legal = legal and (8 * state) % POWERS[letter] == 0
                    state = 8 * state // POWERS[letter]
                    inner.append(state)
                legal = legal and state == states[i]
                walk_states.extend(inner[-2::-1])
                i = j
            full = launch(walk_states[0]) + walk_states[1:]
            used = walk(full)
            legal = legal and full[-1] == start and used >= 0
            cost = cost and used <= 2 + paid_bound
    checker.check(
        'the rounded states of a random path have defects at most 44 and end between 2 and 16',
        defects,
    )
    checker.check(
        'a non-zero defect has a neighbouring frequency at distance at least 1/89 from its rounded state',
        masks,
    )
    checker.check(
        'the walk built from the rounded states is legal and ends at the start', legal
    )
    checker.check('it uses at most 2 + D + sum |Delta| paid moves', cost)


def check_controls(checker: Checker) -> None:
    """Check 7: controls."""
    minus = [1]
    for _ in range(3):
        minus.append((3 * minus[-1] - 1) // 2)
    five = [5]
    for _ in range(3):
        five.append((5 * five[-1] + 1) // 2)
    checker.check(
        'for 3x - 1 from 1 and for 5x + 1 from 5, three odd steps do not give 8 (x_3 + 1) = 27 (x_0 + 1)',
        all(x % 2 for x in minus[:3] + five[:3])
        and 8 * (minus[3] + 1) != 27 * (minus[0] + 1)
        and 8 * (five[3] + 1) != 27 * (five[0] + 1),
    )
    checker.check(
        'the seed -1 is fixed with every step odd, and its shifted value is 0',
        (3 * (-1) + 1) // 2 == -1 and (-1) % 2 == 1 and -1 + 1 == 0,
    )
    seed = Fraction(1, 7)
    values = [seed]
    for _ in range(3):
        values.append((3 * values[-1] + 1) / 2)
    rounded = [max(1, round(v + 1)) for v in (values[0], values[3])]
    checker.check(
        'for the seed 1/7 three odd steps take 8/7 to 27/7, and the rounded values 1 and 4 are not joined by a free move',
        [v + 1 for v in (values[0], values[3])] == [Fraction(8, 7), Fraction(27, 7)]
        and rounded == [1, 4]
        and 8 * rounded[1] != 27 * rounded[0],
    )
    frequency = Fraction(45501, 1000)
    following = 8 * frequency / 81
    near = [round(frequency), round(following)]
    checker.check(
        'the frequencies 45.501 and 8 * 45.501 / 81 round to 46 and 4, with defect 44: the window cannot be 43',
        near == [46, 4] and 8 * near[0] - 81 * near[1] == WINDOW,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    ctx.prec = 192
    checker = Checker()
    sets = check_sets(checker, args.quick)
    check_inclusion(checker, sets, args.quick)
    check_growth(checker)
    check_transform(checker)
    check_lower_bound(checker)
    check_short_path(checker, args.quick)
    check_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
