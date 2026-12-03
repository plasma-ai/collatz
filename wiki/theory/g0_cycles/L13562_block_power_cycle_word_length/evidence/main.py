#!/usr/bin/env python3
"""Exact checks of the steps of the proof of L13562 on cycle words made of blocks.

Integers and fractions throughout, except the comparisons with log2 3, which
are made in floating point with a margin. The random samples use a fixed
seed.

No positive cycle of the shortcut map is known beside 1, 2, so the two
bounds of the claim cannot be met on a nontrivial cycle. The run checks the
identities on the rational fixed points of random words, the denominator
bound in a range, and the steps of section 4 on the positive cycles of
x -> x/2, (3x + c)/2, which are the cycles of the rationals x/c under the
shortcut map.

Checks:

1. Section 1, on 3000 random words (500 with --quick): (1.1) against the
   steps; (1.2); (1.3); (1.4) at a random rational; and (1.5).
2. (2.1), exactly: for 1 <= K <= 2000 (400 with --quick) and the least n
   with 2^n > 3^K, (2^n - 3^K)^10 360^10 K^133 > 2^(10 (n - 1)).
3. (2.4), on 3000 random words W = A^p F (500 with --quick) at the
   rational fixed point x of f_W: Delta(W) (Delta(A) x - rho(A)) =
   2^(|A| p) (Delta(A) rho(F) - rho(A) Delta(F)).
4. (3.1), on 3000 random words A^p H_1 B^q H_2 (500 with --quick):
   |M| < 2 * 3^S max(2^(|B| q), 3^(l q)).
5. Section 4, on the positive cycles of x -> x/2, (3x + c)/2 met from the
   starts up to 400 for the odd c prime to 3 below 200 (below 60 with
   --quick), each cut at random into at most 4 segments A^p H: with
   h(x) = log2(x + c) and rho scaled by c, (G1) at the start of each
   segment, (4.1), and the last inequality of (G4). The run prints the
   numbers of cycles and of decompositions.
6. The constants of sections 2 to 4, and the function g of the corollary.
7. Clause (c): 1 has the cycle word (10)^p (10)^q for 1 <= p, q <= 20,
   x_A = 1 for A = 10, and the integer M of (2.4) is 0 there.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13562_block_power_cycle_word_length/evidence/main.py

Runtime: about two seconds; --quick takes under a second.
"""

from __future__ import annotations

import itertools
import math
import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

SEED = 13562
ALPHA = math.log2(3)
MARGIN = 1e-9


def rho(word: str) -> int:
    """Return rho(w): 0 for the empty word, 3 rho + 2^|u| after a letter 1, unchanged after a letter 0."""
    total = 0
    for place, letter in enumerate(word):
        if letter == '1':
            total = 3 * total + 2**place
    return total


def delta(word: str) -> int:
    """Return 2^|w| - 3^k."""
    return 2 ** len(word) - 3 ** word.count('1')


def run(word: str, x: Fraction) -> Fraction:
    """Return f_w(x), by the steps of the letters."""
    for letter in word:
        x = (3 * x + 1) / 2 if letter == '1' else x / 2
    return x


def random_word(rng: random.Random, low: int, high: int) -> str:
    """Return a random word of a random length between the bounds."""
    return ''.join(rng.choice('01') for _ in range(rng.randint(low, high)))


def check_words(checker: Checker, samples: int) -> None:
    """Check the formulas of section 1 on random words."""
    rng = random.Random(SEED)
    good = True
    for _ in range(samples):
        u = random_word(rng, 0, 9)
        v = random_word(rng, 1, 9)
        w = u + v
        k = w.count('1')
        y = Fraction(rng.randint(-50, 50), rng.randint(1, 30))
        good = good and run(w, y) == (3**k * y + rho(w)) / 2 ** len(w)
        good = good and rho(w) == 3 ** v.count('1') * rho(u) + 2 ** len(u) * rho(v)
        good = good and 0 <= rho(w) <= 3 ** len(w) - 2 ** len(w) and delta(w) != 0
        good = good and delta(w) * run(w, y) - rho(w) == Fraction(3**k, 2 ** len(w)) * (delta(w) * y - rho(w))
        q = rng.randint(1, 5)
        power = v * q
        good = good and rho(power) * delta(v) == rho(v) * delta(power)
        good = good and rho(power) <= rho(v) * max(2 ** len(power), 3 ** power.count('1'))
    checker.check(
        f'section 1 on {samples} random words: (1.1) against the steps, (1.2), (1.3), (1.4) at a random'
        ' rational, and (1.5)',
        good,
    )


def check_denominator(checker: Checker, top: int) -> None:
    """Check (2.1) exactly at the least n for each K in a range."""
    good = True
    power = 1
    n = 0
    for k in range(1, top + 1):
        power *= 3
        while 2**n <= power:
            n += 1
        good = good and (2**n - power) ** 10 * 360**10 * k**133 > 2 ** (10 * (n - 1))
    checker.check(
        f'(2.1) for 1 <= K <= {top} at the least n with 2^n > 3^K: (2^n - 3^K)^10 360^10 K^133 > 2^(10 (n - 1))',
        good,
    )


def check_identity(checker: Checker, samples: int) -> None:
    """Check (2.4) at rational fixed points, and the size bound (3.1)."""
    rng = random.Random(SEED + 1)
    good = True
    for _ in range(samples):
        block = random_word(rng, 1, 5)
        p = rng.randint(1, 6)
        rest = random_word(rng, 0, 10)
        word = block * p + rest
        x = Fraction(rho(word), delta(word))
        m = delta(block) * rho(rest) - rho(block) * delta(rest)
        good = good and run(word, x) == x
        good = good and delta(word) * (delta(block) * x - rho(block)) == 2 ** (len(block) * p) * m
    checker.check(
        f'(2.4) on {samples} random words W = A^p F at the rational fixed point of f_W',
        good,
    )
    good = True
    for _ in range(samples):
        first = random_word(rng, 1, 5)
        second = random_word(rng, 1, 5)
        join_one = random_word(rng, 0, 4)
        join_two = random_word(rng, 0, 4)
        q = rng.randint(1, 8)
        rest = join_one + second * q + join_two
        m = delta(first) * rho(rest) - rho(first) * delta(rest)
        size = len(first) + len(second) + len(join_one) + len(join_two)
        peak = max(2 ** (len(second) * q), 3 ** (second.count('1') * q))
        good = good and abs(m) < 2 * 3**size * peak
    checker.check(
        f'(3.1) on {samples} random words A^p H_1 B^q H_2: |M| < 2 * 3^S max(2^(|B| q), 3^(l q))',
        good,
    )


def cycles_of(c: int, starts: int) -> list[list[int]]:
    """Return the positive cycles of x -> x/2, (3x + c)/2 met from the starts 1, ..., starts."""
    seen: set[int] = set()
    found = []
    for start in range(1, starts + 1):
        path = []
        on_path: set[int] = set()
        x = start
        while x not in seen and x not in on_path:
            on_path.add(x)
            path.append(x)
            x = (3 * x + c) // 2 if x & 1 else x // 2
        if x in on_path:
            found.append(path[path.index(x) :])
        seen |= on_path
    return found


def check_heights(checker: Checker, top: int, tries: int) -> None:
    """Check (G1), (4.1) and (G4) on the cycles of the maps with the addend c."""
    rng = random.Random(SEED + 2)
    good = True
    cycles = 0
    used = 0
    skipped = 0
    for c in range(5, top, 2):
        if c % 3 == 0:
            continue
        for cycle in cycles_of(c, 400):
            n = len(cycle)
            if n < 2:
                continue
            cycles += 1
            least = math.log2(min(cycle) + c)
            for _ in range(tries):
                turn = rng.randrange(n)
                terms = cycle[turn:] + cycle[:turn]
                word = ''.join('1' if x & 1 else '0' for x in terms)
                pieces = min(n, rng.randint(1, 4))
                cuts = [0, *sorted(rng.sample(range(1, n), pieces - 1)), n]
                theta = 1.0
                size = 0
                total = 0.0
                heights = []
                fine = True
                for left, right in itertools.pairwise(cuts):
                    segment = word[left:right]
                    a = rng.randint(1, min(4, len(segment)))
                    block = segment[:a]
                    copies = 1
                    while segment.startswith(block * (copies + 1)):
                        copies += 1
                    p = rng.randint(1, copies)
                    u = delta(block) * terms[left] - c * rho(block)
                    if u == 0:
                        fine = False
                        break
                    height = math.log2(terms[left] + c)
                    good = good and u % 2 ** (a * p) == 0 and a * p < height + ALPHA * a
                    theta *= 1 + (ALPHA - 1) * block.count('1') / a
                    size += len(segment) - a * (p - 1)
                    total += height + ALPHA * a
                    heights.append(height)
                if not fine:
                    skipped += 1
                    continue
                used += 1
                good = good and all(height <= theta * (least + 2 * size) + MARGIN for height in heights)
                good = good and n < pieces * theta * (least + 2 * size) + ALPHA * size
    print(f'  cycles of length at least 2: {cycles}; decompositions used: {used}; set aside, a point x_(A_j): {skipped}')
    checker.check(
        f'section 4 on the positive cycles of x -> x/2, (3x + c)/2 for the odd c prime to 3 below {top}, cut at'
        ' random into at most 4 segments: (G1) at each segment, (4.1), and the last inequality of (G4)',
        good and cycles >= 10 and used >= 100,
    )


def check_constants(checker: Checker) -> None:
    """Check the constants of the proof."""
    def g(t: float) -> float:
        return 0.4875 * t + 229 - 34.4 * math.log2(t)

    checker.check(
        'the constants: (1 + alpha) 13.3 < 34.4; (1 + alpha)(log2 360 + 2) < 27.2; alpha (1 + alpha) < 4.1;'
        ' alpha (alpha - 1) < 0.93; 120/ln 2 < 173.2; log2 174.2 < 7.5; g(500) > 164; g\'(500) > 0',
        (1 + ALPHA) * 13.3 < 34.4 - 1e-3
        and (1 + ALPHA) * (math.log2(360) + 2) < 27.2 - 1e-3
        and ALPHA * (1 + ALPHA) < 4.1 - 1e-3
        and ALPHA * (ALPHA - 1) < 0.93 - 1e-3
        and 120 / math.log(2) < 173.2 - 1e-3
        and math.log2(174.2) < 7.5 - 1e-3
        and g(500) > 164
        and 0.4875 - 34.4 / (500 * math.log(2)) > 0.3,
    )


def check_example(checker: Checker) -> None:
    """Check the example of clause (c)."""
    good = Fraction(rho('10'), delta('10')) == 1
    for p in range(1, 21):
        for q in range(1, 21):
            word = '10' * p + '10' * q
            x = 1
            letters = []
            for _ in word:
                letters.append('1' if x & 1 else '0')
                x = (3 * x + 1) // 2 if x & 1 else x // 2
            rest = '10' * (p - 1 + q)
            good = good and x == 1 and ''.join(letters) == word
            good = good and delta('10') * rho(rest) - rho('10') * delta(rest) == 0
    checker.check(
        'clause (c): 1 has the cycle word (10)^p (10)^q for 1 <= p, q <= 20; x_A = 1 for A = 10; and the'
        ' integer M of (2.4) is 0 there',
        good,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    samples = 500 if args.quick else 3000
    check_words(checker, samples)
    check_denominator(checker, 400 if args.quick else 2000)
    check_identity(checker, samples)
    check_heights(checker, 60 if args.quick else 200, 20 if args.quick else 60)
    check_constants(checker)
    check_example(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
