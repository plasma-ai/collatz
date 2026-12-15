"""Verify the finite counts and inequalities in L13878.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L13878_first_contact_after_a_rise/evidence/main.py

Both modes check offsets through level eight, all eight-bit masks at
the three small offsets and the remaining charge through row 32.
Uses Python integers, fractions and the repository tools. Expect less
than a second. The uniform asymptotic estimates and the reduction from
first contact to these counts are analytical.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def offsets(h: int) -> list[int]:
    """Find odd c reaching one with exactly h even moves."""
    result = []
    for c in range(1, 2**h + 1, 2):
        v, even = c, 0
        while v > 1 and even <= h:
            if v % 2:
                v = (3 * v - 1) // 2
            else:
                v //= 2
                even += 1
        if v == 1 and even == h:
            result.append(2**h - c)
    return sorted(result)


def lift(h: int, b: int, word: str) -> int:
    """Recover the source residue one ternary digit at a time."""
    residue, modulus = 0, 1
    w, step = b, 2**h
    for letter in word:
        if letter == '0':
            w *= 2
        else:
            digit = (2 - w) * pow(step, -1, 3) % 3
            residue += modulus * digit
            modulus *= 3
            w = (2 * (w + step * digit) - 1) // 3
        step *= 2
    return residue


def counts(chk: Checker, levels: list[list[int]]) -> dict[int, list[int]]:
    """Pool the first crossings before removing covered unfinished words."""
    stops = set()
    pending = []
    agree = True
    for h, row in enumerate(levels[:5]):
        for b in row:
            for mask in range(256):
                a = j = correction = 0
                while a < 8 and 3**j <= 2 ** (a + h):
                    odd = (mask >> a) & 1
                    correction = 2 * correction + odd * 3**j
                    j += odd
                    a += 1
                if mask >> a:
                    continue
                word = f'{mask:08b}'[::-1][:a]
                modulus = 3**j
                power = 2 ** (a + h)
                residue = (correction - 2**a * b) * pow(power, -1, modulus) % modulus
                agree &= residue == lift(h, b, word)
                if modulus > power:
                    stops.add((j, residue, h, b, word))
                else:
                    pending.append((j, residue, h))
    chk.check('Affine residues agree with ternary lifts', agree)

    kept: list[tuple[int, int]] = []

    def covered(j: int, residue: int) -> bool:
        return any(k <= j and residue % 3**k == r for k, r in kept)

    for j, residue, _, _, _ in sorted(stops):
        if not covered(j, residue):
            kept.append((j, residue))
    witnesses = {
        (1, 2, 0, 0, '1'),
        (2, 4, 0, 0, '011'),
        (4, 10, 0, 0, '010111'),
        (6, 273, 2, 1, '0111111'),
        (6, 592, 2, 1, '1011111'),
    }
    chk.check('Retained classes', set(kept) == {(j, r) for j, r, _, _, _ in witnesses})
    chk.check('Five reverse words at the stated offsets', witnesses <= stops)
    mass = sum(Fraction(1, 3**j) for j, _ in kept)
    chk.check(
        'Disjoint mass and upper bound',
        mass == Fraction(335, 729) == 1 - Fraction(394, 729),
    )

    table = {h: [0] * 9 for h, row in enumerate(levels[:5]) if row}
    for j, residue, h in pending:
        if not covered(j, residue):
            table[h][j] += 1
    return table


@cache
def charge(d: int, j: int) -> Fraction:
    """Charge crossings first and bound unspent mass at row 32."""
    if 3**j > 2**d:
        return Fraction(1, 3**j)
    if d == 32:
        return Fraction(3**j, 4**d)
    return charge(d + 1, j) + charge(d + 1, j + 1)


def main() -> int:
    """Verify the cutoff powers, two tables and final strict inequalities."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    chk.check('Logarithm bound', 3**100 < 2**159)
    chk.check(
        'Odd count cutoff', Fraction(31, 50) * Fraction(159, 100) < 1 - Fraction(1, 80)
    )
    chk.check('Binomial bound', 50**50 < 2**48 * 31**31 * 19**19)
    chk.check('Long approach exponent', Fraction(2, 100) < Fraction(4, 5 * 25))
    chk.check('Point error exponent', Fraction(4, 5) + Fraction(1, 100) < 1)

    levels = [offsets(h) for h in range(9)]
    expected = [
        [0],
        [],
        [1],
        [],
        [5],
        [17],
        [21, 35],
        [69, 89],
        [85, 141, 177, 179, 203],
    ]
    chk.check('Offsets through level eight', levels == expected)
    table = counts(chk, levels)
    rows = {
        0: [1, 4, 8, 13, 8, 2, 0, 0, 0],
        2: [1, 8, 22, 43, 48, 32, 9, 0, 0],
        4: [1, 4, 16, 34, 46, 40, 20, 5, 0],
    }
    chk.check('Unfinished words by level and odd count', table == rows)
    tail = sum(Fraction(len(levels[h]), 4**h) for h in range(5, 9)) + Fraction(1, 2**9)
    chk.check('Offset tail', tail == Fraction(237, 65536))
    rest = sum(
        n * charge(8 + h, j) for h, row in table.items() for j, n in enumerate(row)
    )
    denominator = 1339996239280201224570273792
    chk.check(
        'Unfinished charge', rest == Fraction(46252355028494290805462891, denominator)
    )
    total = Fraction(335, 729) + tail + rest
    chk.check(
        'Total charge', total == Fraction(666871533775364099951171435, denominator)
    )
    chk.check(
        'Strict majority margin', total < Fraction(497667, 10**6) < Fraction(249, 500)
    )
    chk.check('Full binary class', 1 - total > Fraction(251, 500))
    chk.check('Class one modulo three', 3 * (1 - total) - 1 > Fraction(253, 500))
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
