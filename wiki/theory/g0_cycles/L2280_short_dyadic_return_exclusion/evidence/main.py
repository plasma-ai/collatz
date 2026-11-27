"""Exact author checks for L2280; the uniform proof is noncomputational.

From the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2280_short_dyadic_return_exclusion/evidence/main.py
Uses integers, Fraction, and tools.Checker. Runtime is seconds. No files are
read or written; finite word checks cover block lengths 2 through 12 only.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

BLOCKS = ((1, 2), (1, 1, 3))


def valuation(n: int) -> int:
    """Return the exact exponent of two in a positive integer."""
    if n <= 0:
        raise ValueError('positive valuation input required')
    return (n & -n).bit_length() - 1


def affine(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Compose a literal positive exponent word."""
    carry, total = 0, 0
    for exponent in word:
        carry = 3 * carry + (1 << total)
        total += exponent
    return len(word), total, carry


def cycle(blocks: tuple[int, ...]) -> tuple[int, int, list[Fraction]]:
    """Reconstruct the rational fixed point and every block endpoint."""
    word = sum((BLOCKS[b] for b in blocks), ())
    length, total, carry = affine(word)
    conductor = (1 << total) - 3**length
    x = Fraction(carry, conductor)
    values = []
    for b in blocks:
        values.append(x)
        k, e, rho = affine(BLOCKS[b])
        x = (3**k * x + rho) / (1 << e)
    if x != values[0]:
        raise ValueError('affine closure failed')
    return conductor, carry, values


def finite_words(checker: Checker) -> None:
    """Countertest separation and carry gcds on the declared finite grid."""
    counts = [0, 0, 0]
    gcd_values = set()
    for n in range(2, 13):
        for blocks in product((0, 1), repeat=n):
            if 0 not in blocks or 1 not in blocks:
                continue
            conductor, carry, values = cycle(blocks)
            if conductor <= 0:
                continue
            counts[0] += 1
            if 4 * min(values) - 3 * max(values) <= Fraction(1, 2):
                continue
            counts[1] += 1
            if len(set(values)) != n:
                continue
            counts[2] += 1
            ordered = sorted(range(n), key=values.__getitem__)
            rank = {i: j for j, i in enumerate(ordered)}
            t = blocks.count(1)
            checker.check('separated primitive word: coprime', gcd(n, t) == 1)
            checker.check('separated primitive word: rank rotation',
                          all(rank[(i + 1) % n] == (rank[i] + t) % n for i in range(n)))
            common = gcd(conductor, carry)
            gcd_values.add(common)
            checker.check('separated primitive word: carry gcd', 11 % common == 0)
            checker.check('separated primitive word: nonintegral',
                          all(x.denominator > 1 for x in values))
    checker.check('finite enumeration coverage', counts == [6135, 270, 227])
    checker.check('both gcd outcomes exercised', gcd_values == {1, 11})
    checker.check('P affine row', affine(BLOCKS[0]) == (2, 3, 5))
    checker.check('Q affine row', affine(BLOCKS[1]) == (3, 5, 19))
    checker.check('PQ carry', affine(BLOCKS[0] + BLOCKS[1]) == (5, 8, 287))
    checker.check('QP carry', affine(BLOCKS[1] + BLOCKS[0]) == (5, 8, 331))


def is_hole(x: int, H: int) -> bool:
    """Test the literal old-hole predicate."""
    b = 1 << H
    return b <= x < 2 * b and x % 4 == 3 and 3 * x + 1 >= 4 * b


def returns(checker: Checker) -> None:
    """Check exact short returns and a full-return order counterexample."""
    rows = (
        (4, (27, 41, 31), (1, 2)),
        (5, (55, 83, 125, 47), (1, 1, 3)),
        (7, (187, 281, 211), (1, 2)),
        (7, (211, 317, 119, 179), (1, 3, 1)),
        (7, (215, 323, 485, 91, 137, 103, 155, 233, 175),
         (1, 1, 4, 1, 2, 1, 1, 2)),
    )
    for H, path, word in rows:
        checker.check('return endpoint holes', is_hole(path[0], H) and is_hole(path[-1], H))
        checker.check('first return', all(not is_hole(x, H) for x in path[1:-1]))
        checker.check('no larger-scale exit', max(path) < 1 << (H + 2))
        checker.check('word coverage', len(word) + 1 == len(path))
        for x, y, exponent in zip(path, path[1:], word, strict=False):
            n = 3 * x + 1
            checker.check('exact exponent', valuation(n) == exponent)
            checker.check('literal successor', n == (1 << exponent) * y)
    targets = (211, 179, 175)
    checker.check('two circular descents',
                  sum(targets[i] > targets[(i + 1) % 3] for i in range(3)) == 2)
    checker.check('order witness prime to three',
                  all(x % 3 for _, path, _ in rows[2:] for x in path))


def rational_overlap(checker: Checker) -> None:
    """Retain the failure of the real-only input separation."""
    _, _, values = cycle((0, 0, 1, 1))
    checker.check('PPQQ exact values',
                  values == [Fraction(n, 6487) for n in (133709, 154477, 177841, 153905)])
    margin = 4 * min(values) - 3 * max(values)
    checker.check('real spread does not give integer separation', margin == Fraction(101, 499))
    ordered = sorted(range(4), key=values.__getitem__)
    rank = {i: j for j, i in enumerate(ordered)}
    checker.check('PPQQ is not the claimed rotation',
                  any(rank[(i + 1) % 4] != (rank[i] + 2) % 4 for i in range(4)))


def normalized(u: int, H: int, q: int, c: int) -> int | None:
    """Evaluate the literal annulus map with its own normalization."""
    n = q * u + c * (u & -u)
    if n <= 0:
        return None
    d = n.bit_length() - 1 - H
    if d < 0 or n % (1 << d):
        return None
    return n >> d


def controls(checker: Checker) -> None:
    """Preserve every specified integer control in the exact annulus model."""
    for q, c, states in (
        (3, 1, (1,)),
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
    ):
        H = max(states).bit_length() - 1
        placed = [x << (H + 1 - x.bit_length()) for x in states]
        for i, x in enumerate(states):
            n = q * x + c
            checker.check('odd control cycle', n >> valuation(n) == states[(i + 1) % len(states)])
            checker.check('literal normalized control cycle',
                          normalized(placed[i], H, q, c) == placed[(i + 1) % len(states)])


def main() -> int:
    """Run all finite author checks and propagate failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    finite_words(checker)
    returns(checker)
    rational_overlap(checker)
    controls(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
