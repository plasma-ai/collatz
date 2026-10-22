"""Check the four explicit word pairs certifying L898.

Run uv run --no-sync python with this main.py path from the repository root.
Default and --quick agree. Check literal carries, weights, both local offsets,
hypergeometric cancellation, all 4/16 grid phases, and exact lower bounds.
Integer/Fraction arithmetic; Python and tools only. Under one second, no output
files. This finite witness does not give an eventual obstruction or count all
coarse pairs: unlisted pairs make nonnegative contributions.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import comb
from pathlib import Path

from tools import Checker, evidence_parser


def carry(word: tuple[int, ...]) -> int:
    return sum(2**i * 3**sum(word[i + 1:]) for i, bit in enumerate(word) if bit)


def composed_carry(word: tuple[int, ...]) -> int:
    result = 0
    for i, bit in enumerate(word):
        result = 3**bit * result + bit * 2**i
    return result


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    data = json.loads((Path(__file__).parent / 'assets' / 'pairs.json').read_text())
    a, k, d, n = data['A'], data['K'], data['D'], data['N']
    h, u = a // 2, 2**a
    checks.check('exact conductor, normalization and positive deep strip',
                 a == 30 and k == 18 and d == 2**a - 3**k and n == comb(a, k)
                 and 7 * k > 4 * a and 2 * 3**k <= 2**a)
    for label, row in data['pairs'].items():
        j, uw, vw, su, sv, x, y = row
        uw, vw = tuple(map(int, uw)), tuple(map(int, vw))
        du, dv = 2**h - 3**j, 2**h - 3**(k - j)
        checks.check(f'pair {label}: word lengths, weights and both carry evaluations',
                     len(uw) == len(vw) == h and sum(uw) == j and sum(vw) == k - j
                     and carry(uw) == composed_carry(uw) == su
                     and carry(vw) == composed_carry(vw) == sv)
        checks.check(f'pair {label}: literal full-conductor addresses',
                     3**(k - j) * du + 2**h * dv == d
                     and 3**(k - j) * (2 * su - 3 * du) % d == x
                     and -2**h * (2 * sv - 3 * dv) % d == y
                     and 0 <= x < d <= u and 0 <= y < d)
        p = Fraction(comb(h, j) * comb(h, k - j), n)
        checks.check(f'pair {label}: hypergeometric pair mass',
                     p / (comb(h, j) * comb(h, k - j)) == Fraction(1, n))
    for label in ('mixture', 'central'):
        item = data[label]
        width = item['width']
        rows = [data['pairs'][key] for key in item['pairs']]
        counts = [
            sum(((row[-2] - t) % u) // width == ((row[-1] - t) % u) // width
                for row in rows)
            for t in range(width)
        ]
        denominator = n if label == 'mixture' else comb(h, k // 2)**2
        checks.check(f'{label}: all common phases covered by distinct retained pairs',
                     u % width == 0 and counts == item['coverage'] and min(counts) == 1
                     and len({(row[0], row[1], row[2]) for row in rows}) == len(rows)
                     and (label == 'mixture' or all(row[0] == k // 2 for row in rows)))
        checks.check(f'{label}: exact lower bound strictly exceeds one',
                     Fraction(d, denominator * width) == Fraction(*item['bound']) > 1)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
