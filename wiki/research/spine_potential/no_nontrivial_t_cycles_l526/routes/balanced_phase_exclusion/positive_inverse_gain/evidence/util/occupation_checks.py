"""Literal witnesses for the nonlocal occupation attempts.

Integer arithmetic only. Every constructed word is replayed against U.
The family conclusions use occupation_attempts.md, not this finite grid.
"""

from __future__ import annotations

from fractions import Fraction


def odd_step(n: int) -> tuple[int, int]:
    value = 3 * n + 1
    exponent = (value & -value).bit_length() - 1
    return value >> exponent, exponent


def affine_word(word: tuple[int, ...]) -> tuple[int, int]:
    carry, total = 0, 0
    for exponent in word:
        carry = 3 * carry + 2**total
        total += exponent
    return carry, total


def balanced_word(length: int) -> tuple[int, ...]:
    cumulative = [0] + [(3**j).bit_length() - 1 for j in range(1, length)]
    cumulative.append((3**length).bit_length())
    return tuple(right - left for left, right in zip(cumulative, cumulative[1:]))


def lift(word: tuple[int, ...], minimum: int = 200001) -> tuple[int, int]:
    carry, total = affine_word(word)
    modulus = 3**len(word)
    difference = 2**total - modulus
    if difference <= 0:
        raise ValueError("The full multiplier must be below one")
    minimum = max(minimum, carry // difference + 1)
    residue = carry * pow(2**total, -1, modulus) % modulus
    root = residue + max(0, (minimum - residue + modulus - 1) // modulus) * modulus
    if root % 2 == 0:
        root += modulus
    start, remainder = divmod(2**total * root - carry, modulus)
    if remainder:
        raise ValueError("The affine lift is not integral")
    return root, start


def first_descent_word(start: int, root: int, word: tuple[int, ...]) -> bool:
    n = start
    for index, exponent in enumerate(word):
        n, actual = odd_step(n)
        if actual != exponent or (index + 1 < len(word) and n <= start):
            return False
    return n == root < start and root > 200000


def digit_sum(n: int) -> int:
    total = 0
    while n:
        n, digit = divmod(n, 3)
        total += digit
    return total


def occupation_checks() -> dict[str, bool]:
    words = ((1, 2, 1, 1, 3), (1, 1, 1, 1, 3, 1, 1, 3, 1, 3))
    root, starts = 213563, (224987, 237023)
    rows_ok = all(first_descent_word(start, root, word) for start, word in zip(starts, words, strict=True))
    squared_mass = sum(
        (Fraction(3**len(word), 2**sum(word))**2 for word in words), Fraction(0)
    )
    rows_ok = rows_ok and squared_mass == Fraction(7356619665, 4294967296) > 1

    lifts_ok = True
    for length in (1, 2, 5, 41, 306, 971):
        word = balanced_word(length)
        root, start = lift(word)
        carry, total = affine_word(word)
        cumulative = 0
        for index, exponent in enumerate(word[:-1], start=1):
            cumulative += exponent
            lifts_ok = lifts_ok and exponent >= 1 and 2**cumulative < 3**index
        lifts_ok = (
            lifts_ok and word[-1] >= 1 and first_descent_word(start, root, word)
            and root < start < 2 * root
            and 3**length < 2**total < 2 * 3**length
            and 2**total * root == 3**length * start + carry
        )
    threshold_ok = sum(balanced_word(971)) == 1539 and (
        600000 * 2**1539 < (600000 + 971) * 3**971
    )

    chain_ok = True
    for depth in range(1, 30):
        n = 2 * 3**depth - 1
        child = (2 * n - 1) // 3
        chain_ok = chain_ok and odd_step(child) == (n, 1)
        chain_ok = chain_ok and digit_sum(child) - digit_sum(n) == -2

    family_ok = True
    for depth in (1, 2, 5, 12):
        width = 0
        while 3**width <= 2**depth:
            width += 1
        for count in (4, 8, 16):
            coefficient = sum(3**(width * i) for i in range(count))
            n, child = 3**depth * coefficient - 1, 2**depth * coefficient - 1
            cursor = n
            for _ in range(depth):
                numerator = 2 * cursor - 1
                family_ok = family_ok and numerator % 3 == 0
                predecessor = numerator // 3
                family_ok = family_ok and odd_step(predecessor) == (cursor, 1)
                cursor = predecessor
            expected = (
                (count - 1) * (digit_sum(2**depth) - 1)
                + digit_sum(2**depth - 1) - 2 * depth
            )
            family_ok = (
                family_ok and cursor == child and n % 2 == child % 2 == 1
                and digit_sum(n) == count - 1 + 2 * depth
                and digit_sum(child) - digit_sum(n) == expected
                and digit_sum(2**depth) >= 2
            )
    explicit_ok = (
        (3**13 - 5) // 2 == 797159 and 3**12 - 2 == 531439
        and odd_step(531439) == (797159, 1)
        and digit_sum(531439) - digit_sum(797159) == 10
    )
    return {
        "two complete first-descent sources give the exact scalar row obstruction": rows_ok,
        "balanced words have literal positive odd first-descent lifts": lifts_ok,
        "the length-971 word exceeds the required time-credit threshold": threshold_ok,
        "full-digit weight pays each tested exponent-one shadow term": chain_ok,
        "separated high-digit families survive every tested full block": family_ok,
        "the full-digit row fails at the explicit off-F root 797159": explicit_ok,
    }
