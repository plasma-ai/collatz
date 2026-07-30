#!/usr/bin/env python3
"""Independent exact-integer attack harness for frozen claim L582.

The artifact searches a discrete logarithm by walking every exponent.  This
runner instead lifts the logarithm one ternary modulus at a time and separately
exhausts both directions of the parity-word/residue-class equivalence.  It also
computes the full D3 score through the first terminal-cycle visit, a clause the
artifact's finite materialisation does not directly exercise.
"""

from __future__ import annotations

import argparse
import sys


def shortcut_t(x: int) -> int:
    if x < 1:
        raise ValueError("T is defined only on positive integers")
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    if x <= 0:
        raise ValueError("v2 input must be positive")
    return (x & -x).bit_length() - 1


def parity_word(x: int, length: int) -> tuple[int, ...]:
    result: list[int] = []
    for _ in range(length):
        result.append(x & 1)
        x = shortcut_t(x)
    return tuple(result)


def affine_carry(
    word: tuple[int, ...], *, carry_bit_shift: int
) -> tuple[int, int]:
    ones = sum(word)
    seen = 0
    carry = 0
    for position, bit in enumerate(word):
        if bit:
            carry += (
                3 ** (ones - seen - 1)
                * 2 ** (position + carry_bit_shift)
            )
            seen += 1
    return carry, ones


def ternary_lift_log(carry: int, ones: int) -> tuple[int, int]:
    """Find e with 2^e=carry mod 3^ones by unique base-3 lifting."""
    if ones < 1 or carry % 3 == 0:
        raise ValueError("ternary logarithm requires a unit and ones>=1")
    modulus = 3
    order = 2
    exponent = 0 if carry % 3 == 1 else 1
    if pow(2, exponent, modulus) != carry % modulus:
        raise AssertionError("base logarithm failed modulo 3")
    for _level in range(1, ones):
        next_modulus = 3 * modulus
        hits = [
            exponent + digit * order
            for digit in range(3)
            if pow(2, exponent + digit * order, next_modulus)
            == carry % next_modulus
        ]
        if len(hits) != 1:
            raise AssertionError(
                f"ternary logarithm lift had {len(hits)} solutions"
            )
        exponent = hits[0]
        modulus = next_modulus
        order *= 3
    return exponent, order


def choose_exponent(
    residue: int, order: int, length: int, carry: int, min_gap: int
) -> int:
    threshold = length + min_gap
    exponent = residue
    if exponent < threshold:
        exponent += (
            (threshold - exponent + order - 1) // order
        ) * order
    while (1 << exponent) <= carry:
        exponent += order
    return exponent


def cylinder_residue(
    word: tuple[int, ...], *, carry_bit_shift: int
) -> int:
    carry, ones = affine_carry(word, carry_bit_shift=carry_bit_shift)
    modulus = 1 << len(word)
    return (-carry * pow(3 ** ones, -1, modulus)) % modulus


def lcg_words(seed: int, count: int) -> list[tuple[int, ...]]:
    state = seed & ((1 << 31) - 1)
    words: list[tuple[int, ...]] = []
    for index in range(count):
        length = 11 + index % 18
        bits: list[int] = []
        for _ in range(length):
            state = (1664525 * state + 1013904223) & ((1 << 32) - 1)
            bits.append((state >> 30) & 1)
        one_positions = [i for i, bit in enumerate(bits) if bit]
        if not one_positions:
            bits[state % length] = 1
        elif len(one_positions) > 8:
            keep = set(one_positions[:8])
            bits = [int(i in keep) for i in range(length)]
        words.append(tuple(bits))
    return words


def order_certificate(base: int, max_ones: int) -> int:
    checked = 0
    for ones in range(1, max_ones + 1):
        modulus = 3 ** ones
        phi = 2 * 3 ** (ones - 1)
        if pow(base, phi, modulus) != 1:
            raise AssertionError(
                f"Euler/order failure at O={ones},base={base}"
            )
        if pow(base, phi // 2, modulus) == 1:
            raise AssertionError(
                f"proper divisor phi/2 already kills at O={ones},base={base}"
            )
        if ones >= 2 and pow(base, phi // 3, modulus) == 1:
            raise AssertionError(
                f"proper divisor phi/3 already kills at O={ones},base={base}"
            )
        checked += 1
    return checked


def check_word(
    word: tuple[int, ...],
    *,
    carry_bit_shift: int,
    endpoint_shift: int,
    min_gap: int,
) -> tuple[int, int, int]:
    length = len(word)
    carry, ones = affine_carry(word, carry_bit_shift=carry_bit_shift)
    if ones < 1:
        raise ValueError("check_word expects a nonzero word")
    if carry % 3 == 0:
        raise AssertionError(f"carry is not a unit for word={word}")

    modulus_2 = 1 << length
    residue = cylinder_residue(
        word, carry_bit_shift=carry_bit_shift
    )
    positive_rep = residue if residue else modulus_2
    got_word = parity_word(positive_rep, length)
    if got_word != word:
        raise AssertionError(
            f"word=>congruence failed: word={word}, got={got_word}"
        )

    log_residue, order = ternary_lift_log(carry, ones)
    exponent = choose_exponent(
        log_residue, order, length, carry, min_gap
    )
    if pow(2, exponent, 3 ** ones) != carry % (3 ** ones):
        raise AssertionError(f"lifted exponent misses congruence: word={word}")
    if exponent < length + min_gap or (1 << exponent) <= carry:
        raise AssertionError(f"exponent fence failed: word={word}")

    numerator = (1 << exponent) - carry
    divisor = 3 ** ones
    if numerator <= 0 or numerator % divisor:
        raise AssertionError(f"n_E is not a positive integer: word={word}")
    start = numerator // divisor
    if parity_word(start, length) != word:
        raise AssertionError(f"completion misses word={word}")

    values = [start]
    x = start
    for _ in range(length):
        x = shortcut_t(x)
        values.append(x)
    expected_endpoint = 1 << (exponent - length + endpoint_shift)
    if x != expected_endpoint:
        raise AssertionError(
            f"endpoint cut failed for word={word}: got={x}, "
            f"expected={expected_endpoint}"
        )
    for _ in range(exponent - length):
        x = shortcut_t(x)
        values.append(x)
    if x != 1 or len(values) != exponent + 1:
        raise AssertionError(f"power-of-two tail failed for word={word}")

    preserved_positions = 0
    pd_positions = 0
    for position in range(length):
        prefix_scores = [
            3 * v2(values[time] + 1) - 2 * (time - position)
            for time in range(position, length)
        ]
        full_scores = [
            3 * v2(values[time] + 1) - 2 * (time - position)
            for time in range(position, exponent + 1)
        ]
        prefix_max = max(prefix_scores)
        full_max = max(full_scores)
        if prefix_max != full_max:
            raise AssertionError(
                f"D3 tail changed prefix maximum for word={word}, "
                f"position={position}: prefix={prefix_max}, full={full_max}, "
                f"gap={exponent-length}"
            )
        preserved_positions += 1
        if prefix_scores[0] == prefix_max:
            pd_positions += 1

    # "Arbitrarily large E": two more representatives of the exponent class.
    for multiple in (1, 3):
        larger = exponent + multiple * order
        if pow(2, larger, divisor) != carry % divisor:
            raise AssertionError(
                f"larger exponent left solution class: word={word}"
            )
    return preserved_positions, pd_positions, exponent - length


def reverse_word_equivalence(
    max_length: int, *, carry_bit_shift: int
) -> int:
    checked = 0
    for length in range(1, max_length + 1):
        modulus = 1 << length
        for positive_rep in range(1, modulus + 1):
            word = parity_word(positive_rep, length)
            expected_residue = cylinder_residue(
                word, carry_bit_shift=carry_bit_shift
            )
            if positive_rep % modulus != expected_residue:
                raise AssertionError(
                    "congruence=>word failed at "
                    f"N={length},x={positive_rep},word={word},"
                    f"expected-residue={expected_residue}"
                )
            checked += 1
    return checked


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-length", type=int, default=10)
    parser.add_argument("--max-order-ones", type=int, default=64)
    parser.add_argument("--sample-count", type=int, default=29)
    parser.add_argument("--seed", type=int, default=58220260730)
    parser.add_argument("--carry-bit-shift", type=int, default=0)
    parser.add_argument("--primitive-base", type=int, default=2)
    parser.add_argument("--endpoint-shift", type=int, default=0)
    parser.add_argument("--min-gap", type=int, default=2)
    return parser.parse_args()


def require_bounds(args: argparse.Namespace) -> None:
    if not 1 <= args.max_length <= 12:
        raise ValueError("--max-length must lie in [1,12]")
    if not 1 <= args.max_order_ones <= 200:
        raise ValueError("--max-order-ones must lie in [1,200]")
    if not 0 <= args.sample_count <= 200:
        raise ValueError("--sample-count must lie in [0,200]")
    if args.carry_bit_shift not in (0, 1):
        raise ValueError("--carry-bit-shift must be 0 or 1")
    if args.endpoint_shift not in (0, 1):
        raise ValueError("--endpoint-shift must be 0 or 1")
    if not 0 <= args.min_gap <= 4:
        raise ValueError("--min-gap must lie in [0,4]")


def run(args: argparse.Namespace) -> None:
    require_bounds(args)
    order_rows = order_certificate(args.primitive_base, args.max_order_ones)
    print(
        "L582 ORDER PASS -- "
        f"base={args.primitive_base}, O=1..{order_rows}, "
        "phi and both maximal proper-divisor tests exact"
    )

    reverse_count = reverse_word_equivalence(
        args.max_length, carry_bit_shift=args.carry_bit_shift
    )
    print(
        "L582 REVERSE-IFF PASS -- "
        f"positive residue representatives={reverse_count}, "
        f"lengths=1..{args.max_length}"
    )

    exhaustive_words: list[tuple[int, ...]] = []
    for length in range(1, args.max_length + 1):
        for mask in range(1, 1 << length):
            exhaustive_words.append(
                tuple((mask >> position) & 1 for position in range(length))
            )
    seeded_words = lcg_words(args.seed, args.sample_count)

    positions = 0
    pd_positions = 0
    min_observed_gap: int | None = None
    max_observed_gap = 0
    for word in [*exhaustive_words, *seeded_words]:
        preserved, pd_count, gap = check_word(
            word,
            carry_bit_shift=args.carry_bit_shift,
            endpoint_shift=args.endpoint_shift,
            min_gap=args.min_gap,
        )
        positions += preserved
        pd_positions += pd_count
        min_observed_gap = gap if min_observed_gap is None else min(
            min_observed_gap, gap
        )
        max_observed_gap = max(max_observed_gap, gap)

    print(
        "L582 COMPLETION PASS -- "
        f"exhaustive-nonzero-words={len(exhaustive_words)}, "
        f"seeded-longer-words={len(seeded_words)}, seed={args.seed}; "
        "ternary-lift log, positive n_E, true word, endpoint, and two "
        "larger E representatives checked"
    )
    print(
        "L582 D3 PASS -- "
        f"inside-prefix-positions={positions}, pd-certificates={pd_positions}, "
        f"observed-tail-gap=[{min_observed_gap},{max_observed_gap}]"
    )
    print(
        "L582 FAILING INPUTS -- --carry-bit-shift=1; --primitive-base=4; "
        "--endpoint-shift=1; --min-gap=0"
    )
    print(
        "L582 OVERALL PASS -- no carry, order, word-iff, endpoint, "
        "arbitrary-E, or D3-tail counterexample in the bounded domain"
    )


def main() -> int:
    args = parse_args()
    try:
        run(args)
    except (AssertionError, ValueError) as exc:
        print(f"L582 FAIL -- {exc}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
