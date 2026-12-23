"""Check the minimum odd starts and the rotation gap in L14419.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band/evidence/main.py

Both modes run the full integer and rational checks in a few seconds.
The only dependencies are the standard library and repository harness.
The proof justifies the reduction to subset sums, coverage through 136
and the use of the 53 phases in the statement for arbitrary lengths.
"""

from __future__ import annotations

from bisect import bisect_left
from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser

CUTOFF = 6700

# Each row gives the number of returns, the minimum start and the last
# length excluded by the square of this minimum.
ROWS = (
    (1, 3, 1),
    (2, 7, 3),
    (4, 27, 5),
    (6, 71, 7),
    (8, 859, 12),
    (12, 33627, 18),
    (18, 844871, 24),
    (22, 73271131, 32),
    (31, 63241342887, 45),
    (45, 5533916121982811, 65),
    (65, 135451958077745595613179, 96),
    (92, 321637874265795117872759933291431, 136),
)


def stays(x: int, n: int) -> bool:
    """Test the actual odd sites through return n."""
    y = x
    for _ in range(n):
        y = 3 * y + 1
        while y % 2 == 0:
            y //= 2
        if y < x or 3 * y >= 8 * x:
            return False
    return True


def subsets(weights: list[int], modulus: int) -> list[int]:
    """Include each weight either once or not at all."""
    residues = [0]
    for weight in weights:
        residues += [(r + weight) % modulus for r in residues]
    return residues


def least_large(n: int) -> int:
    """Find the least start above the cutoff over all terminal halving totals."""
    f = [(3**j).bit_length() - 1 for j in range(n + 2)]
    choices = [j for j in range(1, n) if f[j + 1] == f[j] + 1]
    ends = [f[n]]
    if f[n + 1] == f[n] + 1:
        ends.append(f[n] - 1)

    candidates = []
    for end in ends:
        modulus = 1 << (end + 1)
        inverse = [pow(3, -j - 1, modulus) for j in range(n)]
        base = (1 << end) - CUTOFF - 1
        base -= sum(inverse[j] << f[j] for j in range(n))
        weights = [inverse[j] << (f[j] - 1) for j in choices]
        left = subsets(weights[::2], modulus)
        right = sorted(subsets(weights[1::2], modulus))

        # Find the first right residue at or after the target on the circle.
        best = modulus
        for residue in left:
            target = (-base - residue) % modulus
            index = bisect_left(right, target)
            successor = right[index] if index < len(right) else right[0] + modulus
            best = min(best, successor - target)
        candidates.append(CUTOFF + 1 + best)
    return min(candidates)


def main() -> int:
    """Recompute the minima, power ranges and phase estimates."""
    evidence_parser('Check all twelve minima and the rotation gap.').parse_args()
    checker = Checker()
    cutoff = 1
    for j in range(1, 94):
        power = 3**j
        gap = (1 << power.bit_length()) - power
        cutoff = max(cutoff, j * power // (3 * gap))
    checker.check('coefficient cutoff through 92', cutoff <= CUTOFF)

    covered = set()
    for n, expected, last in ROWS:
        small = [x for x in range(3, CUTOFF + 1, 2) if stays(x, n)]
        minimum = min(small) if small else least_large(n)
        checker.check(f'M({n}) = {expected}', minimum == expected, f'got {minimum}')
        witness = expected > 1 and expected % 2 == 1 and stays(expected, n)
        checker.check(f'odd witness at {n}', witness)
        checker.check(f'power range at {n}', 3**last < minimum**2 <= 3 ** (last + 1))
        covered.update(range(n, last + 1))
    checker.check('coverage through 136', covered == set(range(1, 137)))

    phases = sorted(Fraction(3**j, 1 << ((3**j).bit_length() - 1)) for j in range(53))
    gap = max(b / a for a, b in pairwise([*phases, Fraction(2)]))
    h = Fraction(10001, 10000)
    checker.check('largest circular ratio', gap == Fraction(531441, 524288))
    checker.check('product correction', 1 / (1 - Fraction(52, 3 * 3**68)) < h)
    checker.check('endpoint ratio', gap * h < Fraction(73, 72))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
