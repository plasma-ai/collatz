#!/usr/bin/env python3
"""Checks for L13522 (the counted predecessor paths and their arc bound).

The claim is checked by Lean, against an outside development, and that
check is recorded on the evidence page; this program does not run Lean. It
replays, in exact integers, the arithmetic by which the Lean file passes
from the facts of the development to the bound 2^(3i) <= y^202, and it
runs the same deduction on real orbits at a small scale.

The sizes of the blocks are b_0 and b_(j+1) = b_j + ceil(b_j / 100), with
b_0 = 16544 in the development. A block of size b has at most
hb(b) = b + floor(3b/5) steps and is entered at a value at least 16^b.

Checks:

1. The sizes. For 6000 blocks from b_0 = 16544: 101 b_j <= 100 b_(j+1);
   the sum of b_0, ..., b_(j-1) plus 100 b_0 is at most 100 b_j;
   5 hb(b_j) <= 8 b_j; and hb(b_j) + 1 <= 4 b_j.
2. The combination. For each of those blocks, with i the largest number
   of steps that can separate a value of block j from the seed (the sum of
   hb(b_0), ..., hb(b_j)): 15 (i + 1) <= 2424 b_j. With y^5 >= 2^(12 b_j)
   this is 2^(3 (i + 1)) <= y^202. The ratio 15 (i + 1) / (2424 b_j)
   tends to 1 from below, so the exponent 202 has no room in this
   argument; the least distance from 1 over the blocks is printed.
3. One inverse step. For every odd x from 3 to 20001 and every exponent
   a <= 12 with 3 dividing 2^a x - 1: the predecessor (2^a x - 1)/3 is at
   least x/2, and the accelerated map sends it to x.
4. Real orbits at a small scale. With b_0 = 4, paths are built backwards
   from a seed at least 16^(b_0), block by block, each block within its
   length and entered at a value at least 16^(b_j). On each path, forward
   from its source: the accelerated map follows the path to the seed and
   one more step reaches the target; every value has y^5 >= 2^(12 b_j) for
   its block; and 2^(3i) <= y^202 for the value y standing i steps before
   the target, the target included.
5. A control. The start 1 reaches 1 after five accelerated steps, and
   2^(3 * 5) > 1^202: without the construction the bound fails.

What the run cannot show: that the paths of the development exist in the
stated number. That is the theorem of the development, and Lean checks it.
The program reads no input and writes no file. Exit status 0 means every
check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def accel(x: int) -> int:
    """Return the accelerated map at x: (3x + 1) divided by its power of 2."""
    y = 3 * x + 1
    return y >> ((y & -y).bit_length() - 1)


def next_size(b: int) -> int:
    """Return the size of the block after a block of size b."""
    return b + (b + 99) // 100


def hb(b: int) -> int:
    """Return the largest number of steps of a block of size b."""
    return b + 3 * b // 5


def check_sizes(checker: Checker, blocks: int) -> None:
    """Check the facts on the sizes and the combination that gives the bound."""
    sizes = [16544]
    while len(sizes) < blocks + 1:
        sizes.append(next_size(sizes[-1]))
    growth = all(101 * sizes[j] <= 100 * sizes[j + 1] for j in range(blocks))
    total = 0
    sums = True
    lengths = True
    for j in range(blocks):
        sums = sums and total + 100 * sizes[0] <= 100 * sizes[j]
        lengths = (
            lengths
            and 5 * hb(sizes[j]) <= 8 * sizes[j]
            and hb(sizes[j]) + 1 <= 4 * sizes[j]
        )
        total += sizes[j]
    checker.check(f'for {blocks} blocks: 101 b_j <= 100 b_(j+1)', growth)
    checker.check('the sum of the earlier sizes plus 100 b_0 is at most 100 b_j', sums)
    checker.check('5 hb(b_j) <= 8 b_j and hb(b_j) + 1 <= 4 b_j', lengths)
    steps = 0
    good = True
    worst = Fraction(0)
    for j in range(blocks):
        steps += hb(sizes[j])
        good = good and 15 * (steps + 1) <= 2424 * sizes[j]
        worst = max(worst, Fraction(15 * (steps + 1), 2424 * sizes[j]))
    checker.check(
        '15 (i + 1) <= 2424 b_j at the last step of every block'
        f' (the ratio stays below 1 by at least {float(1 - worst):.3e})',
        good and worst < 1,
    )


def check_inverse_step(checker: Checker) -> None:
    """Check one inverse step: it loses at most a factor 2 and the map undoes it."""
    good = True
    count = 0
    for x in range(3, 20002, 2):
        for a in range(1, 13):
            if (2**a * x - 1) % 3:
                continue
            m = (2**a * x - 1) // 3
            good = good and 2 * m >= x and accel(m) == x
            count += 1
    checker.check(
        f'{count} inverse steps: the predecessor is at least x/2 and maps to x', good
    )


def build_path(
    rng: random.Random, blocks: int
) -> tuple[int, list[int], list[int], list[int]] | None:
    """Return a target, a path from the seed backwards, the block of each value, and the sizes.

    The path is the list of values from the seed to the source. Each block of
    size b has at most hb(b) inverse steps and starts at a value at least
    16^b: the seed for the first block, and for each later block the value at
    which the block before it ends. A value is assigned to the block whose
    step produced it, and the seed to the first block.
    """
    b = 4
    target = rng.choice([1, 5, 7, 11, 13, 17, 19, 23, 25, 29])
    seed = None
    for a in range(4 * b + 2, 4 * b + 40):
        if (2**a * target - 1) % 3 == 0:
            candidate = (2**a * target - 1) // 3
            if candidate % 3 and candidate >= 16**b:
                seed = candidate
                break
    if seed is None:
        return None
    path = [seed]
    block_of = [0]
    sizes = [b]
    for j in range(blocks):
        size = sizes[j]
        following = next_size(size)
        length = rng.randint(1, hb(size))
        for step in range(length):
            x = path[-1]
            last = step == length - 1
            choices = []
            for a in range(1, 9):
                if (2**a * x - 1) % 3:
                    continue
                m = (2**a * x - 1) // 3
                if m % 3 == 0:
                    continue
                choices.append(m)
            if last:
                choices = [m for m in choices if m >= 16**following]
            if not choices:
                return None
            path.append(rng.choice(choices))
            block_of.append(j)
        sizes.append(following)
    return target, path, block_of, sizes


def check_orbits(checker: Checker, quick: bool) -> None:
    """Check the deduction on real orbits built block by block at a small scale."""
    rng = random.Random(13522)
    wanted = 40 if quick else 300
    paths = 0
    values = 0
    forward = True
    block_bound = True
    arc_bound = True
    while paths < wanted:
        built = build_path(rng, rng.randint(1, 12))
        if built is None:
            continue
        target, path, block_of, sizes = built
        paths += 1
        length = len(path) - 1
        x = path[-1]
        for s in range(length + 2):
            before_end = length + 1 - s
            if s <= length:
                expected = path[length - s]
                block = block_of[length - s]
                block_bound = block_bound and expected**5 >= 2 ** (12 * sizes[block])
            else:
                expected = target
            forward = forward and x == expected
            arc_bound = arc_bound and 2 ** (3 * before_end) <= x**202
            values += 1
            x = accel(x)
    checker.check(
        f'{paths} paths: the accelerated map follows each path to its target', forward
    )
    checker.check('every value y of a block of size b has y^5 >= 2^(12 b)', block_bound)
    checker.check(
        f'{values} values: 2^(3i) <= y^202 at i steps before the target', arc_bound
    )


def check_control(checker: Checker) -> None:
    """Check that the bound fails on a path that is not one of the construction."""
    x = 1
    for _ in range(5):
        x = accel(x)
    checker.check(
        'control: 1 reaches 1 after five steps and 2^15 > 1^202',
        x == 1 and 2**15 > 1**202,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_sizes(checker, 600 if args.quick else 6000)
    check_inverse_step(checker)
    check_orbits(checker, args.quick)
    check_control(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
