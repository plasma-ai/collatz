"""Finite local checks for vanishing rank energy.

Run from the repository root using uv run --no-sync python <this path>.
Exact integer and rational arithmetic; deterministic coverage is described
on the evidence index. No exponent-tail or infinite-orbit claim is tested.
"""

from fractions import Fraction
import random

from tools import Checker, evidence_parser


def lengths(value: int) -> list[int]:
    return sorted((len(run) for run in bin(value)[2:].split('0') if run), reverse=True)


def energy(value: int, threshold: int, ratio: Fraction) -> Fraction:
    result = Fraction(0)
    for length in reversed(lengths(value)):
        result = max(0, length - threshold) + ratio * result
    return result


def main() -> int:
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    rng = random.Random(29)
    subtraction = decrement = insertion = True
    for threshold in (0, 2, 8):
        for ratio in (Fraction(1, 2), Fraction(9, 10), Fraction(1)):
            for _ in range(500):
                z = rng.randrange(2, 1 << rng.randrange(2, 180))
                b = rng.randrange(1, z + 1)
                subtraction &= energy(z - b, threshold, ratio) >= (
                    energy(z, threshold, ratio) - b.bit_length() - 1
                )
                decrement &= energy(z - 1, threshold, ratio) >= energy(z, threshold, ratio) - 1
                bank = rng.randrange(1, 1 << 50) | 1
                k = rng.randrange(1, 150)
                insertion &= energy((bank << k) - 1, threshold, ratio) >= (
                    max(0, k - threshold) + ratio * energy(bank - 1, threshold, ratio)
                )
    checker.check('weighted subtraction', subtraction)
    checker.check('weighted decrement', decrement)
    checker.check('rank insertion', insertion)
    tiled = True
    for count in (1, 10, 100):
        bank = 1 + sum(341 << (16 * j) for j in range(1, count + 1))
        tiled &= energy(bank - 1, 8, Fraction(1)) == 0
        tiled &= energy(3 * bank - 1, 8, Fraction(1)) == 2 * count
        tiled &= max(lengths(3 * bank - 1)) == 10
    checker.check('distributed high-price gain with maximum run ten', tiled)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
