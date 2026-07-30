#!/usr/bin/env python3
"""Independent forward-orbit attack on L563 clauses (a), (b), and (c).

The frozen author evidence constructs carries and then checks the resulting
formulae.  This leg goes in the opposite direction: it solves the follower
congruence, simulates every Syracuse block forward, and (on the small grid)
scans every smaller positive odd start.  All assertions use integers or
``Fraction``; the deterministic large-word sample has seed 563.
"""

from __future__ import annotations

import argparse
import itertools
import random
from fractions import Fraction


CHECKS = 0


def require(condition: bool, message: object) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def v2(value: int) -> int:
    require(value > 0, ("v2 domain", value))
    return (value & -value).bit_length() - 1


def carry_direct(word: tuple[int, ...], sign: int) -> tuple[int, int]:
    """Return the signed carry and total exponent from the displayed sum."""

    tau = len(word)
    budget = 0
    carry = 0
    for index, letter in enumerate(word):
        carry += sign * 3 ** (tau - 1 - index) * 2**budget
        budget += letter
    return carry, budget


def follower(word: tuple[int, ...], sign: int) -> tuple[int, int, int]:
    carry, budget = carry_direct(word, sign)
    modulus = 2 ** (budget + 1)
    start = (
        pow(3, -len(word), modulus) * (2**budget - carry)
    ) % modulus
    require(start != 0 and start % 2 == 1, ("odd nonzero follower", sign, word))
    return start, carry, budget


def simulate(
    start: int, word: tuple[int, ...], sign: int
) -> tuple[int, tuple[int, ...]] | None:
    value = start
    valuations: list[int] = []
    for letter in word:
        numerator = 3 * value + sign
        if numerator <= 0:
            return None
        valuation = v2(numerator)
        valuations.append(valuation)
        if valuation != letter:
            return None
        value = numerator // 2**valuation
        require(value > 0 and value % 2 == 1, ("positive odd endpoint", value))
    return value, tuple(valuations)


def telescope(word: tuple[int, ...]) -> int:
    tau = len(word)
    budget = 0
    total = 0
    for index, letter in enumerate(word):
        total += (
            3 ** (tau - 1 - index)
            * (2**letter - 2)
            * 2**budget
        )
        budget += letter
    return total


def prefix_subcritical(word: tuple[int, ...], constant: int = 2) -> bool:
    budget = 0
    for index, letter in enumerate(word, 1):
        budget += letter
        if 2**budget > 2**constant * 3**index:
            return False
    return True


def gamma_of(word: tuple[int, ...], sign: int) -> int:
    carry, budget = carry_direct(word, sign)
    modulus = 3 ** len(word)
    return carry * pow(2, -budget, modulus) % modulus


def peel_binary(gamma: int, depth: int, sign: int) -> tuple[int, ...]:
    """Reconstruct with the signed rule ``2^a gamma == sign (mod 3)``."""

    reversed_letters: list[int] = []
    value = gamma
    for index in range(depth, 0, -1):
        if (2 * value - sign) % 3 == 0:
            letter = 1
        else:
            require(
                (4 * value - sign) % 3 == 0,
                ("no signed binary peel", value, sign),
            )
            letter = 2
        reversed_letters.append(letter)
        value = ((2**letter * value - sign) // 3) % 3 ** (index - 1)
    return tuple(reversed(reversed_letters))


def unsigned_plus_peel(gamma: int, depth: int) -> tuple[int, ...]:
    """The frozen clause's displayed rule, deliberately ignoring the sign."""

    reversed_letters: list[int] = []
    value = gamma
    for index in range(depth, 0, -1):
        letter = 2 if value % 3 == 1 else 1
        reversed_letters.append(letter)
        value = ((2**letter * value - 1) // 3) % 3 ** (index - 1)
    return tuple(reversed(reversed_letters))


def excess_pattern(word: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(
        (letter - (1 if letter % 2 else 2)) // 2 for letter in word
    )


def check_case(
    word: tuple[int, ...], sign: int, scan_minimality: bool
) -> tuple[int, int]:
    start, carry, budget = follower(word, sign)
    walked = simulate(start, word, sign)
    require(walked is not None, ("follower simulation", sign, word, start))
    assert walked is not None
    endpoint, valuations = walked
    require(valuations == word, ("exact valuations", sign, word, valuations))
    require(
        2**budget * endpoint == 3 ** len(word) * start + carry,
        ("affine endpoint identity", sign, word),
    )
    require(
        (3 ** len(word) * start + carry - 2**budget)
        % 2 ** (budget + 1)
        == 0,
        ("follower congruence", sign, word),
    )
    if scan_minimality:
        require(
            all(simulate(candidate, word, sign) is None for candidate in range(1, start, 2)),
            ("least positive exact follower", sign, word, start),
        )

    power = 3 ** len(word)
    deficiency = carry + 2**budget - power
    require(
        2**budget * (endpoint + 1)
        == power * (start + 1) + deficiency,
        ("shifted identity", sign, word),
    )
    two_to_epsilon = Fraction(
        power * (start + 1) + deficiency, power * start
    )
    require(two_to_epsilon > 0, ("logarithm domain", sign, word))

    gamma = gamma_of(word, sign)
    require(endpoint % power == gamma, ("endpoint class", sign, word))
    require(gamma % 3 != 0, ("gamma unit", sign, word))
    if max(word) <= 2:
        require(peel_binary(gamma, len(word), sign) == word, ("signed peel", sign, word))

    if sign == 1:
        require(deficiency == telescope(word), ("plus telescope", word))
        require(deficiency >= 0, ("plus Q nonnegative", word))
        if prefix_subcritical(word):
            require(
                two_to_epsilon <= 2 * (len(word) + 1),
                ("plus epsilon window", word, two_to_epsilon),
            )
    return start, endpoint


def run(args: argparse.Namespace) -> None:
    binary_cases = 0
    for depth in range(1, args.binary_depth + 1):
        for word in itertools.product((1, 2), repeat=depth):
            for sign in (-1, 1):
                check_case(word, sign, scan_minimality=depth <= 5)
                binary_cases += 1

    wide_cases = 0
    repaired_keys = 0
    for depth in range(1, args.wide_depth + 1):
        seen_by_sign: dict[int, set[tuple[int, tuple[int, ...]]]] = {
            -1: set(),
            1: set(),
        }
        for word in itertools.product(
            range(1, args.max_letter + 1), repeat=depth
        ):
            for sign in (-1, 1):
                check_case(
                    word,
                    sign,
                    scan_minimality=depth <= 3 and max(word) <= 4,
                )
                key = (gamma_of(word, sign), excess_pattern(word))
                require(
                    key not in seen_by_sign[sign],
                    ("excess repair collision", sign, word, key),
                )
                seen_by_sign[sign].add(key)
                repaired_keys += 1
                wide_cases += 1

    rng = random.Random(563)
    large_cases = 0
    for sample in range(args.large_cases):
        depth = 50 + (sample % 151)
        word = tuple(rng.randint(1, 6) for _ in range(depth))
        for sign in (-1, 1):
            check_case(word, sign, scan_minimality=False)
            large_cases += 1

    # The frozen statement's smallest signed-mirror counterexample.
    mirror_word = (1,)
    start, carry, budget = follower(mirror_word, -1)
    endpoint = simulate(start, mirror_word, -1)
    require((start, carry, budget, endpoint) == (1, -1, 1, (1, (1,))), "mirror tuple")
    deficiency = carry + 2**budget - 3
    require(deficiency == -2, ("mirror Q", deficiency))
    require(telescope(mirror_word) == 0, ("plus telescope value", telescope(mirror_word)))
    require(
        deficiency != telescope(mirror_word) and deficiency < 0,
        "frozen clause (b) unexpectedly survived",
    )
    gamma = gamma_of(mirror_word, -1)
    require(gamma == 1, ("mirror gamma", gamma))
    require(
        unsigned_plus_peel(gamma, 1) == (2,)
        and unsigned_plus_peel(gamma, 1) != mirror_word,
        "frozen clause (c) unexpectedly survived",
    )
    require(
        peel_binary(gamma, 1, -1) == mirror_word,
        "signed correction did not repair peeling",
    )

    # Mutation controls: corrupt the follower sign and the tight plus Q case.
    plus_carry, plus_budget = carry_direct((1,), 1)
    modulus = 2 ** (plus_budget + 1)
    corrupted = pow(3, -1, modulus) * (2**plus_budget + plus_carry) % modulus
    require(
        simulate(corrupted, (1,), 1) is None,
        ("corrupted follower was not detected", corrupted),
    )
    tight_start, tight_carry, tight_budget = follower((3,), 1)
    tight_q = tight_carry + 2**tight_budget - 3
    require(tight_q == 6 == 2 * 1 * 3, ("tight Q case", tight_q, tight_start))
    require(tight_q > 1 * 1 * 3, "halved Q bound mutation escaped")

    print(
        f"[PASS] forward simulation: {binary_cases} signed binary cases "
        f"(depth <= {args.binary_depth}), {wide_cases} signed wide cases "
        f"(letters 1..{args.max_letter}, depth <= {args.wide_depth}), and "
        f"{large_cases} deterministic large signed cases"
    )
    print(
        f"[PASS] direct least-follower scans on the small grid; "
        f"{repaired_keys} signed (gamma, excess-pattern) keys were collision-free"
    )
    print(
        "[FINDING] c=-1, w=(1): A=1, c_w=-1, r_w=x_end=1, Q_w=-2. "
        "The frozen clause (b) says Q_w>=0 and equates it to the plus-side "
        "telescope 0; both assertions are false."
    )
    print(
        "[FINDING] on the same input gamma_w=1 mod 3, so the frozen "
        "signless rule peels the letter 2 instead of 1.  The corrected rule "
        "2^a gamma_w == c (mod 3), with (2^a gamma_w-c)/3, reconstructs it."
    )
    print(
        "[PASS] mutation controls fired: wrong follower-carry sign, halved "
        "tight Q bound, plus telescope on the mirror, and signless mirror peel"
    )
    print(f"[PASS] {CHECKS} exact assertions")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary-depth", type=int, default=14)
    parser.add_argument("--wide-depth", type=int, default=7)
    parser.add_argument("--max-letter", type=int, default=6)
    parser.add_argument("--large-cases", type=int, default=256)
    args = parser.parse_args()
    if not 1 <= args.binary_depth <= 18:
        parser.error("--binary-depth must be in 1..18")
    if not 1 <= args.wide_depth <= 8:
        parser.error("--wide-depth must be in 1..8")
    if not 2 <= args.max_letter <= 8:
        parser.error("--max-letter must be in 2..8")
    if not 0 <= args.large_cases <= 1000:
        parser.error("--large-cases must be in 0..1000")
    return args


if __name__ == "__main__":
    run(parse_args())
