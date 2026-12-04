"""Exact common-base counts, open carry compression, and native controls."""

from __future__ import annotations

from collections import defaultdict
from itertools import pairwise, product

from .carry_kernels import characteristic, driver, interval
from .native import require


def native(x: int, exponent: int) -> int | None:
    """Apply the partial native integer gap map."""
    if exponent == 1:
        return None if x % 3 else 2 * x // 3
    return (4 * x + 1) // 3


def initial(diameter: int) -> dict[tuple[int, int], int]:
    """Place unit mass on each ordered confined starting tuple."""
    return {(u, v): 1 for v in range(2, diameter + 1) for u in range(1, v)}


def letter_step(
    current: dict[tuple[int, int], int],
    diameter: int,
    exponent: int,
) -> dict[tuple[int, int], int]:
    """Advance all original-base class masses through one native letter."""
    result = defaultdict(int)
    for (u, v), mass in current.items():
        for residue in (0,) if exponent == 1 else range(3):
            values = [native(residue + t, exponent) for t in (0, u, v)]
            if None in values:
                continue
            x, y = values[1] - values[0], values[2] - values[0]
            if 0 < x < y <= diameter:
                result[x, y] += mass
    return dict(result)


def letterwise(diameter: int, word: tuple[int, ...]) -> dict[tuple[int, int], int]:
    """Return the complete endpoint-mass map by single-letter transport."""
    current = initial(diameter)
    for exponent in word:
        current = letter_step(current, diameter, exponent)
    return current


def compressed(diameter: int, word: tuple[int, ...]) -> dict[tuple[int, int], int]:
    """Return the same map by open B-followed-by-A carry groups."""
    require(word and word[0] == 2, 'initial B')
    positions = [i for i, exponent in enumerate(word) if exponent == 2] + [len(word)]
    current = initial(diameter)
    for i, j in pairwise(positions):
        g = j - i
        denominator, end, peak = 3**g, 2 ** (g - 1), 3 ** (g - 1)
        result = defaultdict(int)
        for (u, v), mass in current.items():
            for x in interval(4 * u, denominator):
                for y in interval(4 * v, denominator):
                    a, b = denominator * x - 4 * u, denominator * y - 4 * v
                    width = max(0, a, b) - min(0, a, b)
                    if width <= 2 and 0 < x < y and peak * y <= diameter:
                        result[end * x, end * y] += mass * (3 - width)
        current = dict(result)
    return current


def literal_count(diameter: int, word: tuple[int, ...]) -> int:
    """Count surviving ordinary base representatives without carry compression."""
    total = 0
    for source in range(3 ** len(word)):
        for u, v in initial(diameter):
            values = [source, source + u, source + v]
            for exponent in word:
                values = [native(t, exponent) for t in values]
                if None in values or values[-1] - values[0] > diameter:
                    break
            else:
                total += 1
    return total


def counts() -> None:
    """Check base-class counts, anchored lifetimes, and finite lower families."""
    for n in range(1, 6):
        for word in product((1, 2), repeat=n):
            require(
                sum(letterwise(5, word).values()) == literal_count(5, word),
                'base-class count',
                word,
            )
    for diameter, lifetime in (
        (6, 7),
        (12, 7),
        (24, 16),
        (48, 16),
        (96, 53),
        (192, 53),
        (384, 53),
        (768, 53),
    ):
        current = initial(diameter)
        samples = {}
        for n, exponent in enumerate(driver(70), 1):
            current = letter_step(current, diameter, exponent)
            samples[n] = sum(current.values())
            if not current:
                break
        require(n - 1 == lifetime and not current, 'anchored triple lifetime', diameter)
        if diameter >= 96:
            require(
                [samples[j] for j in (41, 52, 53, 54)] == [80, 480, 1440, 0],
                'anchored masses',
                diameter,
            )
    # Universal finite lower family: each of the first n divisions is exact.
    for n in range(1, 31):
        for t in (1, 2, 7):
            values = [3**n * (t + i) for i in range(3)]
            for exponent in driver(n):
                values = [native(x, exponent) for x in values]
                require(
                    None not in values and values[-1] - values[0] < 4 * 3**n,
                    'zero-correction family',
                    n,
                    t,
                )


def open_maps() -> None:
    """Compare complete compressed and letterwise endpoint dictionaries."""
    checked = 0
    for n in range(1, 9):
        for tail in product((1, 2), repeat=n - 1):
            word = (2, *tail)
            for diameter in (6, 12):
                require(
                    compressed(diameter, word) == letterwise(diameter, word),
                    'compressed endpoint masses',
                    diameter,
                    word,
                )
                checked += 1
    for diameter in (24, 48, 96):
        for q in (5, 12, 41, 53):
            word = characteristic(q)
            require(
                compressed(diameter, word) == letterwise(diameter, word),
                'characteristic endpoint masses',
                diameter,
                q,
            )
            checked += 1
    require(checked == 522, 'declared open-map scope')


def five_step(x: int, exponent: int) -> int | None:
    """Apply a guarded multiplier-five block with its native digit."""
    digit = 2**exponent * x % 5
    if digit not in [2**j for j in range(exponent)]:
        return None
    return (2**exponent * x - digit) // 5


def five_pair(word: tuple[int, ...]) -> None:
    """Construct and replay one positive gap-one pair for a finite word."""
    residue, image, modulus, multiplier = 0, 0, 1, 1
    for exponent in word:
        wanted = 3 if exponent == 2 else 2
        lift = (wanted - image) * pow(multiplier, -1, 5) % 5
        residue += modulus * lift
        image = five_step(image + multiplier * lift, exponent)
        require(image is not None, 'five lower guard')
        modulus *= 5
        multiplier *= 2**exponent
    values = [residue + modulus, residue + modulus + 1]
    for exponent in word:
        values = [five_step(x, exponent) for x in values]
        require(
            None not in values and values[0] > 0 and values[1] - values[0] == 1,
            'five native pair',
            word,
        )


def controls() -> None:
    """Replay the native counterexamples and sign/multiplier controls."""
    expected = (
        (410, 412, 424),
        (547, 549, 565),
        (729, 732, 753),
        (486, 488, 502),
        (648, 651, 669),
        (432, 434, 446),
    )
    values = expected[0]
    for exponent, row in zip(driver(5), expected[1:]):
        values = tuple(native(x, exponent) for x in values)
        require(
            values == row and 410 <= min(values) <= max(values) < 820,
            'common-cut relative return',
        )
        require(
            all(
                (x < 615) == (exponent == 2) for x in expected[expected.index(row) - 1]
            ),
            'common cut',
        )
    require(
        tuple(x - values[0] for x in values) == (0, 2, 14), 'relative return offsets'
    )
    for h in (1, 3, 5, 9, 21):
        d = (3 ** (h + 1) - 1) // 4
        require(
            [native(x, 2) for x in (-d, 0, d)] == [-(3**h), 0, 3**h],
            'unbounded triple valuation refund',
            h,
        )
    for x in range(-500, 501):
        for exponent in (1, 2):
            y, z = native(x, exponent), native(-x, exponent)
            require(
                (y is None and z is None) or (y is not None and z == -y),
                'signed mirror',
                x,
                exponent,
            )
    for n in range(1, 7):
        for word in product((2, 3), repeat=n):
            five_pair(word)
    for n in (5, 20, 100):
        sums = [0] + [(5**j).bit_length() for j in range(1, n + 1)]
        five_pair(tuple(sums[j + 1] - sums[j] for j in range(n)))
    require([five_step(x, 3) for x in (2, 3, 4)] == [3, 4, 6], 'five gap nonuniqueness')
    for a, sign, expected_cycle in ((3, -1, (5, 7, 10, 5)), (5, 1, (1, 3, 8, 4, 2, 1))):
        actual = [expected_cycle[0]]
        for _ in expected_cycle[1:]:
            x = actual[-1]
            actual.append((a * x + sign) // 2 if x % 2 else x // 2)
        require(tuple(actual) == expected_cycle, 'native control cycle', a, sign)
