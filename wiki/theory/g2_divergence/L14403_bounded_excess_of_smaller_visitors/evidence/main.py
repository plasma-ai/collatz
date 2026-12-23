"""Check the three finite tables for the constrained affine merger.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/evidence/main.py
Allow several seconds. Python integers and small NumPy integer arrays
suffice. No input files are required. Both modes construct all three
tables. Full mode also replays all 65,227 base words on positive pairs.
The optional --quick skips those replays. The unbounded exponent,
exceptional residue and escape arguments require the proof.
"""

from __future__ import annotations

from collections import deque

import numpy as np

from tools import Checker, evidence_parser, t_step, word_affine

# Each pair of entries gives the next state on 0 and 1. A negative entry forbids it.
NEXT = ((-1, 1), (-1, 2), (0, 3), (4, 3), (-1, 5), (0, 2))
BANDS = {7: (8, 94), 8: (5, 98), 9: (4, 96)}


def replay(e: int, d: int, word: tuple[int, ...]) -> bool:
    """Check the actual pair, the growth and the run rule without the table."""
    count, offset = word_affine(word)
    modulus = 1 << len(word)
    origin = -offset * pow(3**count, -1, modulus) % modulus
    x, y = origin, 3**e * origin + d
    last = run = gap = 0
    for bit in word:
        if x % 2 != bit:
            return False
        if bit:
            run += 1
        else:
            if not (run >= 2 or (run == 1 and last >= 3)):
                return False
            last, run = run, 0
        gap += bit - y % 2
        x, y = t_step(x), t_step(y)
        if x <= origin:
            return False
    return origin > 0 and gap == e and x == y


def check_bases(checker: Checker, *, quick: bool) -> None:
    """Search backwards in (exponent, uncentered offset, language state)."""
    reverse: list[list[tuple[int, int]]] = [[] for _ in NEXT]
    for state, row in enumerate(NEXT):
        for x, target in enumerate(row):
            if target >= 0:
                reverse[target].append((state, x))

    # Store length and first bit, using zero for an unreached positive exponent.
    paths = [[bytearray(14 * 3**e) for _ in NEXT] for e in range(10)]
    queue = deque((0, 0, state) for state in range(len(NEXT)))
    while queue:
        e, d, state = queue.popleft()
        length = paths[e][state][d] // 2
        if length == 86:
            break
        for before, x in reverse[state]:
            for y in (0, 1):
                old = e + x - y
                z, remainder = divmod(2 * d + 3**e * x - y, 3**y)
                if remainder or not 1 <= old <= 9 or not 0 <= z < 14 * 3**old:
                    continue
                if not paths[old][before][z]:
                    paths[old][before][z] = 2 * (length + 1) + x
                    queue.append((old, z, before))

    for e, (lower, upper) in BANDS.items():
        p = 3**e
        lengths = []
        for c in range((lower * p + 39) // 40, (upper * p + 39) // 40):
            d = p - 1 + c
            length = paths[e][0][d] // 2
            if not length:
                checker.check(f'Unreached base at E={e}, C={c}', False)
                return
            lengths.append(length)
            if quick:
                continue

            # Follow the stored first bits in the forward affine relation.
            level, z, state = e, d, 0
            bits = []
            for _ in range(length):
                x = paths[level][state][z] % 2
                bits.append(x)
                state = NEXT[state][x]
                y = (x + z) % 2
                level += y - x
                z = (3**y * z + y - 3**level * x) // 2
            if (level, z) != (0, 0) or not replay(e, d, tuple(bits)):
                checker.check(f'Invalid base word at E={e}, C={c}', False)
                return
        result = len(lengths), max(lengths)
        checker.check(
            f'Base E={e}, number and maximum length {result}',
            result == {7: (4702, 62), 8: (15254, 41), 9: (45271, 86)}[e],
        )


def check_cells(checker: Checker, *, bridge: bool) -> None:
    """Propagate wins for each allowed bit against every rounded successor."""
    # The level is E in the bridge and the drop from the initial E otherwise.
    # An array at (level, power residue) has axes state, C residue and cell.
    levels = range(7, 18) if bridge else range(7)
    powers = [pow(3, e, 32) for e in range(8)]
    wins = {}
    for level in levels:
        for p in [pow(3, level, 32)] if bridge else powers:
            table = np.zeros((6, 32, 280), dtype=bool)
            if bridge and level in BANDS:
                lo, hi = BANDS[level]
                table[:, :, lo:hi] = True
            if not bridge and level > 0:
                table[:, :, 5:50] = True
            wins[level, p] = table

    # Split the offsets by parity so that E' is common to each array slice.
    cells = np.arange(280, dtype=np.int64)
    actions = []
    for x in (0, 1):
        low = (3**x * cells - 40 * (1 - x)) // 2
        high = (3**x * (cells + 1) - 40 * (1 - x)) // 2
        keep = (low >= 0) & (high < 280)
        bounds = low[keep], high[keep]
        for level, p in wins:
            if bridge and level == 7:
                continue
            for parity in (0, 1):
                y = (x + parity) % 2
                target = level + (y - x if bridge else x - y)
                power = p * pow(3, y - x, 32) % 32
                if (target, power) not in wins:
                    continue
                c = np.arange(parity, 32, 2, dtype=np.int64)
                residue = (3**y * (c + 1 - y - (1 - x) * p) // 2) % 16
                actions.append(
                    ((level, p), (target, power), x, parity, residue, keep, bounds)
                )

    for _ in range(26 if bridge else 17):
        new = {key: table.copy() for key, table in wins.items()}
        for key, target, x, parity, residue, keep, (lo, hi) in actions:
            # Both lifts and all cells in each inclusive interval of size at most 3.
            for state, row in enumerate(NEXT):
                if row[x] < 0:
                    continue
                table = wins[target][row[x]]
                both = table[residue] & table[residue + 16]
                good = both[:, lo] & both[:, hi] & both[:, (lo + hi) // 2]
                new[key][state, parity::2][:, keep] |= good
        wins = new

    if bridge:
        result = np.stack([wins[e, pow(3, e, 32)][0, :, 5:50] for e in range(8, 14)])
        checker.check('Bridge at 26 steps', result.size == 8640 and bool(result.all()))
    else:
        result = np.stack([wins[0, p][0, :, 5:50] for p in powers])
        required = np.ones_like(result)
        required[0, 0] = False
        checker.check(
            'Drop at 17 steps, 11475 wins and 45 exceptions',
            len(set(powers)) == 8
            and int(required.sum()) == 11475
            and np.array_equal(result, required),
        )


def main() -> int:
    """Check the merger tables and the strict slope margin."""
    args = evidence_parser('Check the constrained affine merger.').parse_args()
    checker = Checker()
    check_bases(checker, quick=args.quick)
    check_cells(checker, bridge=True)
    check_cells(checker, bridge=False)
    checker.check('Deadline for the reference word', 3**75 < 2**119)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
