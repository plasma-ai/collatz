"""Check the two late meeting witnesses and the rational mass bounds.

Run from the claim directory with
uv run --no-sync python evidence/main.py

Both modes run the same integer and fraction checks in a few seconds.
The probability bounds use L13914's reverse-word calculation with new
residues and shifts. The proof gives the arbitrary length argument,
the offset tail and the uniform comparison on finite samples.
"""

from __future__ import annotations

import runpy
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def witness(
    q: int, g: int, c: int, d: int, word: str, precision: int, source: int
) -> bool:
    """Check each trit division and the first strict crossing in reverse order."""
    level = q + g
    y = (1 << level) * (d + 1) + c
    if not (0 < d < 3**precision and d % 27 == 4):
        return False
    j = 0
    for b, bit in enumerate(word):
        if 3**j > 1 << (b + level):
            return False
        y *= 2
        if bit == '1':
            y, remainder = divmod(y - 1, 3)
            if remainder:
                return False
            j += 1
    return (
        j + 1 == precision
        and 3**j > 1 << (len(word) + level)
        and 0 < y == source < d
        and y % 3 != 0
    )


def main() -> int:
    """Check the first stops, excluded tails and two limiting masses."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    previous = (
        Path(__file__).resolve().parents[2]
        / 'L13914_first_meetings_on_successive_rises'
    )
    comparison = runpy.run_path(str(previous / 'evidence' / 'main.py'))
    bound = comparison['bound']
    offsets = set(comparison['signed_offsets']())
    chk.check('Signed cuts', (0, -1) in offsets and (2, -3) in offsets)
    chk.check(
        'Reverse cutoffs', comparison['LEVEL'] == 11 and comparison['DEPTH'] == 36
    )
    chk.check('Tail needs all specified trits', 3**13 < 2 ** (13 + 11))
    chk.check('Disjoint classes', (995413 - 8995) % 3**12 != 0)
    chk.check(
        'Shift two',
        witness(2, 0, -1, 8995, '000110111111111', 12, 6655),
    )
    chk.check(
        'Shift three',
        witness(3, 2, -3, 995413, '01101111111111', 13, 982015),
    )
    chk.check(
        'Old families on the first class',
        bound(8995, 12) + bound(8995, 12, 1) < Fraction(57450, 10**6),
    )
    chk.check(
        'Old families on the second class',
        bound(995413, 13) + bound(995413, 13, 1) < Fraction(134309, 10**6),
    )
    lower = Fraction(942550, 10**6 * 3**9) + Fraction(865691, 10**6 * 3**10)
    chk.check('Lower bound for the second mass', lower > Fraction(6254, 10**8))
    chk.check(
        'Upper bound for the second mass',
        bound(4, 3, 2) + bound(4, 3, 3) < Fraction(3116, 10**6),
    )
    chk.check(
        'First mass',
        1 - bound(4, 3) - bound(4, 3, 1) > Fraction(84793, 10**5),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
