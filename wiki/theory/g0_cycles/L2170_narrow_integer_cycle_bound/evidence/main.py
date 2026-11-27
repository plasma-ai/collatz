"""Exact finite certificate for L2170's narrow integer-cycle bound.

Run from the repository root with uv run --no-sync python <this path>.
Checks circular rotation occupancy at all lengths through 53, every dyadic
bin 36..63, constants for the written infinite tail, small strip words,
and shared-context divisibility on six literal affine integer controls.
Uses integers and Fraction only, reads no external data, and takes seconds.
The logarithm estimate, the mathematical reductions, and Hercher's source
computation are not certified by this finite checker.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def occupancy(length: int, ratio: Fraction = Fraction(21, 20)) -> int:
    """Count the most points in an arbitrary closed circular ratio arc."""
    if length == 0:
        return 0
    points = []
    power = 1
    for _ in range(length):
        points.append(Fraction(power, 1 << (power.bit_length() - 1)))
        power *= 3
    points.sort()
    doubled = points + [2 * point for point in points]
    return max(
        sum(doubled[j] <= ratio * doubled[i] for j in range(i, i + length))
        for i in range(length)
    )


def context_length(bin_index: int) -> int:
    """Return the proof's common context length for a dyadic K bin."""
    return (70 + 91 * (bin_index + 1)) // 10


def visits(length: int, capacities: list[int]) -> int:
    """Bound visits to the arc using complete blocks and the exact tail."""
    blocks, tail = divmod(length + 1, 53)
    return 4 * blocks + capacities[tail]


def small_strip_count(length: int) -> int:
    """Every allowed exponent is 1 or 2: 2^3 > 3*(21/10)."""
    count = 0
    for word in product((1, 2), repeat=length):
        height = Fraction(1)
        low = high = height
        for exponent in word:
            height *= Fraction(3, 1 << exponent)
            low, high = min(low, height), max(high, height)
        count += 10 * high <= 21 * low
    return count


def check_controls(checker: Checker) -> None:
    """Preserve the six specified literal integer cycles."""
    controls = (
        ('trivial', 3, 1, (1,), (2,)),
        ('minus_five', 3, -1, (5, 7), (1, 2)),
        ('minus_seventeen', 3, -1, (17, 25, 37, 55, 41, 61, 91), (1, 1, 1, 2, 1, 1, 4)),
        ('five_thirteen', 5, 1, (13, 33, 83), (1, 1, 5)),
        ('five_seventeen', 5, 1, (17, 43, 27), (1, 3, 3)),
        ('offset_59', 3, 59, (217, 355, 281, 451, 353, 559), (1, 2, 1, 2, 1, 3)),
    )
    for name, multiplier, offset, values, word in controls:
        size = len(values)
        checker.check(
            f'{name}: literal primitive integer rows',
            len(set(values)) == size
            and all(value > 0 and value % 2 for value in values)
            and all(
                multiplier * values[i] + offset
                == (1 << word[i]) * values[(i + 1) % size]
                for i in range(size)
            ),
        )
        valid = True
        for first in range(size):
            for second in range(first + 1, size):
                for length in range(size):
                    if any(
                        word[(first + j) % size] != word[(second + j) % size]
                        for j in range(length)
                    ):
                        break
                    difference = (
                        values[(first + length) % size]
                        - values[(second + length) % size]
                    )
                    modulus = 2 * multiplier**length
                    valid = valid and difference != 0 and difference % modulus == 0
        checker.check(f'{name}: shared-context separation preserved', valid)


def main() -> int:
    """Run every finite certificate clause and return the Checker verdict."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    capacities = [occupancy(length) for length in range(54)]
    checker.check('53-point arc occupancy is four', capacities[53] == 4)
    checker.check('all shorter capacities are at most four', max(capacities[:53]) <= 4)
    checker.check(
        'capacities increase with the number of points',
        capacities == sorted(capacities),
    )
    checker.check(
        'wider-arc negative control exceeds four', occupancy(53, Fraction(43, 40)) > 4
    )

    for bin_index in range(36, 64):
        length = context_length(bin_index)
        capacity = visits(length, capacities)
        upper = (length + 1) * (1 << (capacity - 1))
        checker.check(
            f'bin {bin_index}: context count below 2^n', upper < 1 << bin_index
        )

    checker.check(
        'initial local-error bound', 1000 * context_length(36) < (1 << 36) - 1
    )
    checker.check('local-error induction increment', 10000 < 1 << 36)
    checker.check('logarithm constants', Fraction(56, 81) > Fraction(20, 29))
    checker.check('base-change constant', 3**7 > 2**11)
    checker.check('diameter constant', Fraction(9483, 100) < 3**5)
    checker.check('strip margin', Fraction(109, 600000) < Fraction(1, 210))
    checker.check('tail slope', Fraction(4 * 91, 53 * 10) < Fraction(3, 4))
    checker.check('tail intercept', Fraction(4 * 171, 53 * 10) + 3 < 5)
    checker.check('tail initial comparison', 660 < 2048)
    checker.check('tail induction comparison', 67**4 < 2 * 66**4)

    for length in range(1, 13):
        upper = (length + 1) * (1 << (visits(length, capacities) - 1))
        checker.check(
            f'exhaustive strip words at length {length}',
            small_strip_count(length) <= upper,
        )
    check_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
