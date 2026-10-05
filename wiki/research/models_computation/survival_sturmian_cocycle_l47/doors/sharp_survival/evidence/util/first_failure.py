"""Exact finite interfaces for phase transfer and conditional failure laws.

No numerical phase profile is treated as a certificate. Raw parity words
check first-failure weights; integer trajectories check the conditional
residue census. The strict reset, empty half-mass, finite moment remainder,
and high-excess cylinder each have a separate boundary control.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

from util.positive_walk import height_ratios, probability

from tools import Checker


def first_failure(word: tuple[int, ...]) -> tuple[int, int] | None:
    """Return the first failed length and its weight, using exact powers."""
    weight = 0
    threes = 1
    for length, bit in enumerate(word, 1):
        weight += bit
        threes *= 3**bit
        if threes <= 2**length:
            return length, weight
    return None


def parity_word(start: int, length: int, offset: int) -> tuple[int, ...]:
    """Read actual shortcut-map parities from an integer representative."""
    word = []
    value = start
    for _ in range(length):
        bit = value % 2
        word.append(bit)
        value = (3 * value + offset) // 2 if bit else value // 2
    return tuple(word)


def weight_total(layers: list[dict[int, int]], weight: int) -> int:
    """Sum the complete weight column, with the formal empty word."""
    if weight == 0:
        return 1
    return sum(
        layers[n].get(weight, 0)
        for n in range(weight, (3**weight).bit_length())
    )


def check_first_failure(
    checker: Checker, layers: list[dict[int, int]], quick: bool
) -> None:
    """Check the finite sources of the two new analytic arguments."""
    counts = [sum(row.values()) for row in layers]
    horizon = len(layers) - 1
    crossings = {}
    for d in range(1, horizon + 1):
        length = (3**d).bit_length()
        if length > horizon:
            break
        crossings[length] = d, weight_total(layers, d - 1)

    tail = counts[horizon]
    tail_ok = True
    for k in range(horizon - 1, 0, -1):
        loss = crossings.get(k + 1, (0, 0))[1]
        tail += loss * 2 ** (horizon - k - 1)
        tail_ok &= counts[k] * 2 ** (horizon - k) == tail
    checker.check(
        f'future-loss transform retains every conditional tail through {horizon}',
        tail_ok,
    )
    crossing_mass = sum(
        (Fraction(count, 2**length) for length, (_, count) in crossings.items()),
        Fraction(0),
    )
    remainder = Fraction(counts[horizon], 2**horizon)
    checker.check(
        'empty seed gives half-mass, with the exact finite cancellation remainder',
        crossing_mass + remainder == Fraction(1, 2)
        and -Fraction(1, 2) + crossing_mass == -remainder
        and crossing_mass + remainder != 1,
    )

    enum_length = 9 if quick else 12
    failures: Counter[tuple[int, int]] = Counter()
    survivors = 0
    for word in product((0, 1), repeat=enum_length):
        failed = first_failure(word)
        if failed is None:
            survivors += 1
        else:
            failures[failed] += 1
    crossing_ok = survivors == counts[enum_length]
    conditional_ok = True
    for k in range(1, enum_length):
        represented = survivors
        for (length, d), count in failures.items():
            if length <= k:
                continue
            represented += count
            expected = weight_total(layers, d - 1) * 2 ** (enum_length - length)
            crossing_ok &= length == (3**d).bit_length() and count == expected
            conditional_ok &= d >= min(layers[k])
        conditional_ok &= represented == counts[k] * 2 ** (enum_length - k)
    checker.check(
        f'raw words give the conditional crossing-weight law through {enum_length}',
        crossing_ok and conditional_ok,
    )

    residue_limit = 7 if quick else 10
    residue_ok = True
    for length in range(2, residue_limit + 1):
        for offset in (-1, 1, 3):
            prefix_counts = [0] * (length + 1)
            for start in range(2**length):
                failed = first_failure(parity_word(start, length, offset))
                first = failed[0] if failed is not None else length + 1
                for k in range(1, first):
                    prefix_counts[k] += 1
            residue_ok &= all(
                prefix_counts[k] == 2 ** (length - k) * counts[k]
                for k in range(1, length + 1)
            )
    checker.check(
        f'conditional residue fractions for three odd offsets through {residue_limit}',
        residue_ok,
    )

    moment_ok = True
    omission_detected = False
    for k in range(1, enum_length):
        remaining = enum_length - k
        tails = [
            Fraction(counts[k + ell], 2**ell * counts[k])
            for ell in range(remaining + 1)
        ]
        for mark in (Fraction(5, 4), Fraction(3, 2), Fraction(2)):
            uncensored = sum(
                mark**ell * (tails[ell - 1] - tails[ell])
                for ell in range(1, remaining + 1)
            )
            censored = uncensored + mark ** (remaining + 1) * tails[-1]
            via_tails = 1 + (mark - 1) * sum(
                mark**ell * value for ell, value in enumerate(tails)
            )
            moment_ok &= censored == via_tails
            omission_detected |= uncensored != via_tails
    checker.check(
        'finite conditional moment identity keeps its censored terminal mass',
        moment_ok and omission_detected,
    )

    # This abstract phase is not an attainable positive-prefix endpoint.
    # It is exactly where the all-phase crossing formula needs its ceiling.
    ratios = [Fraction(2, 2**ell) for ell in range(4)]
    strict_reset = next(ell for ell in range(1, 4) if ratios[ell] <= 1)
    weak_reset = next(ell for ell in range(1, 4) if ratios[ell] < 1)
    checker.check(
        'strict crossing at height beta has delay one; a weak reset delays it',
        strict_reset == 1 and weak_reset == 2,
    )

    kernel_limit = 7 if quick else 9
    word_heights = {
        n: [(word, height_ratios(word)) for word in product((0, 1), repeat=n)]
        for n in range(kernel_limit + 1)
    }
    kernel_ok = True
    for n in range(3, kernel_limit + 1):
        outer = n // 3
        middle = n - 2 * outer
        for initial in (Fraction(1), Fraction(3, 2), Fraction(2), Fraction(9, 4)):
            first_row = Counter(
                sum(word)
                for word, heights in word_heights[outer]
                if all(initial * h > 1 for h in heights[1:])
            )
            endpoint_row = Counter(
                sum(word)
                for word, heights in word_heights[n]
                if all(initial * h > 1 for h in heights[1:])
            )
            for a, count in endpoint_row.items():
                endpoint = initial * Fraction(3**a, 2**n)
                last_row = Counter(
                    sum(word)
                    for word, heights in word_heights[outer]
                    if max(heights[1:]) < endpoint
                )
                for p in (Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)):
                    actual = count * p**a * (1 - p) ** (n - a)
                    middle_atom = max(
                        comb(middle, b) * p**b * (1 - p) ** (middle - b)
                        for b in range(middle + 1)
                    )
                    upper = probability(first_row, outer, p) * middle_atom
                    upper *= probability(last_row, outer, p)
                    kernel_ok &= actual <= upper
    checker.check(
        f'two-height block bound at four initial heights through {kernel_limit}',
        kernel_ok,
    )

    high_ok = True
    lift_limit = 4 if quick else 6
    for remaining in range(1, lift_limit + 1):
        k = 1
        while 3**k <= 2 ** (k + remaining):
            k += 1
        for offset in (-1, 1, 3):
            residue = -offset % (2**k)
            extensions = set()
            for lift in range(2**remaining):
                start = residue + 2**k * lift
                word = parity_word(start, k + remaining, offset)
                high_ok &= word[:k] == (1,) * k and first_failure(word) is None
                extensions.add(word[k:])
            high_ok &= extensions == set(product((0, 1), repeat=remaining))
    checker.check(
        f'high all-ones residue cylinders allow all extensions through {lift_limit}',
        high_ok,
    )
