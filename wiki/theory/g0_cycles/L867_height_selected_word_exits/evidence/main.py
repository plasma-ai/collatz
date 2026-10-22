"""Check the finite reduction and literal controls for L867.

The proof-bearing finite domain is always complete. --quick reduces only
the supplementary selected-word grid. No cached output is consumed.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser

MINIMUM_LIMIT = 100_000
ODD_COUNT_LIMIT = 560
DESCENT_GUARD = 10_000


def step(n: int) -> int:
    """Take one literal shortcut step, with integer arithmetic."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def raw(n: int) -> tuple[int, tuple[int, int], list[int], list[int]]:
    """Read a complete positive raw run without its closed formula."""
    if n <= 0 or n % 2 == 0:
        raise ValueError('a positive odd input is required')
    bits, values = [], []
    while n % 2:
        bits.append(1)
        n = step(n)
        values.append(n)
    k = len(bits)
    while n % 2 == 0:
        bits.append(0)
        n = step(n)
        values.append(n)
    return n, (k, len(bits) - k), bits, values


def selected(n: int) -> tuple[int, tuple[int, ...], list[int], list[tuple[int, int]]]:
    """Select at the first complete boundary at the anchor's bit length."""
    if n <= 0 or n % 2 == 0:
        raise ValueError('a positive odd anchor is required')
    height = n.bit_length()
    bits, values, types = [], [], []
    while len(bits) < height:
        n, pair, run_bits, run_values = raw(n)
        bits.extend(run_bits)
        values.extend(run_values)
        types.append(pair)
    return n, tuple(bits), values, types


def affine(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Compose a word independently of the trajectory generator."""
    p, q, c = 1, 1, 0
    for bit in word:
        if bit:
            p *= 3
            c = 3 * c + q
        q *= 2
    return p, q, c


def literal_word(n: int, word: tuple[int, ...]) -> int | None:
    """Replay a prescribed word; a complete copy must end odd."""
    for bit in word:
        if n % 2 != bit:
            return None
        n = step(n)
    return n if n % 2 else None


def valuation_two(n: int) -> int:
    """Return a finite binary valuation, refusing zero."""
    if n == 0:
        raise ValueError('zero has no finite valuation')
    n = abs(n)
    return (n & -n).bit_length() - 1


def free_three(n: int) -> int:
    """Remove powers of three from a nonzero magnitude."""
    if n == 0:
        raise ValueError('a nonzero magnitude is required')
    n = abs(n)
    while n % 3 == 0:
        n //= 3
    return n


def first_descent(n: int, guard: int = DESCENT_GUARD) -> int:
    """Return the first strictly descending time, failing on exhaustion."""
    x = n
    for count in range(1, guard + 1):
        x = step(x)
        if x < n:
            return count
    raise RuntimeError(f'no descent certified for {n} within {guard} steps')


def reduction_constants(checker: Checker) -> None:
    """Check all rational and finite odd-count comparisons in the proof."""
    checker.check('upper growth bracket', 3**5 < 2**8)
    checker.check('lower growth bracket', 3**12 > 2**19)
    checker.check('even-step loss', 4 * 5**3 < 8**3)
    checker.check(
        'odd-count coefficient',
        (Fraction(8, 5) + Fraction(1, 40)) / (Fraction(1, 40) + Fraction(7, 18))
        == Fraction(585, 149)
        < 4,
    )
    checker.check('height base', 2**1390 > 240**10 * 560**143)
    checker.check('height propagation', 141**15 < 2 * 140**15)
    p = 1
    cases = 0
    for k in range(1, ODD_COUNT_LIMIT):
        p *= 3
        q = 1 << p.bit_length()
        checker.check(f'minimum bound at K={k}', k * q < 3 * MINIMUM_LIMIT * (q - p))
        cases += 1
    checker.check('complete odd-count interval', cases == 559)


def finite_minima(checker: Checker) -> None:
    """Recompute every path in the finite cycle-minimum reduction."""
    cases = 0
    longest = 0
    for n in range(3, MINIMUM_LIMIT, 2):
        length = first_descent(n)
        longest = max(longest, length)
        cases += 1
    checker.check('complete odd-minimum interval', cases == 49_999)
    checker.check('finite longest first descent', longest == 135)
    try:
        first_descent(1, guard=8)
    except RuntimeError:
        checker.check('descent guard rejects the trivial cycle', True)
    else:
        checker.check('descent guard rejects the trivial cycle', False)


def selected_grid(checker: Checker, maximum: int) -> None:
    """Compare the claimed bounds and exits with actual word repetitions."""
    cases = 0
    for x in range(3, maximum + 1, 2):
        y, word, _, types = selected(x)
        a, k, h = len(word), sum(word), x.bit_length()
        p, q, c = affine(word)
        coordinate = (p - q) * x + c
        good = (
            h <= a
            and a - sum(types[-1]) < h
            and 25 * a < 129 * h
            and 5 * k < 13 * h
            and len(types) <= (h + 1) // 2
            and p * x + c == q * y
            and coordinate == q * (y - x)
            and coordinate != 0
        )
        checker.check(f'selection at {x}', good)
        if coordinate == 0:
            continue
        copies = (valuation_two(coordinate) - 1) // a
        checker.check(
            f'exit at {x}',
            copies in (1, 2)
            and (p >= q or copies == 1)
            and literal_word(x, word * copies) is not None
            and literal_word(x, word * (copies + 1)) is None,
        )
        cases += 1
    checker.check('complete selected grid', cases == (maximum - 1) // 2)
    y, word, _, _ = selected(1)
    p, q, c = affine(word)
    checker.check(
        'excluded positive zero', y == 1 and word == (1, 0) and p - q + c == 0
    )
    checker.check('negative zero is outside scope', literal_word(-5, (1, 1, 0)) == -5)


def rank_controls(checker: Checker) -> None:
    """Preserve exact witnesses for the associated live rank construction."""
    for r in (14, 30, 46, 62, 126, 254):
        x = 8**r - 5
        y, word, values, types = selected(x)
        expected_word = (1, 1, 0) * r + (0, 0)
        p, q, c = affine(word)
        checker.check(
            f'ascending selected family r={r}',
            y == (9**r - 5) // 4
            and y > x
            and word == expected_word
            and len(word) == 3 * r + 2
            and x.bit_length() == 3 * r
            and types == [(2, 1)] * (r - 1) + [(2, 3)]
            and min(values) > x
            and raw(x)[1] == raw(y)[1] == (2, 1)
            and x % 3 != 0
            and y % 3 != 0
            and (p, q, c) == (9**r, 4 * 8**r, 5 * (9**r - 8**r)),
        )
        checker.check(
            'family is a maximal selected exit',
            (valuation_two((p - q) * x + c) - 1) // len(word) == 1,
        )
    x = 1_152_771_578_875
    y, word, values, types = selected(x)
    checker.check(
        'digit-count failure with matching exact types',
        y == 1_332_496_451_243
        and (x.bit_count(), y.bit_count()) == (22, 24)
        and len(word) == 41
        and sum(word) == 26
        and types == [(2, 1)] * 3 + [(1, 1)] + [(2, 1)] * 8 + [(1, 1), (2, 2)]
        and min(values) > x
        and raw(x)[1] == raw(y)[1] == (2, 1)
        and x % 3 != 0,
    )
    p, q, c = affine(word)
    checker.check(
        'digit witness is a maximal selected exit',
        (valuation_two((p - q) * x + c) - 1) // len(word) == 1,
    )
    anchors = (31, 121, 175, 167, 911, 325)
    lengths, counts = [], []
    maximum_climb = 0
    for x, expected in pairwise(anchors):
        y, word, values, types = selected(x)
        maximum_climb = max(maximum_climb, *(k for k, _ in types))
        p, q, c = affine(word)
        checker.check(
            'fixed-floor renewal',
            y == expected
            and min(values) >= 31
            and (valuation_two((p - q) * x + c) - 1) // len(word) == 1,
        )
        lengths.append(len(word))
        counts.append(sum(word))
    _, _, values, _ = selected(anchors[-1])
    first_below = next((value for value in values if value < 31), None)
    checker.check(
        'five renewals at cap six',
        lengths == [6, 9, 8, 15, 11]
        and counts == [5, 6, 5, 11, 6]
        and maximum_climb == 6
        and first_below == 23,
    )
    coordinates, ranks, normalized = [], [], []
    for x in (31, 121, 175):
        y, word, _, _ = selected(x)
        p, q, c = affine(word)
        coordinate = (p - q) * x + c
        coordinates.append(coordinate)
        ranks.append(free_three(coordinate))
        normalized.append(free_three(y - x))
    checker.check(
        'moving selected-word coordinate ranks fail',
        coordinates == [5760, 27648, -2048]
        and ranks == [640, 1024, 2048]
        and normalized == [10, 2, 8],
    )
    anchors = (827503, 9554395, 6128635, 3931193, 1120735, 1278031)
    lengths, counts = [], []
    maximum_climb = 0
    for x, expected in pairwise(anchors):
        y, word, values, types = selected(x)
        maximum_climb = max(maximum_climb, *(k for k, _ in types), raw(y)[1][0])
        p, q, c = affine(word)
        checker.check(
            'cap-five budget witness',
            y == expected
            and min(values) > anchors[0]
            and (valuation_two((p - q) * x + c) - 1) // len(word) == 1,
        )
        lengths.append(len(word))
        counts.append(sum(word))
    checker.check(
        'five renewals violate the proposed M budget',
        lengths == [25, 26, 26, 24, 22]
        and counts == [18, 16, 16, 14, 14]
        and maximum_climb == 5
        and anchors[0] % 3 != 0,
    )


def main() -> int:
    """Run the complete finite proof and the declared supplementary controls."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    reduction_constants(checker)
    finite_minima(checker)
    selected_grid(checker, 1001 if args.quick else 20001)
    rank_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
