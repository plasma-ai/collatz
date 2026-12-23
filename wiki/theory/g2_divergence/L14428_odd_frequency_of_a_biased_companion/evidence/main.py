"""Compute the clipped three-wait bound for L14428.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/evidence/main.py
Allow several seconds. Only the standard library and repository tools
are needed. Both modes tabulate all odd 12-bit offsets at 1024 levels
using exact integers scaled by powers of four. Full mode also replays
a maximizing offset at each level by branching on the input parity.
Use --quick to omit that replay. The correction for clipping and the
probability estimates require the proof.
"""

from __future__ import annotations

from array import array
from fractions import Fraction

from tools import Checker, evidence_parser

BITS = 12
PERIOD = 1 << (BITS - 2)
MOVES = 3
UNIT = 4**MOVES


def leaf_values() -> list[list[int]]:
    """Return 4^3 times the zero-precision bound for each move budget and level."""
    waits = []
    for j in range(PERIOD):
        valuation = BITS if j == 0 else 1 if j % 2 else 1 + (j & -j).bit_length()
        waits.append(3 + valuation)
    following = [
        Fraction(max(3 * waits[(j + 1) % PERIOD] + j % 2, 3 * (j % 2) + waits[j - 1]), 4)
        for j in range(PERIOD)
    ]

    leaves = []
    future = [Fraction(0)] * PERIOD
    for s in range(MOVES + 1):
        scaled = [UNIT * (w + e) for w, e in zip(waits, future, strict=True)]
        if any(value.denominator != 1 for value in scaled):
            raise ArithmeticError('Inexact leaf scale')
        leaves.append([value.numerator for value in scaled])
        if s < MOVES:
            future = [
                following[j] + (3 * future[(j + 1) % PERIOD] + future[j - 1]) / 4
                for j in range(PERIOD)
            ]
    return leaves


def row(
    previous: list[list[array]], s: int, j: int, h: int,
) -> array:
    """Build one level at h bits from the h-1 bit rows."""
    size = 1 << (h - 1)
    shift = (pow(3, j, 2 * size) - 1) // 2
    scale = UNIT * 4**h
    values = array('Q', [0]) * (2 * size)

    # At E = 2z the current bit agrees and contributes one.
    same = previous[s][j]
    for z in range(size):
        values[2 * z] = scale + 3 * same[3 * z % size] + same[(z + shift) % size]

    # At E = 2z + 1 either stop at zero budget or spend one move.
    if s:
        up = previous[s - 1][(j + 1) % PERIOD]
        down = previous[s - 1][j - 1]
        for z in range(size):
            values[2 * z + 1] = 3 * up[3 * (z + shift + 1) % size] + down[z]
    return values


def replay(leaves: list[list[int]], s: int, j: int, error: int, h: int) -> int:
    """Use the shifted shortcut identity on a signed level until the leaves."""
    if not h:
        return leaves[s][j % PERIOD]
    if not s and error % 2:
        return 0
    total = 0
    for x in (0, 1):
        y = (x + error) % 2
        level = j + x - y
        twice = 3**x * error + pow(3, level, 1 << h) * (1 - y) - (1 - x)
        if twice % 2:
            raise ArithmeticError('Nonintegral successor')
        successor = twice // 2 % (1 << (h - 1))
        value = replay(leaves, s - (x != y), level, successor, h - 1)
        if x == y:
            value += UNIT * 4 ** (h - 1)
        total += (1 + 2 * x) * value
    return total


def main() -> int:
    """Check the full maximum sum and the resulting rational ceiling."""
    args = evidence_parser('Clipped three-wait table for L14428').parse_args()
    checker = Checker()
    checker.check('Level period', pow(3, PERIOD, 2**BITS) == 1)
    leaves = leaf_values()
    table = [[array('Q', [value]) for value in layer] for layer in leaves]
    for h in range(1, BITS):
        table = [
            [row(table, s, j, h) for j in range(PERIOD)]
            for s in range(MOVES + 1)
        ]

    total = states = matches = 0
    for j in range(PERIOD):
        odd = row(table, MOVES, j, BITS)[1::2]
        best = max(odd)
        states += len(odd)
        total += best
        if not args.quick:
            signed = j if j < PERIOD // 2 else j - PERIOD
            error = 2 * odd.index(best) + 1
            matches += replay(leaves, MOVES, signed, error, BITS) == best

    checker.check('Odd starting states', states == 2_097_152, str(states))
    if not args.quick:
        checker.check('Direct maximizing replays', matches == 1024, str(matches))
    checker.check('Sum at scale 4^15', total == 9_728_785_360_960, str(total))
    mean = Fraction(total, MOVES * PERIOD * 4 ** (BITS + MOVES))
    bound = mean + Fraction(1, 1024)
    rate = Fraction(3, 4) - 1 / (2 * (1 + bound))
    checker.check('Clipped mean', mean == Fraction(152012271265, 51539607552))
    checker.check('Corrected mean bound', bound == Fraction(152062602913, 51539607552))
    checker.check('Odd frequency bound', rate == Fraction(507727416291, 814408841860))
    checker.check('Contraction', rate < Fraction(623431, 10**6) < Fraction(5, 8))
    print(f'{states} states, scaled sum {total}, odd frequency bound {rate}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
