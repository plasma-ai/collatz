"""Check exact examples for L14489 under the reflected shortcut map.

From the repository root run
uv run --no-sync python wiki/theory/g1_tower/L14489_sharp_twin_anchor_cost/evidence/main.py

Both modes test the same examples and rate constants.
The general construction is proved on paper.
"""

from __future__ import annotations

from tools import Checker, evidence_parser

# The columns give the drop, deep mass, odd count, second anchor and start.
ROWS = (
    (1, 3, 5, 7, 1603662895647909),
    (1, 4, 8, 12, 52714914783042405),
    (2, 5, 11, 16, 414929707069025061529),
    (3, 6, 14, 20, 38397260114082569684661009),
    (3, 7, 17, 25, 1025603419214418007511726865),
    (4, 8, 20, 29, 6879884933290177385945819432801),
    (4, 9, 22, 32, 56683674315241604297095602603873),
    (5, 10, 26, 38, 8684968734841654107366695748274051649),
    (6, 11, 29, 42, 198790365433390720974227052943844010594689),
    (6, 12, 31, 45, 636719391391206133043708423251380460818817),
)


def depth(x: int) -> int:
    return ((x - 1) & (1 - x)).bit_length() - 1


def witness(start: int, drop: int, mass: int, odds: int, q: int) -> bool:
    """Recover the window on a trajectory ending on the cycle of five."""
    values = [start]
    while values[-1] != 5:
        x = values[-1]
        if x == 1 or len(values) > 3000:
            return False
        values.append((3 * x - 1) // 2 if x % 2 else x // 2)
    values.extend([7, 10, 5, 7, 10, 5])
    indices = [j for j, x in enumerate(values) if x % 2]
    depths = [depth(x) for x in values]
    scores = {j: 3 * depths[j] - 2 * j for j in indices}
    pd = [j for j in indices if all(scores[k] <= scores[j] for k in indices if k > j)]
    phi = {j: values[j] ** 24 << (15 * depths[j]) for j in pd}
    peak = max(pd, key=phi.__getitem__)
    window = [j for j in pd if j <= peak]
    anchors = [j for j in window if all(phi[j] <= phi[k] for k in window if k > j)]
    arrivals = [depths[i + 1] for i in range(q) if values[i] % 2 == 0]
    return (
        anchors[:2] == [0, q]
        and min(values[:q + 1]) >= 13
        and depths[0] - depths[q] == drop
        and arrivals == [mass] + [1] * (odds - drop - mass)
        and q - len(arrivals) == odds
    )


def main() -> int:
    evidence_parser('Check the first six drops in the reflected map.').parse_args()
    checker = Checker()
    checker.check('log bound', 4**12 < 2**5 * 3**12)
    pairs = {(d, a) for d in range(1, 7) for a in range(1, 13) if 3 <= 3 * a - 5 * d <= 7}
    checker.check('complete pairs', pairs == {(d, a) for d, a, *_ in ROWS})
    for d, a, o, q, x in ROWS:
        power = 2 ** (24 * a + 9 * d - 24)
        floor = 4 ** (24 * o) < power * 3 ** (24 * o)
        ceiling = 4 ** (24 * (o + 1)) > power * 3 ** (24 * (o + 1))
        checker.check(f'optimal count at ({d}, {a})', floor and ceiling)
        checker.check(f'anchors at ({d}, {a})', witness(x, d, a, o, q))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
