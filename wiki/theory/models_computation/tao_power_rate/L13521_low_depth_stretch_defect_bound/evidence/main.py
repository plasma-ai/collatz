#!/usr/bin/env python3
"""Checks for L13521 (stretches with few defects at low depth).

T is the shortcut map: x/2 for even x and (3x + 1)/2 for odd x. With
u = x + 5, a block from x is 110 when x = 3 mod 8, 10 when x = 1 mod 4 and
0 when x is even; no block starts at x = 7 mod 8. The defects of a stretch
are its blocks 10 and 0.

Checks:

1. The table of blocks. For every x below 40000 that is not 7 modulo 8:
   the steps of its block have the stated parities, and the value of u
   after the block is 9u/8, (3u + 6)/4 or (u + 5)/2.
2. The change of variable and the chain. For every start below 20000 and
   for 4000 starts of the form 8^s c - 5, the stretch is followed to its
   end or for at most 400 blocks. With k_1 and k_0 its numbers of blocks
   10 and 0 and Y_i as on the card: a block 110 gives 8 Y_i = 9 Y_(i-1); a
   block 10 or 0 adds the stated integer, which is at most 6 * 4^k; the
   values z_r at the blocks 110 satisfy 8 z_r = 9 z_(r-1) + 9 delta_r with
   0 <= delta_r <= 6k 4^k; at most k of the delta_r are not zero; and the
   number of steps is 3f + 2 k_1 + k_0.
3. The case without defects. A stretch that begins with s blocks 110 has
   8^s dividing x_0 + 5; for x_0 = 8^s c - 5 with c odd, the run has
   exactly s blocks and ends at 9^s c - 5.

What the run cannot show: the bound of the claim. Its constant comes from
a finiteness theorem and is not effective, so no finite computation tests
it. The run checks the identities by which the claim is reduced to clause
(a) of L13511. All arithmetic is exact. The program reads no input and
writes no file. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import sys

from tools import Checker, evidence_parser

LIMIT = 400


def step(x: int) -> int:
    """Return T(x)."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def block(x: int) -> str | None:
    """Return the block that starts at x, or None at 7 modulo 8."""
    if x % 2 == 0:
        return '0'
    if x % 4 == 1:
        return '10'
    return '110' if x % 8 == 3 else None


def after(x: int, word: str) -> tuple[int, bool]:
    """Follow the steps of a block; return the end and whether the parities are those of the word."""
    parities = True
    for letter in word:
        parities = parities and x % 2 == int(letter)
        x = step(x)
    return x, parities


def stretch(start: int) -> tuple[list[str], list[int]]:
    """Return the blocks of the stretch from a start and the values of u at its block boundaries."""
    words, values, x = [], [start + 5], start
    while len(words) < LIMIT:
        word = block(x)
        if word is None:
            break
        x, _ = after(x, word)
        words.append(word)
        values.append(x + 5)
    return words, values


def check_blocks(checker: Checker) -> None:
    """Check 1: the table of blocks."""
    good = True
    for x in range(1, 40000):
        word = block(x)
        if word is None:
            good = good and x % 8 == 7
            continue
        end, parities = after(x, word)
        u = x + 5
        target = {'110': (9 * u, 8), '10': (3 * u + 6, 4), '0': (u + 5, 2)}[word]
        good = (
            good
            and parities
            and target[0] % target[1] == 0
            and end + 5 == target[0] // target[1]
        )
    checker.check(
        'each block has its parities and sends u to 9u/8, (3u + 6)/4 or (u + 5)/2', good
    )


def chain(start: int) -> tuple[bool, int, int]:
    """Check the change of variable on one stretch; return the result, its defects and its blocks 110."""
    words, values = stretch(start)
    tens, zeros = words.count('10'), words.count('0')
    k = tens + zeros
    good = True
    j_ten = j_zero = 0
    current = 3**tens * values[0]
    links, last, pending, nonzero = 0, current, 0, 0
    for index, word in enumerate(words, start=1):
        if word == '110':
            following = 3 ** (tens - j_ten) * 4**j_ten * 2**j_zero * values[index]
            good = good and 8 * following == 9 * current
            good = (
                good
                and 8 * following == 9 * last + 9 * pending
                and 0 <= pending <= 6 * k * 4**k
            )
            nonzero += pending != 0
            links, last, pending = links + 1, following, 0
        else:
            if word == '10':
                jump = 6 * 3 ** (tens - j_ten - 1) * 4**j_ten * 2**j_zero
                j_ten += 1
            else:
                jump = 5 * 3 ** (tens - j_ten) * 4**j_ten * 2**j_zero
                j_zero += 1
            following = 3 ** (tens - j_ten) * 4**j_ten * 2**j_zero * values[index]
            good = good and following == current + jump and 0 < jump <= 6 * 4**k
            pending += jump
        current = following
    good = good and nonzero <= k
    steps = sum(len(word) for word in words)
    good = good and steps == 3 * links + 2 * tens + zeros
    return good, k, links


def check_chain(checker: Checker, quick: bool) -> None:
    """Check 2: the change of variable and the chain."""
    good, count, most, longest = True, 0, 0, 0
    starts = list(range(1, 5000 if quick else 20000))
    for s in range(1, 41):
        starts.extend(8**s * c - 5 for c in range(1, 26 if quick else 101))
    for start in starts:
        result, k, links = chain(start)
        good = good and result
        count += 1
        most, longest = max(most, k), max(longest, links)
    checker.check(
        f'the identities of the change of variable and of the chain hold on {count} stretches'
        f' (up to {most} defects and {longest} blocks 110)',
        good,
    )


def check_free(checker: Checker) -> None:
    """Check 3: runs of blocks 110 without defects."""
    good = True
    for start in range(3, 60000, 8):
        words, values = stretch(start)
        run = next((i for i, word in enumerate(words) if word != '110'), len(words))
        good = (
            good
            and values[0] % 8**run == 0
            and values[run] == 9**run * (values[0] // 8**run)
        )
    for s in range(1, 30):
        for c in (1, 3, 5, 7, 9, 11):
            words, values = stretch(8**s * c - 5)
            run = next((i for i, word in enumerate(words) if word != '110'), len(words))
            good = good and run == s and values[s] == 9**s * c
    checker.check(
        'a run of s blocks 110 needs 8^s to divide x_0 + 5, and 8^s c - 5 with c odd gives exactly s',
        good,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_blocks(checker)
    check_chain(checker, args.quick)
    check_free(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
