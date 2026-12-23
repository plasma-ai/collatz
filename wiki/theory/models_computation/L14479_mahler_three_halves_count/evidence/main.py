"""Verify the finite inequalities for L14479 at base 3/2.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L14479_mahler_three_halves_count/evidence/main.py

Both modes use integers and fractions, the standard library and the
repository harness. Allow a few seconds. Check the reversed forbidden
words, support and norm bound on all ordered states and the exponent.
The projection argument and the recursion for longer words are on paper.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations_with_replacement, product
from pathlib import Path

from tools import Checker, evidence_parser

NUM = 276730657
DEN = 100000000
TRANSITIONS = ((0, 1), (2, -1), (3, 4), (5, 4), (6, -1), (7, 4), (3, -1), (0, 4))


def check_language(checker: Checker) -> None:
    """Verify every transition of the suffix recognizer against its quotient."""
    patterns = ('11', '10101', '100101', '1000101', '10000101')
    prefixes = sorted(
        {w[:i] for w in patterns for i in range(len(w))}, key=lambda w: (len(w), w)
    )
    classes = dict(zip(prefixes, (0, 1, 2, 3, 4, 5, 4, 6, 7, 4, 6, 4, 6, 6), strict=True))
    for prefix, state in classes.items():
        for bit in (0, 1):
            word = prefix + str(bit)
            suffix = max((v for v in prefixes if word.endswith(v)), key=len)
            target = -1 if word.endswith(patterns) else classes[suffix]
            checker.check(f'from {prefix!r} on {bit}', target == TRANSITIONS[state][bit])


def bounds(n: Fraction) -> tuple[Fraction, Fraction]:
    """Bound ln n for n >= 1 by the odd series with a geometric tail."""
    t = (n - 1) / (n + 1)
    lower = sum((2 * t**i / i for i in range(1, 41, 2)), Fraction())
    return lower, lower + 2 * t**41 / (41 * (1 - t**2))


def main() -> int:
    """Expand the witness and test every ordered coordinate."""
    evidence_parser('Check the fourfold count for Mahler numbers.').parse_args()
    checker = Checker()
    check_language(checker)
    log_two, _ = bounds(Fraction(2))
    _, log_three = bounds(Fraction(3))
    _, log_rate = bounds(Fraction(NUM, DEN))
    checker.check(
        'strict exponent margin',
        log_rate < Fraction(498914, 1000000) * (4 * log_two - 2 * log_three / 3),
    )

    pairs = list(combinations_with_replacement(range(8), 2))
    rows = list(combinations_with_replacement(pairs, 2))
    lines = (Path(__file__).parent / 'assets' / 'vector.txt').read_text().splitlines()
    data = [list(map(int, line.split())) for line in lines]
    checker.check('vector dimensions', len(data) == 666 and all(len(v) == 9 for v in data))
    compact = dict(zip(rows, data, strict=True))
    vectors = {}
    for a, b, c, d in product(range(8), repeat=4):
        left = (min(a, b), max(a, b))
        right = (min(c, d), max(c, d))
        if left <= right:
            vectors[a, b, c, d] = compact[left, right]
        else:
            vectors[a, b, c, d] = [compact[right, left][-w % 9] for w in range(9)]

    # At length two the normalized value of bits read in order a,b is a + 6b.
    values = []
    for edges in TRANSITIONS:
        values.append(
            [
                a + 6 * b
                for a, child in enumerate(edges)
                if child >= 0
                for b in (0, 1)
                if TRANSITIONS[child][b] >= 0
            ]
        )
    checked = 0
    unsupported = 0
    failed = 0
    for states, vector in vectors.items():
        support = {
            (a + b - c - d) % 9 for a, b, c, d in product(*(values[s] for s in states))
        }
        for w, v in enumerate(vector):
            unsupported += int(v < 0 or (v > 0) != (w in support))
        sums = [[0, 0, 0] for _ in range(9)]
        for bits in product(range(2), repeat=4):
            target = tuple(TRANSITIONS[s][b] for s, b in zip(states, bits, strict=True))
            if -1 in target:
                continue
            a, b, c, d = bits
            digit = a + b - c - d
            for t in range(9):
                w = (3 * t + digit % 3) % 9
                index = (2 * t - 2 * (digit // 3)) % 9
                sums[w][t // 3] += vectors[target][index]
        for v, row in zip(vector, sums, strict=True):
            failed += int(DEN**3 * sum(x**3 for x in row) > (NUM * v) ** 3)
            checked += 1
    checker.check('ordered coordinates', checked == 36864)
    checker.check('support mismatches', unsupported == 0, str(unsupported))
    checker.check('cube violations', failed == 0, str(failed))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
