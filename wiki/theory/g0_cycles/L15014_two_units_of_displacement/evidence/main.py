"""Check all exceptions for moves of total size one and two.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15014_two_units_of_displacement/evidence/main.py

The integer comparisons for 4 <= k < 424 and the five exact
returns use only the standard library and the shared checker.
Both modes run the same complete test in a few seconds. The
conclusion outside this finite set uses the proof on the card.
"""

from __future__ import annotations

import sys
from itertools import combinations, product
from math import gcd

from tools import Checker, evidence_parser


def _check_tail(checker: Checker) -> None:
    """Locate the start of the increasing range by tenth powers."""
    checker.check(
        'the bound with exponent k/5 crosses one at 424',
        3**846 <= 28**10 * 846**133 and 3**848 > 28**10 * 848**133,
    )
    checker.check('the derivative is positive for k >= 424 since ln 3 > 1', 2 * 424 > 133)


def _check_cells(checker: Checker) -> None:
    """Use independent integer weights for every position of every retained pair."""
    cells = []
    for odd in range(4, 424):
        for period in range(odd + 1, 2 * odd):
            if gcd(odd, period) != 1:
                continue
            margin = abs((1 << period) - 3**odd)
            upper = max(1 << period, 3**odd)
            if margin * 3 ** (-(-odd // 5)) <= 14 * upper:
                cells.append((odd, period))
    expected = [
        (odd, period)
        for odd in range(4, 11)
        for period in range(odd + 1, 2 * odd)
        if gcd(odd, period) == 1
    ]
    expected.extend(((11, 17), (11, 18), (12, 19), (13, 20), (13, 21)))
    expected.extend(((14, 23), (15, 23), (17, 27), (19, 30)))
    checker.check('the 37 retained pairs are exactly the listed ones', cells == expected and len(cells) == 37)

    hits = {}
    singles = doubles = 0
    for odd, period in cells:
        denominator = (1 << period) - 3**odd
        weights = [3 ** (odd - 1 - i) << (2 + i * period // odd) for i in range(odd)]
        total = sum(weights)
        for i in range(odd):
            for shift in (-2, -1, 1, 2):
                singles += 1
                value = total - weights[i] + ((weights[i] // 4) << (shift + 2))
                if value % denominator == 0:
                    hits[odd, period, ((i, shift),)] = value
        for i, j in combinations(range(odd), 2):
            for left, right in product((-1, 1), repeat=2):
                doubles += 1
                value = total + (weights[i] if left == 1 else -weights[i] // 2)
                value += weights[j] if right == 1 else -weights[j] // 2
                if value % denominator == 0:
                    hits[odd, period, ((i, left), (j, right))] = value
    checker.check('one displacement at each magnitude and sign', singles == 1_332)
    checker.check('two distinct positions with all four choices of signs', doubles == 6_204)
    expected_hits = {
        (5, 8, ((1, 2),)): 1_924,
        (5, 8, ((0, 1), (2, -1))): 1_456,
        (5, 8, ((1, -1), (2, 1))): 1_456,
        (5, 8, ((1, -1), (4, -1))): 1_040,
        (5, 8, ((2, 1), (4, 1))): 1_820,
    }
    checker.check('all scaled numerators at closure', hits == expected_hits, repr(hits))
    rows = []
    for (odd, period, changes), value in hits.items():
        shift_at = dict(changes)
        heights = [i * period // odd + shift_at.get(i, 0) for i in range(odd)]
        heights.append(heights[0] + period)
        gaps = tuple(heights[i + 1] - heights[i] for i in range(odd))
        start, remainder = divmod(value, ((1 << period) - 3**odd) << (2 + heights[0]))
        rows.append((gaps, start, remainder))
    checker.check(
        'each list has a zero gap and gives the displayed start',
        rows == [
            ((3, 0, 1, 2, 2), 37, 0),
            ((0, 1, 2, 2, 3), 14, 0),
            ((0, 4, 0, 2, 2), 28, 0),
            ((0, 3, 1, 1, 3), 20, 0),
            ((1, 3, 0, 3, 1), 35, 0),
        ],
    )


def main() -> int:
    """Run all finite comparisons with or without --quick."""
    evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()
    _check_tail(checker)
    _check_cells(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
