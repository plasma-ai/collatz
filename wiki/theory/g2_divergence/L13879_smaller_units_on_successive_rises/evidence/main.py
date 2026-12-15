"""Verify the finite bounds for smaller unit contacts in L13879.

From the claim directory run
uv run --no-sync python evidence/main.py

Both modes check every signed offset at levels 1 to 7, the reverse
word costs through depth 24 including level 0, the geometric tail
and the cutoff inequalities. Python integers and fractions suffice.
The only other dependency is the repository tools package. Expect
under a second. The reduction to these bounds and the asymptotic
error estimates are analytical.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from math import ceil

from tools import Checker, evidence_parser

LEVEL = 7
DEPTH = 24
STEPS = 40
SCALE = 10**6

# Retained offsets and rounded upper costs in millionths, starting at level zero.
TABLE = (
    (1, 35835),
    (1, 0),
    (1, 114109),
    (1, 8342),
    (3, 0),
    (11, 10067),
    (30, 4582),
    (130, 5266),
)


def reaches(h: int, c: int, retained: set[tuple[int, int]]) -> bool:
    """Test a terminal hit or a transition to a retained pair or the exit level."""
    t = c
    f = 0
    for n in range(1, STEPS + 1):
        if t % 2:
            t = (3 * t + 1) // 2
        else:
            t //= 2
            f += 1
        if f > h:
            break
        if t == -1 and f == h:
            return True
        q = h + 1 - f
        d = t - 2 ** (q - 1)
        if (
            n - f >= 2
            and d % 2 == 1
            and -(2**q) < d < 4 * 2**q - 1
            and (q == LEVEL + 1 or (q, d) in retained)
        ):
            return True
    return False


def retained_pairs() -> set[tuple[int, int]]:
    """Close the signed graph from its exits and add the separate contact at x."""
    pairs = {
        (h, c) for h in range(1, LEVEL + 1) for c in range(1 - 2**h, 4 * 2**h - 1, 2)
    }
    retained: set[tuple[int, int]] = set()
    while True:
        added = {(h, c) for h, c in pairs - retained if reaches(h, c, retained)}
        if not added:
            return retained | {(0, -1)}
        retained.update(added)


def level_cost(chk: Checker, h: int, offsets: list[int]) -> int:
    """Pool reverse prefixes by odd count and remaining ternary residue."""
    counts = Counter((0, (5 * 2**h + c) % 27) for c in offsets)
    total = Fraction()
    early = 0
    for a in range(DEPTH + 1):
        children: Counter[tuple[int, int]] = Counter()
        for (j, u), count in counts.items():
            if j < 3 and u % 3 == 0:
                continue
            if 3**j > 2 ** (a + h):
                if j < 3:
                    early += count
                total += Fraction(18 * count, 3**j)
            elif a == DEPTH:
                total += Fraction(18 * count * 3**j, 4 ** (h + a))
            else:
                modulus = 3 ** max(3 - j, 0)
                children[j, 2 * u % modulus] += count
                if j >= 3:
                    children[j + 1, 0] += count
                elif u % 3 == 2:
                    children[j + 1, ((2 * u - 1) // 3) % (modulus // 3)] += count
        counts = children
    chk.check(f'Level {h} has no unit stop before three odd inverses', early == 0)
    return ceil(SCALE * total)


def main() -> int:
    """Check the graph, the rounded table and the strict exclusion margin."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    chk.check('Odd count cutoff', 3**100 < 2**159 and 31 * 159 * 80 < 79 * 50 * 100)
    chk.check('Word probability bound', 50**50 < 2**48 * 31**31 * 19**19)
    chk.check(
        'Signed path cutoff',
        9 * 2**LEVEL * 3**25 < 4**25 and 24 + LEVEL + 2 <= STEPS,
    )

    retained = retained_pairs()
    chk.check('Sole level one offset', {c for h, c in retained if h == 1} == {-1})
    finite = 0
    for h, expected in enumerate(TABLE):
        offsets = [c for q, c in retained if q == h]
        cost = level_cost(chk, h, offsets)
        row = (len(offsets), cost)
        chk.check(f'Level {h} offsets and cost {row}', row == expected)
        finite += cost
    chk.check('Finite cost in millionths', finite == 178201)

    tail = Fraction(5, 3 * 2**LEVEL) + Fraction(6, 4**LEVEL)
    chk.check('Tail above level seven', tail < Fraction(13388, SCALE))
    bound = finite + ceil(SCALE * tail)
    chk.check('Total exclusion below one fifth', bound == 191589 and 5 * bound < SCALE)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
