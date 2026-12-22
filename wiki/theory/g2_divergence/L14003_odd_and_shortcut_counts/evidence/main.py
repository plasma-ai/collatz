"""Compare first visits to an odd list by three finite counts.

Run from the claim directory with
uv run --no-sync python evidence/main.py

Both modes use all starts through the complete source ceiling at
each date tested. No numerical logarithms are used.
"""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser

SITES = (
    (3, 5),
    (69, 13, 5),
    (17, 13, 5),
    (9, 7, 11, 17, 13, 5),
    (27, 41, 31, 47, 71, 107, 161, 121, 91),
)

Entry = tuple[int, int, int]


def step(v: int) -> int:
    """Take one shortcut."""
    return (3 * v + 1) // 2 if v % 2 else v // 2


def forward(sites: tuple[int, ...], limit: int) -> list[Entry]:
    """Stop on the first listed value, including at time zero."""
    indices = {y: i for i, y in enumerate(sites)}
    rows = []
    for start in range(1, (max(sites) << limit) + 1):
        v = start
        for h in range(limit + 1):
            if v in indices:
                rows.append((indices[v], h, start))
                break
            v = step(v)
    return sorted(rows)


def inverse(y: int, limit: int) -> Iterator[tuple[int, int]]:
    """Enumerate all starts reaching y through the given time."""
    row = [y]
    for h in range(limit + 1):
        for v in row:
            yield h, v
        row = [2 * v for v in row] + [(2 * v - 1) // 3 for v in row if v % 3 == 2]


def minimum(v: int, h: int, power: int) -> int:
    """Date of the first tilted minimum with tilt 1/power."""
    path = [v]
    for _ in range(h):
        path.append(step(path[-1]))
    return min(range(h + 1), key=lambda t: path[t] ** power << t)


def grouped(sites: tuple[int, ...], limit: int, power: int) -> list[Entry]:
    """Cut through the last parent, keeping the full remaining duration."""
    rows = []
    cuts: dict[int, tuple[int, int]] = {}
    for i, y in enumerate(sites):
        parents = []
        if i == 0:
            parents.append((0, y))
        else:
            rows.extend((i, h, y << h) for h in range(limit + 1))
            for g in range(1, limit + 1):
                u, rem = divmod((y << g) - 1, 3)
                if rem == 0 and u != sites[i - 1]:
                    parents.append((g, u))
        for gap, parent in parents:
            for t, z in inverse(parent, limit - gap):
                if z % 2 and minimum(z, t, power) == 0:
                    if z in cuts:
                        raise ValueError((z, cuts[z], i, t + gap))
                    cuts[z] = i, t + gap
    for z, (i, d) in cuts.items():
        for h, v in inverse(z, limit - d):
            if minimum(v, h, power) == h:
                rows.append((i, h + d, v))
    return sorted(rows)


def compare() -> tuple[int, ...]:
    """Check the lists with multiplicities and the counts per list."""
    totals = []
    for sites in SITES:
        for u, y in pairwise(sites):
            v = 3 * u + 1
            if v // (v & -v) != y:
                raise ValueError((u, y))
        direct = forward(sites, 11)
        for power in (128, 256):
            if direct != grouped(sites, 11, power):
                raise ValueError((sites, power))
        totals.append(len(direct))
    return tuple(totals)


def change() -> Fraction:
    """Old contribution at 17 on removing the gap from 17 to 13."""
    if not 128 * 17 < 3**7 < 128 * Fraction(52, 3):
        raise ValueError('No crossing at odd depth seven')
    diff = Fraction(0)
    for h, v in inverse(17, 8):
        if h == 8:
            diff += Fraction(1, v)
        if h == 7:
            diff -= Fraction(1, v)
    return diff


def main() -> int:
    """Compare complete lists and a negative row at zero offset."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    chk.check(
        'Five first visit counts at two tilts', compare() == (121, 207, 283, 348, 558)
    )
    chk.check(
        'One negative change on the old branch',
        change() == Fraction(-232166730786624994303, 31133565206482640661760),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
