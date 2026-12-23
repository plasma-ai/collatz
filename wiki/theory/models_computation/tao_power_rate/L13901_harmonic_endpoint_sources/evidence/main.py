"""Check the signed shortcut row of L13901 with exact integers and fractions.

From the claim folder, run uv run --no-sync python evidence/main.py.
This uses the project evidence harness and the Python standard library.

Full mode covers dates 2 to 8, quick mode dates 2 to 5. Both take a few seconds
or less. Compare direct enumeration with the signed sources and two strict
arrival expansions. The checks cover finite identities only.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one positive shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def forward(n: int) -> tuple[list[Fraction], Fraction]:
    """Use the same output cutoff at both dates and count first hits separately."""
    limit = 1 << n
    row = [Fraction()] * (limit + 1)
    hits = Fraction()
    for x in range(1, limit**2 + 1):
        y = x
        seen = y == 1
        for _ in range(n - 1):
            y = step(y)
            seen |= y == 1
        if y <= limit:
            row[y] -= Fraction(1, x)
        y = step(y)
        if y <= limit:
            row[y] += Fraction(1, x)
        if not seen and y != 1 and step(y) == 1:
            hits += Fraction(1, x)
    return row, hits


def parents(y: int) -> tuple[int, ...]:
    """Return every positive predecessor of y."""
    if y % 3 == 2:
        return 2 * y, (2 * y - 1) // 3
    return (2 * y,)


@cache
def numerator(i: int, y: int) -> Fraction:
    """Evaluate the periodic numerator K_i of the card."""
    if i == 0:
        return Fraction(1)
    value = numerator(i - 1, 2 * y) / 2
    if y % 3 == 2:
        value += 3 * numerator(i - 1, (2 * y - 1) // 3) / 2
    return value


def band(i: int, y: int) -> Fraction:
    """Cut the increment at its ternary scale."""
    if i == 0:
        return Fraction(1, y)
    if y <= 3 ** (i - 1):
        return Fraction()
    return (numerator(i, y) - numerator(i - 1, y)) / y


def sources(n: int, y: int) -> Fraction:
    """Push every signed source to date n without any intermediate cutoff."""
    if n == 0:
        return Fraction()
    value = -band(n, y)
    if n == 1:
        value -= Fraction(1, y)
    for x in parents(y):
        value += band(n - 1, x) + sources(n - 1, x)
    return value


def arrivals(v: int, n: int, b: int) -> list[Fraction]:
    """Weight inverse gap words by v/x and attach every initial halving run."""
    row = [Fraction()] * (n + 1)
    stack = [(v, 0)]
    threshold = v**b
    while stack:
        y, h = stack.pop()
        for a in range(n - h + 1):
            row[h + a] += Fraction(v, y << a)
        for gap in range(1, n - h + 1):
            x, remainder = divmod((y << gap) - 1, 3)
            if not remainder and x**b > threshold << (h + gap):
                stack.append((x, h + gap))
    return row


def split(n: int, b: int) -> list[Fraction]:
    """Keep every suffix through the last uninterrupted weak tilt inequality."""
    limit = 1 << n
    row = [Fraction()] * (limit + 1)
    # A retained cut has v <= 2**(n/b) times the output cutoff.
    for v in range(1, (limit << ((n + b - 1) // b)) + 1):
        mass = arrivals(v, n, b)
        y = v
        for d in range(n + 1):
            if y**b << d < v**b:
                break
            if y <= limit:
                h = n - d
                row[y] += (mass[h] - (mass[h - 1] if h else 0)) / v
            y = step(y)
    return row


def main() -> int:
    """Compare every output cell and check the mass at the ordinary cycle."""
    args = evidence_parser(__doc__).parse_args()
    last = 5 if args.quick else 8
    chk = Checker()
    cells = 0
    for n in range(2, last + 1):
        direct, hits = forward(n)
        signed = [Fraction()] + [sources(n, y) for y in range(1, (1 << n) + 1)]
        if n == 2:
            expected = [
                Fraction(3, 4),
                Fraction(-5, 8),
                Fraction(-1, 12),
                Fraction(11, 80),
            ]
            chk.check(
                'Date two and the nonzero increment at four',
                direct[1:] == expected and band(2, 4) == Fraction(1, 8),
            )
            signed[4] += band(2, 4)
        chk.check(f'Signed source sum at date {n}', signed == direct)
        chk.check(f'First hits at date {n + 1}', direct[1] + direct[2] == hits)
        for b in (128, 257):
            chk.check(f'Cut at date {n} with tilt 1/{b}', split(n, b) == direct)
        cells += len(direct) - 1
    chk.check(
        'Output cells per tilt including zero entries',
        cells == (60 if args.quick else 508),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
