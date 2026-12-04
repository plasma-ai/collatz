"""Exact author checks of the complete reduced padding domains in L12892.

Run from the repository root with uv run --no-sync python <this path>.
Integer/Fraction arithmetic; normally below two seconds. The proof supplies
the infinite-padding reduction. All failures below are decoder failures,
not failures of a height screen. No unlisted slope or internal gap is covered.
"""

from __future__ import annotations

import json
from collections.abc import Sequence
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(name: str, condition: bool) -> None:
    """Record an exact condition and stop on failure."""
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)


def numerator(word: Sequence[int]) -> int:
    """Return the reset numerator by exact composition."""
    n, total = 0, 0
    for a in word:
        n = 3 * n + 2**total * (2**a - 2)
        total += a
    return n


def valuation_integer(value: int, prime: int) -> int:
    """Return the prime valuation of a positive integer."""
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def valuation(value: F, prime: int) -> int:
    """Return the prime valuation of a positive rational."""
    return valuation_integer(value.numerator, prime) - valuation_integer(
        value.denominator, prime
    )


def bound(excess: int) -> int:
    """Return the largest height allowed by the proved integer inequality."""
    h = 1
    while 3 * 9 ** (h - 1) <= 2**excess * 7 ** (h - 1):
        h += 1
    return h - 1


def decode(c: int, length: int, total: int) -> tuple[int, ...] | None:
    """Peel the unique positive word with the prescribed type, if it exists."""
    if length < 1 or total < length or c <= 0 or c % 2 == 0:
        return None
    word, used = [], 0
    for remaining in range(length - 1, 0, -1):
        remainder = c - 3**remaining
        if remainder <= 0 or remainder % 2:
            return None
        a = valuation_integer(remainder, 2)
        if used + a + remaining - 1 >= total:
            return None
        word.append(a)
        used += a
        c = remainder // 2**a
    if c != 1 or total - used < 1:
        return None
    return (*word, total - used)


def reduced_targets(
    core: tuple[int, ...], kappa: F
) -> tuple[int, int, int, list[tuple[int, tuple[int, ...]]]]:
    """Check the complete padding domain supplied by the theorem."""
    q = kappa * numerator(core)
    j = max(0, 1 - valuation(q, 2))
    v = valuation(q, 3)
    lower, upper = max(0, -v), max(0, bound(sum(core) - len(core)) - v)
    hits = []
    for k in range(lower, upper + 1):
        source = (1,) * j + core + (1,) * k
        n = kappa * numerator(source)
        require(
            'reduced target numerator integral and even',
            n.denominator == 1 and n.numerator % 2 == 0,
        )
        length, total = len(source), sum(source)
        target = decode(n.numerator + 3**length - 2**total, length, total)
        if target is not None:
            require(
                'positive decode reconstructs both counts and numerator',
                min(target) >= 1
                and len(target) == length
                and sum(target) == total
                and numerator(target) == n,
            )
            hits.append((k, target))
    return j, lower, upper, hits


def decoder_calibration() -> None:
    """Check the decoder against retained words and rejection fixtures."""
    asset = (
        Path(__file__).resolve().parents[2]
        / 'L12891_reset_core_suppliers/evidence/assets/cores.json'
    )
    for row in json.loads(asset.read_text()):
        word = tuple(row['target'])
        c = numerator(word) + 3 ** len(word) - 2 ** sum(word)
        require(
            'retained-word decoder round trip', decode(c, len(word), sum(word)) == word
        )
    require('zero/nonpositive exponent domain rejected', decode(1, 2, 1) is None)
    require('wrong final numerator rejected', decode(23, 1, 5) is None)


def fixed_core_domains() -> None:
    """Check each displayed all-padding failure and finite run-length domain."""
    cases = (
        (F(2029, 3888), (5, 5), 4, 4, 22),
        (F(49, 72), (5,), 3, 1, 8),
        (F(167, 96), (5, 5, 5), 5, 0, 29),
        (F(379, 648), (5,), 3, 3, 10),
        (F(379, 648), (5, 5), 3, 3, 21),
    )
    for kappa, core, j, lower, upper in cases:
        result = reduced_targets(core, kappa)
        require(
            'complete displayed failure domain',
            result[:3] == (j, lower, upper) and not result[3],
        )
        print('all-padding failure', kappa, core, 'reduced domain', result[:3])
    positive_runs = {
        F(2029, 3888): {1, 3},
        F(49, 72): {2, 3},
        F(167, 96): {1, 2},
        F(379, 648): {3},
    }
    for kappa, expected in positive_runs.items():
        actual = {r for r in range(1, 17) if reduced_targets((5,) * r, kappa)[3]}
        require('complete run-length domain one through sixteen', actual == expected)
        print('run lengths with a decoder', kappa, sorted(actual))


def joint_domains() -> None:
    """Check every internal gap in each displayed joint-core domain."""
    for kappa, expected in (
        (F(49, 72), {2, 3, 4, 6, 7}),
        (F(95, 144), {3}),
        (F(95, 96), {3}),
        (F(683, 864), set()),
    ):
        actual = {
            g
            for g in range(65)
            if reduced_targets((5,) + (1,) * g + (5, 5, 5), kappa)[3]
        }
        require(
            'complete internal-gap domain zero through sixty-four', actual == expected
        )
        print('joint gaps with a decoder', kappa, sorted(actual))


def valuation_calibration() -> None:
    """Check the printed bounds and the complete short-word calibration."""
    require(
        'printed exact valuation bounds',
        [bound(e) for e in (4, 8, 12, 16)] == [7, 18, 29, 40],
    )
    count = 0
    for length in range(1, 6):
        for word in product(range(1, 8), repeat=length):
            if word[-1] == 1:
                continue
            e = sum(word) - length
            require(
                'short-word valuation calibration',
                valuation_integer(numerator(word), 3) <= bound(e),
            )
            count += 1
    require('short-word domain count', count == 16806)
    print('short-word valuation calibration', count)


def main() -> int:
    """Run the exact author evidence."""
    evidence_parser(__doc__).parse_args()
    decoder_calibration()
    fixed_core_domains()
    joint_domains()
    valuation_calibration()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
