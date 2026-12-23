"""Check the inverse branches for both heads and the prefix constants.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/evidence/main.py
Both modes take a few seconds or less and need only the repository
environment. Use Python integers and fractions, with no input files.
The search covers 76 offsets per head. The proof supplies the pruning
bounds, all longer offsets, the rotation count and the escape argument.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser, word_affine

SCALE = 2**12


def check_head(checker: Checker, word: str, constant: int) -> None:
    """Invert one bit at a time, retaining all possible visitors."""
    checker.check(
        f'Affine numerator for {word}',
        word_affine(tuple(map(int, word))) == (8, constant),
    )
    # At a node the site is (2^length * 3^h * n + z) / SCALE.
    # The path records the reverse bits in the order of inversion.
    stack = [
        (d, offset, '', 8, 2**d * constant + SCALE * offset)
        for d in range(5)
        for offset in ([0] if d == 0 else range(1, 5 * 2**d, 2))
    ]
    checker.check(f'Initial offsets for {word}', len(stack) == 76)
    crossings = []
    nodes = 0
    while stack:
        d, offset, path, h, z = stack.pop()
        nodes += 1
        length = d + len(path)
        if z < 0 or (h > 0 and z == 0):
            checker.check(f'Invalid offset for {word} at {(d, offset, path)}', False)
            return
        if 2**length * 3**h < SCALE:
            crossings.append((d, offset, path, h, z))
            continue
        if h == 0:
            if length == 12 and z != 0:
                checker.check(f'Nonzero offset at unit slope for {word}', False)
                return
            continue
        # Even the all-odd lower bounds through h more odd inversions suffice.
        if length + h > 12 and (z + SCALE) * 2**h > SCALE * 3**h:
            continue

        stack.append((d, offset, path + '0', h, 2 * z))
        previous, remainder = divmod(2 * z - SCALE, 3)
        if not remainder:
            stack.append((d, offset, path + '1', h - 1, previous))

    expected = [] if constant == 9137 else [(0, 0, '11', 6, 4 * 489)]
    checker.check(f'Nodes for {word}', nodes == {9137: 506, 9521: 460}[constant])
    checker.check(
        f'First crossings for {word} in {nodes} nodes',
        crossings == expected,
        str(crossings),
    )


def check_prefixes(checker: Checker) -> None:
    """Evaluate the two block maps and the four ends of the quadratic pieces."""
    beta = Fraction(81, 64)
    ratio = Fraction(3**12, 2**19)
    target = Fraction(384, 6561) / (ratio - 1)
    u = (6561 * target - 9137) / SCALE - 1
    left = Fraction(56, 17)
    start = (u - left) / (4 - left)
    checker.check(
        'Coincidence after the two heads',
        6561 * target - 9137 == 6561 * ratio * target - 9521
        and 4 < target < Fraction(9, 2)
        and Fraction(2, 5) < start < Fraction(3, 5),
    )
    for word, shift in [('111010', Fraction(7, 8)), ('110110', Fraction(17, 16))]:
        for origin in (0, 1):
            value = Fraction(origin)
            for bit in map(int, word):
                value = (value - (1 - bit)) * 3**bit / 2
            checker.check(f'Map of {word} at {origin}', value == beta * origin - shift)

    delta = (beta - 1) / 8
    threshold = 9 * delta / beta
    factor = Fraction(6, 5)
    checker.check(
        'Breakpoints and concavity',
        threshold == Fraction(17, 72) and beta**2 > factor,
    )
    for z in (0, threshold, 1 - threshold, 1):
        images = (beta * z + delta, beta * z - 9 * delta)
        weight = sum(max(0, y * (1 - y)) for y in images)
        checker.check(f'Branching inequality at {z}', weight > factor * z * (1 - z))

    checker.check(
        'Position after errors and final approach',
        left + (4 - left) * Fraction(9, 10) + Fraction(1, 25) < Fraction(399, 100)
        and Fraction(28, 25) ** 52 > 275,
    )
    checker.check(
        'Exponents in the two counts',
        9**9492 > 8**9492 * 3**1016 and 3**4 < beta**19,
    )


def main() -> int:
    """Run the complete finite checks in both modes."""
    evidence_parser('Check the two heads and the branching constants.').parse_args()
    checker = Checker()
    checker.check(
        'Pruning at d at least five',
        (32 * 9137 + SCALE) * 2**8 > SCALE * 3**8,
    )
    check_head(checker, '111101110001', 9137)
    check_head(checker, '111101101001', 9521)
    check_prefixes(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
