"""Exact first-refinement counterexamples for L897.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick agree: enumerate the length-11 half-laws and the
length-15 weight-9 law, check retained first-split tables, and compute
both strict rational increases. Two literal carry constructions agree.
Python integer/Fraction arithmetic only, no external data or output files.
Expected runtime: a few seconds. This proves the two finite witnesses,
not an eventual obstruction or a cycle-exclusion theorem.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

from tools import Checker, evidence_parser


def carries(length: int) -> list[list[int]]:
    """Compose all binary prefixes, retaining their weights."""
    laws = [[0]]
    for i in range(length):
        next_laws: list[list[int]] = [[] for _ in range(i + 2)]
        for k, values in enumerate(laws):
            next_laws[k].extend(values)
            next_laws[k + 1].extend(3 * x + 2**i for x in values)
        laws = next_laws
    return laws


def position_carries(length: int, weight: int) -> list[int]:
    """Evaluate the defining position sum, without prefix composition."""
    return sorted(
        sum(2**pos * 3 ** (weight - rank - 1)
            for rank, pos in enumerate(positions))
        for positions in combinations(range(length), weight)
    )


def split_rows(length: int, weight: int, central: bool) -> list[list[int]]:
    """Count both located laws at the literal first conductor split."""
    a = length // 2
    d = 2**length - 3**weight
    laws = carries(a)
    rows = []
    weights = [weight // 2] if central else range(max(0, weight - a), min(a, weight) + 1)
    for j in weights:
        alpha, beta = 3 ** (weight - j), 2**a
        du, dv = 2**a - 3**j, 2**a - 3 ** (weight - j)
        left = [alpha * (2 * x - 3 * du) % d for x in laws[j]]
        right = [-beta * (2 * y - 3 * dv) % d for y in laws[weight - j]]
        l0 = sum(x < d // 2 for x in left)
        r0 = sum(y < d // 2 for y in right)
        rows.append([j, len(left), len(right), l0, len(left) - l0, r0, len(right) - r0])
    return rows


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    data = json.loads((Path(__file__).parent / 'assets' / 'first_splits.json').read_text())
    for label, central in [('mixture', False), ('central', True)]:
        item = data[label]
        a, k, d = item['A'], item['K'], item['D']
        half = a // 2
        laws = carries(half)
        used = {row[0] for row in item['rows']} | {k - row[0] for row in item['rows']}
        checks.check(f'{label}: literal carry constructions agree', all(
            sorted(laws[j]) == position_carries(half, j)
            and len(laws[j]) == comb(half, j) for j in used
        ))
        checks.check(f'{label}: positive deep-strip hypotheses',
                     a % 2 == 0 and 7 * k > 4 * a and 2 * 3**k <= 2**a
                     and d == 2**a - 3**k and item['cut'] == d // 2)
        rows = split_rows(a, k, central)
        checks.check(f'{label}: complete retained first-split table', rows == item['rows'])
        total = comb(half, k // 2)**2 if central else comb(a, k)
        checks.check(f'{label}: conditional weights normalize',
                     sum(row[1] * row[2] for row in rows) == total)
        q1 = Fraction(d, total) * sum(
            (Fraction(row[3] * row[5], d // 2)
             + Fraction(row[4] * row[6], d - d // 2) for row in rows),
            Fraction(),
        )
        checks.check(f'{label}: exact positive increment',
                     q1 == Fraction(*item['Q1']) and q1 > 1)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
