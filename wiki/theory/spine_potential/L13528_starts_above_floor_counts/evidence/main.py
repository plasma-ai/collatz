#!/usr/bin/env python3
"""Checks for L13528 (counts of odd starts that stay above a floor).

T is the shortcut map: n/2 for even n and (3n + 1)/2 for odd n. For odd x,
y_0 = x, y_1, ... are the odd terms of its orbit, y_(i+1) = S(y_i), and
e_i = v_2(3 y_i + 1). H is the bit length of the start and M the floor.

Checks:

1. The constants. In ball arithmetic: I = 1 - H_2(3/5) = 0.0290494055...
   and c = 1 - (3/5) log2 3 = 0.0490224995...; e^(1/3) < 3/2 and
   1 + 1/(3 ln 2) < 2, the two constants of the enclosure;
   3q/5 <= (31/2)(c q - 2) at q = 194 and not at q = 193, with a positive
   slope in q; 32/(1 - 2^(I - 1)) < 66 and 33 + 124/(1 - 2^(-I)) < 6300, the
   constant of clause (d); 64 + 256 * 2^(1/40) < 325, the constant of clause
   (e). In integers: 2^55 3^24 > 5^40, which is I > 1/40, and 3^5 < 2^8,
   which is c > 1/25.
2. The entropy bound. For every q <= 1000 divisible by 5, the number of
   binary words of length q with at least 3q/5 ones is at most 2^(q H_2(3/5)),
   as the integer inequality count * 3^(3q/5) * 2^(2q/5) <= 5^q. For every bit
   length h from 8 to 14, the integers of h bits whose first h - 2 parities
   have more than 3(h - 2)/5 ones number exactly twice the words of that kind.
3. The enclosure, on every odd start of 10 to 16 bits and the floors
   2^(H // 4), 2^(H // 2) and 2^(3H // 4): for every odd w and every clock
   p <= M, at most 2 + 2^(H-1) p / M starts reach w at the clock p with
   y_i >= M for i < p. On the shells of 10 to 12 bits, for every such start
   and clock, 3^p x <= 2^s y_p and 2^s y_p (3M)^p <= 3^p x (3M + 1)^p, with
   s = e_0 + ... + e_(p-1).
4. The maxima on whole shells at the floor 2^(H // 2). A is the largest
   number of starts that reach one odd w within 3H odd steps with every odd
   term through arrival at least M. C is the largest number of starts that
   meet one forward orbit at an odd term before any of their odd terms is
   below M. The run finds (A, w) and (C, least odd term of the best orbit
   that carries a start's last high term) equal to the recorded figures at
   H = 18, 20, 21 and 22, and finds that every start has an odd term below M
   among its first 16H.
5. The blocks of clause (d), on pseudo-random odd starts of 512, 1024 and
   2048 bits with the floor 2^(H // 2). From a head z of h bits read
   q = h - 2 parities and go on to the next odd term. On every block with at
   most 3q/5 odd parities and no odd term below the floor: the new head, the
   least odd term read, has dropped by more than q/25 - 2 bits, the odd steps
   used are at most 31/2 times the drop, and the drop is positive. The first
   odd term below the floor is found after at most (31/2) H odd steps, and it
   is the one that plain iteration finds, at the same clock.

What the run cannot show: clauses (b) to (e) are asymptotic. The exponents
of clauses (d) and (e) say nothing at the sizes a program reaches: in the
shells of check 4 no start stays above the floor for 16H odd terms. The
sharpness of clause (c) rests on section 1 of the proof of L13523 and is not
tested. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13528_starts_above_floor_counts/evidence/main.py

Runtime: about half a minute. With --quick the enclosure is checked to 14
bits, the maxima at 18 bits only, and the blocks on ten starts of 512 bits.
"""

from __future__ import annotations

import random
import sys
from collections import defaultdict
from math import comb

from flint import arb, ctx

from tools import Checker, evidence_parser

RECORDED = {
    18: (1419, 7381, 2008, 2693),
    20: (4106, 3797, 6156, 1193),
    21: (8106, 3797, 12464, 1193),
    22: (7899, 3349, 16064, 4997),
}


def exponent(x: int) -> int:
    """Return the exponent of 2 in 3x + 1."""
    z = 3 * x + 1
    return (z & -z).bit_length() - 1


def syracuse(x: int) -> int:
    """Return the next odd term after the odd x."""
    return (3 * x + 1) >> exponent(x)


def check_constants(checker: Checker) -> None:
    """Check the constants of the claim and of its proof."""
    ctx.prec = 200
    two = arb(2)
    log3 = arb(3).log() / two.log()
    three_fifths, two_fifths = arb(3) / 5, arb(2) / 5
    entropy = -(
        three_fifths * three_fifths.log() + two_fifths * two_fifths.log()
    ) / two.log()
    saving = 1 - entropy
    drop = 1 - three_fifths * log3
    checker.check(
        'I = 1 - H_2(3/5) = 0.0290494055... > 1/40, and 2^55 3^24 > 5^40',
        bool(abs(saving - arb('0.0290494055')) < arb('1e-9'))
        and bool(saving > arb(1) / 40)
        and 2**55 * 3**24 > 5**40,
    )
    checker.check(
        'c = 1 - (3/5) log2 3 = 0.0490224995... > 1/25, and 3^5 < 2^8',
        bool(abs(drop - arb('0.0490224995')) < arb('1e-9'))
        and bool(drop > arb(1) / 25)
        and 3**5 < 2**8,
    )
    half_31 = arb(31) / 2
    checker.check(
        '3q/5 <= (31/2)(c q - 2) at q = 194, not at q = 193, with a positive slope in q',
        bool(three_fifths * 194 < half_31 * (drop * 194 - 2))
        and bool(three_fifths * 193 > half_31 * (drop * 193 - 2))
        and bool(half_31 * drop > three_fifths),
    )
    checker.check(
        'the enclosure: e^(1/3) < 3/2 and 1 + 1/(3 ln 2) < 2',
        bool((arb(1) / 3).exp() < arb(3) / 2)
        and bool(1 + 1 / (3 * two.log()) < 2),
    )
    checker.check(
        'clause (d): 32/(1 - 2^(I - 1)) < 66 and 33 + 124/(1 - 2^(-I)) < 6300',
        bool(32 / (1 - two ** (saving - 1)) < 66)
        and bool(33 + 124 / (1 - two ** (-saving)) < 6300),
    )
    checker.check(
        'clause (e): 64 + 256 * 2^(1/40) < 325 and 325 + 6300 <= 6700',
        bool(64 + 256 * two ** (arb(1) / 40) < 325) and 325 + 6300 <= 6700,
    )


def heavy_words(length: int) -> int:
    """Return the number of binary words of this length with more than 3/5 of ones."""
    return sum(comb(length, k) for k in range(3 * length // 5 + 1, length + 1))


def heavy_heads(bits: int) -> int:
    """Return the number of integers of this bit length with a heavy word of first parities."""
    length = bits - 2
    count = 0
    for z in range(1 << (bits - 1), 1 << bits):
        ones = 0
        y = z
        for _ in range(length):
            if y % 2:
                ones += 1
                y = (3 * y + 1) // 2
            else:
                y //= 2
        count += 5 * ones > 3 * length
    return count


def check_entropy(checker: Checker) -> None:
    """Check the entropy bound for the heavy words and the count of heavy heads."""
    good = True
    for length in range(5, 1001, 5):
        count = sum(comb(length, k) for k in range(3 * length // 5, length + 1))
        good = (
            good
            and count * 3 ** (3 * length // 5) * 2 ** (2 * length // 5) <= 5**length
        )
    checker.check(
        'words of length q <= 1000, 5 | q, with at least 3q/5 ones: at most 2^(q H_2(3/5))',
        good,
    )
    checker.check(
        'for 8 <= h <= 14 the heavy heads of h bits number twice the heavy words of length h - 2',
        all(heavy_heads(bits) == 2 * heavy_words(bits - 2) for bits in range(8, 15)),
    )


def enclosure_holds(bits: int, floor: int, products: bool) -> bool:
    """Check the bound of clause (a) on one shell and one floor."""
    cap = min(floor, 4 * bits)
    pairs: dict[tuple[int, int], int] = defaultdict(int)
    good = True
    for x in range((1 << (bits - 1)) + 1, 1 << bits, 2):
        y, clock, total = x, 0, 0
        while True:
            pairs[(y, clock)] += 1
            if products:
                value = (1 << total) * y
                good = (
                    good
                    and 3**clock * x <= value
                    and value * (3 * floor) ** clock
                    <= 3**clock * x * (3 * floor + 1) ** clock
                )
            if y < floor or clock >= cap:
                break
            e = exponent(y)
            y = (3 * y + 1) >> e
            total += e
            clock += 1
    return good and all(
        count * floor <= 2 * floor + (1 << (bits - 1)) * clock
        for (_, clock), count in pairs.items()
    )


def check_enclosure(checker: Checker, top: int) -> None:
    """Check clause (a) and the two-sided product on every start of small shells."""
    checker.check(
        f'at most 2 + 2^(H-1) p / M starts per target and clock, shells of 10 to {top} bits, three floors',
        all(
            enclosure_holds(bits, 1 << (bits * k // 4), bits <= 12)
            for bits in range(10, top + 1)
            for k in (1, 2, 3)
        ),
    )


def maxima(bits: int) -> tuple[int, int, int, int, bool]:
    """Return A with its target, C with its orbit's first mark, and whether every start falls."""
    floor = 1 << (bits // 2)
    arrivals: dict[int, int] = defaultdict(int)
    marks: dict[int, int] = defaultdict(int)
    falls = True
    for x in range((1 << (bits - 1)) + 1, 1 << bits, 2):
        y, clock, last = x, 0, x
        while y >= floor:
            if clock <= 3 * bits:
                arrivals[y] += 1
            last = y
            y = syracuse(y)
            clock += 1
        falls = falls and clock <= 16 * bits - 1
        marks[last] += 1
    a_count, a_target = max((count, -w) for w, count in arrivals.items())
    total: dict[int, int] = {}
    for start in marks:
        path = []
        y = start
        while y != 1 and y not in total:
            if y in marks:
                path.append(y)
            y = syracuse(y)
        below = total.get(y, 0)
        for mark in reversed(path):
            below += marks[mark]
            total[mark] = below
    c_count, c_head = max((count, -mark) for mark, count in total.items())
    return a_count, -a_target, c_count, -c_head, falls


def check_maxima(checker: Checker, shells: tuple[int, ...]) -> None:
    """Check the largest counts per target and per orbit against the recorded figures."""
    for bits in shells:
        a_count, a_target, c_count, c_head, falls = maxima(bits)
        checker.check(
            f'H = {bits}: A = {a_count} at w = {a_target}, C = {c_count} on the orbit'
            f' from {c_head}; every start has a low odd term among its first 16H',
            (a_count, a_target, c_count, c_head) == RECORDED[bits] and falls,
        )


def blocks_hold(x: int, floor: int) -> tuple[bool, bool, int]:
    """Run the blocks of clause (d) from x; return (inequalities hold, a heavy block met, blocks)."""
    bits = x.bit_length()
    head, used, blocks = x, 0, 0
    good = True
    while True:
        height = head.bit_length()
        length = height - 2
        y = head
        odd = []
        for _ in range(length):
            if y % 2:
                odd.append(y)
                y = (3 * y + 1) // 2
            else:
                y //= 2
        while y % 2 == 0:
            y //= 2
        odd.append(y)
        if 5 * (len(odd) - 1) > 3 * length:
            return good, True, blocks
        blocks += 1
        low = next((i for i, value in enumerate(odd) if value < floor), None)
        if low is not None:
            used += low
            y, clock = x, 0
            while y >= floor:
                y = syracuse(y)
                clock += 1
            good = good and 2 * used <= 31 * bits and (y, clock) == (odd[low], used)
            return good, False, blocks
        least = min(range(len(odd)), key=odd.__getitem__)
        fall = height - odd[least].bit_length()
        good = good and fall > 0 and 25 * fall > length - 50 and 2 * least <= 31 * fall
        used += least
        head = odd[least]


def check_blocks(checker: Checker, sizes: tuple[tuple[int, int], ...]) -> None:
    """Check the block inequalities of clause (d) on pseudo-random large starts."""
    source = random.Random(13528)
    good = True
    heavy = 0
    blocks = 0
    starts = 0
    for bits, count in sizes:
        for _ in range(count):
            x = source.getrandbits(bits - 1) | (1 << (bits - 1)) | 1
            holds, met, done = blocks_hold(x, 1 << (bits // 2))
            good = good and holds
            heavy += met
            blocks += done
            starts += 1
    checker.check(
        f'the drop, the clock and the first low odd term on {blocks} blocks of {starts} starts'
        f' ({heavy} starts met a block with more than 3q/5 odd parities)',
        good and blocks > 0 and heavy < starts,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_constants(checker)
    check_entropy(checker)
    check_enclosure(checker, 14 if args.quick else 16)
    check_maxima(checker, (18,) if args.quick else (18, 20, 21, 22))
    check_blocks(
        checker, ((512, 10),) if args.quick else ((512, 40), (1024, 20), (2048, 10))
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
