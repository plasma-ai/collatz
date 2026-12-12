"""Check the reciprocal mass bounds in L13802.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/evidence/main.py

Both modes use integer arithmetic and fractions throughout. The
two sums take about half a minute together. The transition from
these finite upper sums to the infinite series is analytical.
"""

from __future__ import annotations

from bisect import bisect_left
from fractions import Fraction

from tools import Checker, evidence_parser


def affine_counts(length: int) -> tuple[list[int], list[int]]:
    """For each slope count intercepts for one lift and for three unit-filtered lifts."""
    maps = [{0: {0}}]
    for i in range(length):
        new: list[dict[int, set[int]]] = [{} for _ in range(i + 2)]
        for k, row in enumerate(maps):
            for c, residues in row.items():
                for b in (0, 1):
                    y = c + 3**k * b
                    e = y % 2
                    key = (3**e * y + e) // 2
                    lifts = new[k + e].setdefault(key, set())
                    lifts.update((r + (b << i)) % 3 for r in residues)
        maps = new
    single = [len(row) for row in maps]
    triple = [sum(2 if len(s) == 1 else 3 for s in row.values()) for row in maps]
    return single, triple


def counts(
    v: int, e: int, floor: int, initial: tuple[list[int], list[int]]
) -> list[tuple[int, int]]:
    """Bound the complement of each small-image cutoff by a tail of affine counts."""
    single, triple = (row.copy() for row in initial)
    length = len(single) - 1
    cuts = []
    for j in range(length, e + 2):
        if j > length:
            single = [a + b for a, b in zip([0, *single], [*single, 0])]
            triple = [a + b for a, b in zip([0, *triple], [*triple, 0])]
        if e <= 112:
            for k in range(j + 1):
                if image_bound(v, j, k) >= floor:
                    break
                single[k] = triple[k] = 0
        if j < e - 6:
            continue
        lifts = (v + (1 << j) - 1) >> j
        for k in range(63093 * j // 100000 - 4, 63093 * j // 100000 + 1):
            w = image_bound(v, j, k)
            cost = 0
            for z in range(k + 1, j + 1):
                skip = (w + 1) // 3**z
                if skip == 0:
                    blocks, extra = divmod(lifts, 3)
                    cost += blocks * sum(triple[z:]) + extra * sum(single[z:])
                    break
                blocks, extra = divmod(lifts - skip, 3)
                cost += blocks * triple[z] + extra * single[z]
            cuts.append((w, cost))
    return cuts


def image_bound(v: int, j: int, k: int) -> int:
    """An upper bound after j steps with at most k odd departures."""
    return (v * 3**k >> j) + ((3**k - 1) >> k) + 1


def mass(h: int, initial: tuple[list[int], list[int]]) -> Fraction:
    """Use sixteen equal intervals per octave through 2^401."""
    grid = [(1 << h) - 1]
    bounds = [0]
    integral = Fraction()
    for e in range(h, 401):
        for i in range(17, 33):
            v = i << (e - 4)
            bound = min(
                bounds[bisect_left(grid, w)] + tail
                for w, tail in counts(v, e, 1 << h, initial)
                if w <= grid[-1]
            )
            integral += bound * (Fraction(1, grid[-1]) - Fraction(1, v))
            grid.append(v)
            bounds.append(bound)
    return integral


def main() -> int:
    """Verify the upper sums and the common bound on the tail."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    initial = affine_counts(20)
    for h, limit in ((24, 1555), (68, 223)):
        integral = mass(h, initial)
        chk.check(f'Upper sum from height {h}', integral < Fraction(limit, 1000))
    chk.check('Integral beyond the last grid point', 10 * 20 * 5000 < 1 << 20)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
