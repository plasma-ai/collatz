"""Check the mixed return floor in L14462.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns/evidence/main.py

Both modes use integer arithmetic and the repository checker.
The proof supplies the residue recursions and the infinite tails.
"""

from __future__ import annotations

from bisect import bisect_left
from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


@cache
def future(r: int) -> list[int]:
    """Possible ordinary inputs modulo 2^r."""
    if r <= 16:
        return [0]
    residues = [0]
    modulus = 2**r
    for t in range(11, r - 5):
        scale = 2 ** (t + 5) * pow(3, -t, modulus)
        residues.extend(scale * (8 * v - 1) % modulus for v in future(r - t - 8))
    return residues


@cache
def past(r: int) -> list[int]:
    """Possible ordinary outputs modulo 3^r."""
    modulus = 3**r
    intercept = pow(8, -1, modulus)
    residues = [intercept]
    for t in range(11, r):
        scale = 3**t * pow(2, -t - 8, modulus)
        residues.extend((intercept + scale * v) % modulus for v in past(r - t))
    return residues


def survivors(u: int) -> int:
    """Count completed ordinary returns up to a fixed cutoff."""
    for step in range(10):
        t = (u & -u).bit_length() - 6
        if t < 11:
            return step
        numerator = 3**t * (u >> (t + 5)) + 1
        if numerator % 8:
            return step
        u = numerator // 8
    return 10


def main() -> int:
    """Check both lists and every small representative of a compatible pair."""
    evidence_parser('Check the mixed return floor.').parse_args()
    checker = Checker()
    a, b = 2**105, 3**70
    modulus = a * b
    left = b * pow(b, -1, a)
    right = a * pow(a, -1, b)
    binary = sorted(x * left % modulus for x in future(105))
    ternary = sorted(y * right % modulus for y in past(70))
    checker.check('future residues', len(binary) == len(set(binary)) == 84549)
    checker.check('past residues', len(ternary) == len(set(ternary)) == 45838)
    doubled = ternary + [y + modulus for y in ternary]
    counts = [0] * 11
    for x in binary:
        lo = modulus - x
        start = bisect_left(doubled, lo + 1)
        stop = bisect_left(doubled, lo + 2**200 + 1)
        for i in range(start, stop):
            counts[survivors(doubled[i] - lo)] += 1
    checker.check('return counts', counts == [1, 107, 2645, 19972, 34328, 3367] + [0] * 5)
    ratio = Fraction(119, 100)
    checker.check('geometric bound', ratio**10 * (ratio - 1) > 1)
    checker.check('split point', 3**127 > 2**200)
    total = ratio**127 * (Fraction(1, 2**200) + ratio / 3**127 / (1 - ratio / 3))
    checker.check('reciprocal sum', 2**169 * total < 7)
    alpha = Fraction(317, 200)
    checker.check('log bracket', 2**158 < 3**100 and 3**200 < 2**317)
    checker.check('expanding letters', sum(alpha**i for i in range(221)) < 2**148)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
