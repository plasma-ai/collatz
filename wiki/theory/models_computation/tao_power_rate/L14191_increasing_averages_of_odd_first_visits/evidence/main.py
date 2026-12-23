"""Check the early harmonic averages for odd first visits to one.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/evidence/main.py
Allow a few seconds with the repository tools and no data files.
Enumerate integral inverse paths from four through duration 10n,
check their first visits forward and use a binomial tail to enclose
the full average with exact fractions. Full mode covers n = 1 to 4.
Use --quick for n = 1 to 3. Neither mode checks eventual increase.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser, syr_step


def first_visits(checker: Checker, j: int, cutoff: int) -> list[int]:
    """Invert at cumulative durations and replay the forward gaps to one."""
    sources = []
    for times in combinations(range(1, cutoff + 1), j):
        x = 4
        last = 0
        for t in times:
            x, remainder = divmod((x << (t - last)) - 1, 3)
            if remainder:
                break
            last = t
        else:
            sources.append(x)
            # The last forward gap includes the two halvings from four.
            for i in reversed(range(j)):
                if x <= 1 or x % 2 == 0:
                    checker.check(f'Invalid departure {x} for {times}', False)
                    return sources
                x, gap = syr_step(x)
                expected = times[i] - times[i - 1] if i else times[0] + 2
                if gap != expected:
                    checker.check(f'Wrong forward gap for {times}', False)
                    return sources
            if x != 1:
                checker.check(f'Missed one for {times}', False)
                return sources

    checker.check(
        f'Distinct first visitors at depth {j} through duration {cutoff} from four',
        len(set(sources)) == len(sources),
    )
    return sources


def bounds(checker: Checker, n: int) -> tuple[F, F]:
    """Enclose the full average between the finite sum and a tail bound."""
    cutoff = 10 * n
    h = sum((F(1, i) for i in range(1, n + 1)), F(0))
    lower = F(0)
    tail = F(0)
    counts = []
    for j in range(1, n + 1):
        sources = first_visits(checker, j, cutoff)
        counts.append(len(sources))
        if n == 1:
            checker.check('First row from four', sources == [5, 21, 85, 341, 1365])
        a = h + n - j
        weight = (h / a) ** 2 - (h / (a + 1)) ** 2
        lower += weight * sum((F(1, x) for x in sources), F(0))
        # Fewer than j successes in cutoff fair trials gives the omitted mass.
        mass = F(sum(comb(cutoff, i) for i in range(j)), 2**cutoff)
        tail += weight * F(10, 3) ** j * mass / 4

    expected = ([5], [10, 30], [15, 70, 212], [20, 127, 525, 1588])
    checker.check(f'Row counts at n = {n} are {counts}', counts == expected[n - 1])
    return lower, lower + tail


def main() -> int:
    """Check the rational enclosures, the first term and the early decrease."""
    args = evidence_parser('Check harmonic averages at odd first visits.').parse_args()
    checker = Checker()
    rows = [bounds(checker, n) for n in range(1, 4 if args.quick else 5)]
    limits = ((197286, 197898), (336548, 336585), (193293, 193296), (194984, 194985))
    unit = F(1, 10**6)
    for n, (lower, upper) in enumerate(rows, 1):
        interval = lower // unit, upper // unit + 1
        checker.check(
            f'Bounds in millionths at n = {n} are {interval}',
            lower <= upper and interval == limits[n - 1],
        )

    checker.check('First term at least 3/20', rows[0][0] >= F(3, 20))
    checker.check('Finite sum at depth two exceeds 1/3', rows[1][0] > F(1, 3))
    checker.check('Full sum at depth three below 1/5', rows[2][1] < F(1, 5))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
