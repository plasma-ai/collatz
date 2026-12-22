"""Check the finite calculations in the eight-history proof of L14033.

Run from the claim directory with
uv run --no-sync python evidence/main.py

Both modes run all checks in under a second on a typical development
machine. Use integer and rational arithmetic and the repository's checker.
The tests cover the phase intervals, the return to zero, the exponent
ranges, the moment constant and finite instances of recovering power
sums. They do not test an orbit or the external lower bound.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb

from tools import Checker, evidence_parser


def phases(chk: Checker) -> tuple[tuple[int, ...], set[int]]:
    """Bound all phases in units of one hundred thousandth."""
    chk.check('Logarithm bracket', 2**158496 < 3**100000 < 2**158497)
    scale = 100000
    low, high = 2 * scale - 158497, 2 * scale - 158496
    padding = scale // 500
    width = 6 * high - 2 * scale
    chk.check('Two eligible dates force a fall', scale - high > width)

    # A nonzero step after zero puts u in [-2w, D-c].
    left, right = -padding, 5 * high - 2 * scale
    chk.check('Initial phase upper bound', right < 7600)
    steps = []
    forced = set()
    previous = 0
    for j, start in enumerate((415, 830, 245, 660, 75, 490, 905), 1):
        whole, lower = divmod(j * low, scale)
        upper = j * high - whole * scale
        chk.check(
            f'Fractional phase bracket at distance {j}',
            start * 100 < lower <= upper < (start + 1) * 100,
        )
        chk.check(
            f'No wrap at distance {j}',
            left + lower >= -padding and right + upper < scale - padding,
        )
        if j <= 4:
            chk.check(
                f'Safe interval avoided at distance {j}',
                right + upper < 53000 or left + lower > 54000,
            )
        # At six use the strict D+2w < 6c-2 with the same c on both sides.
        if left + lower > width or (j == 6 and whole == 2):
            forced.add(j)
        steps.append(2 - whole + previous)
        previous = whole
    chk.check('Ineligible dates', forced == {2, 4, 6, 7})
    chk.check('Rotation increments', tuple(steps) == (2, 2, 1, 2, 1, 2, 2))
    return tuple(steps), forced


def surviving(steps: tuple[int, ...], forced: set[int]) -> list[set[int]]:
    """Enumerate nonzero carries that have yet to return to zero."""
    states = [{-v // 3 for v in range(1, 9) if v % 3 == 0}]
    for j, f in enumerate(steps, 1):
        choices = (0,) if j in forced else range(-8, 9)
        numerators = {2**f * u - v for u in states[-1] for v in choices}
        states.append({n // 3 for n in numerators if n and n % 3 == 0})
    return states


def moments(chk: Checker) -> None:
    """Test the triangular power-sum recovery including repeated terms."""
    for length in range(1, 9):
        seen = set()
        for row in combinations_with_replacement(range(5), length):
            sums = tuple(sum(k**j for k in row) for j in range(1, length + 1))
            seen.add(sums)
        chk.check(
            f'Newton recovery at length {length}', len(seen) == comb(length + 4, 4)
        )

    value = sum(comb(8, j) ** 2 for j in range(9))
    chk.check('Sixteenth moment', value == comb(16, 8) == 12870)
    chk.check('Log moment upper bound', 2**47 * value**20 > 65536**20)
    chk.check('Exponent below one eleventh', 11 * 49024 * 47 < 8 * 158496 * 20)


def ranges(chk: Checker) -> None:
    """Test every group size at the worst endpoint for each estimate."""
    lower = Fraction(0)
    loss = Fraction(413, 100)
    chk.check(
        'Source exponent with slack',
        Fraction(41163051, 10**7) + Fraction(1, 100) < loss,
    )
    for r, upper in (
        (8, Fraction(3, 10)),
        (5, Fraction(21, 50)),
        (3, Fraction(1, 2)),
        (1, Fraction(4, 5)),
    ):
        chk.check(f'Integer moment through {r}', upper * (8 + (loss - 1) * r) < 10)
        for u in range(1, 9):
            exponent = lower + (1 - lower) * (2 * u - min(u, r))
            chk.check(f'Group size {u} with {r} moments', exponent <= u)
        lower = upper

    chk.check('Isolated singleton', Fraction(7, 2) + loss < 10)
    for u in range(2, 9):
        for j in range(1, u + 1):
            exponent = lower * Fraction(j + 1, 2) + (1 - lower) * 2 * u
            chk.check(f'{u} shifts at {j} connected labels', exponent <= u)


def main() -> int:
    """Check every finite range in both modes."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    steps, forced = phases(chk)
    states = surviving(steps, forced)
    chk.check('Initial carries', states[0] == {-1, -2})
    chk.check('Even distances', all(states[j] == {-4} for j in (2, 4, 6)))
    chk.check('Seventh date closes the calculation', not states[7])
    chk.check('Sixth date is needed here', bool(surviving(steps, forced - {6})[-1]))
    moments(chk)
    ranges(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
