"""Check the two reciprocal moments, the cutoff tables and the extra cycle.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/evidence/main.py
Allow a few seconds. Both modes use exact integers and fractions and no input
files. They check the twenty exchanged sites, all starts through 3000, both
ranges of the correction and all four phase sums, and the one-return witness.
The reduction to these tables and the density statements are on paper.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import pairwise

from tools import Checker, evidence_parser

P = (189, 231, 675, 2025, 5775, 17325, 40425, 121275, 155925, 363825)
N = (175, 297, 441, 4725, 6237, 19845, 22275, 43659, 51975, 99225)
SWAP = dict(zip(P + N, N + P, strict=True))
CYCLE = (175, 284, 142, 71, 107, 161, 242, 121, 182, 91, 137, 206, 103, 155, 233, 350)
BOUND = 545738


def shortcut(x: int) -> int:
    """Take the original shortcut."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def changed(x: int) -> int:
    """Apply the transpositions before the original shortcut."""
    return shortcut(SWAP.get(x, x))


def visit(x: int, *, swap: bool) -> list[int]:
    """Follow at least one step to 1 or 175 within the certificate bounds."""
    step = changed if swap else shortcut
    path = [x]
    for _ in range(137):
        path.append(step(path[-1]))
        if (x <= 675 or x in SWAP) and path[-1] > BOUND:
            raise ValueError(f'Path from {x} went above the cut')
        if path[-1] in (1, 175):
            return path
    raise ValueError(f'No certified visit from {x}')


def check_paths(checker: Checker) -> dict[int, int]:
    """Check the old and new visits and return the new labels."""
    checker.check(
        'Ten disjoint exchanges of odd inputs',
        len(SWAP) == 20 and all(x % 2 and (x == 175 or x % 3 == 0) for x in SWAP),
    )
    for row, times, target in (
        (P, (16, 29, 21, 48, 32, 32, 65, 84, 40, 84), 175),
        (N, (52, 48, 20, 41, 43, 51, 62, 87, 87, 93), 1),
    ):
        paths = [visit(x, swap=False) for x in row]
        checker.check(
            f'First positive visits for the row going to {target}',
            all(path[-1] == target for path in paths)
            and tuple(len(path) - 1 for path in paths) == times,
        )
        checker.check(
            f'Exchanged paths for the row formerly going to {target}',
            all(visit(x, swap=True)[-1] == 176 - target for x in row),
        )
    checker.check(
        'Disjoint old targets 175 and 85',
        85 not in visit(175, swap=False) and visit(85, swap=False)[-1] == 1,
    )
    checker.check(
        'New cycle through 175',
        tuple(visit(175, swap=True)[:-1]) == CYCLE
        and len(set(CYCLE)) == 16
        and sum(x % 2 for x in CYCLE) == 10,
    )
    labels = {1: 1, 175: 175}
    longest = 0
    for x in range(2, 3001):
        if x != 175:
            path = visit(x, swap=True)
            labels[x] = path[-1]
            longest = max(longest, len(path) - 1)
    checker.check(
        'First 3000 inputs',
        len(labels) == 3000
        and min(x for x in labels if labels[x] == 175) == 27
        and longest == 137,
    )
    return labels


def extrema(left: F, right: F, a: F, b: F) -> list[F]:
    """Return values of a z^2 + b z at endpoints and any interior vertex."""
    values = [z * (a * z + b) for z in (left, right)]
    if a:
        z = -b / (2 * a)
        if left < z < right:
            values.append(z * (a * z + b))
    return values


def correction(low: int, high: int) -> tuple[F, F]:
    """Find the range using the prefix form of the correction."""
    cuts = sorted(F(x) for x in SWAP if low <= x <= high)
    values = []
    for left, right in pairwise(cuts):
        a, b = F(0), F(0)
        for x in SWAP:
            if x <= left:
                sign = 1 if x in P else -1
                a -= F(3 * sign, x**2)
                b += F(3 * sign, x)
        values.extend(extrema(left, right, a, b))
    return min(values), max(values)


def slacks(sites: list[int]) -> tuple[F, F]:
    """Sweep all binary phases, changing the coefficients at each wrap."""
    phases = [F(x, 1 << (x.bit_length() - 1)) for x in sites]
    a = -sum((4 / (3 * h**2) for h in phases), F(0))
    b = sum((2 / h for h in phases), F(0))
    values = []
    for left, right in pairwise(sorted({F(1), F(2), *phases})):
        if left in phases:
            # Distinct odd inputs have different binary mantissas.
            a += 1 / left**2
            b -= 1 / left
        values.extend(extrema(left, right, a, b))
    return min(values) - F(2 * len(sites), 3), F(3 * len(sites), 4) - max(values)


def main() -> int:
    """Check all finite claims with exact arithmetic."""
    evidence_parser('Check the odd exchanges and real cutoffs.').parse_args()
    checker = Checker()
    labels = check_paths(checker)
    for row, cube in ((P, 302480002530), (N, 307432443810)):
        ratios = [F(1091475, x) for x in row]
        checker.check(
            f'Scaled moments for the row starting at {row[0]}',
            [sum(r**k for r in ratios) for k in range(4)]
            == [10, 12954, 58622018, cube],
        )
    for low, high, expected in (
        (175, 675, (F(-67228, 75625), F(7634, 16875))),
        (675, 363825, (F(-210, 121), F(169, 148))),
    ):
        checker.check(f'Correction on [{low}, {high}]', correction(low, high) == expected)
    for limit, target, size, lower, upper in (
        (175, 175, 27, 136, 66),
        (175, 1, 61, 305, 148),
        (675, 175, 103, 517, 260),
        (675, 1, 235, 1190, 588),
    ):
        sites = [x for x in range(1, limit + 1, 2) if labels[x] == target]
        lo, hi = slacks(sites)
        checker.check(
            f'Both slacks for {size} odd visitors to {target} through {limit}',
            len(sites) == size and lo > F(lower, 100) and hi > F(upper, 100),
        )
    r, x = 16384, 233
    term = F(4 * r * (2 * r - 3 * x), 6 * x**2)
    checker.check(
        'One original odd return',
        shortcut(x) == 350
        and shortcut(350) == 175
        and term == F(1050836992, 162867)
        and term > 3 * (r // 2) // 4,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
