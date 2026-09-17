#!/usr/bin/env python3
"""Second-cycle structurally disjoint reproduction for Subject A (ALET).

Positive checks use exact Python integers only and fail on the first exact
witness:

* ``seed_first_tape`` exhausts every seed in ``[0, 2**N)`` and OBSERVES its
  parity word by direct T iteration.  It never selects a seed lift from a word.
  A failing input is printed as ``seed, prefix, word, A, C, Q, endpoint``.
* ``matrix_anchor`` composes generic 2-by-2 affine matrices for letters and
  whole anchor blocks.  It has no bespoke ``(D,H,C)`` update routine.  It
  reproduces the retained equalities/counts and confirms the package-breaking
  terminal-mantissa witness ``d=(1,2), g=(1), stage=1, rbar=5, aa=2``.  A
  failing input is printed as ``d, g, stage`` with the disagreeing integers.
* ``large_order_boundaries`` constructs N=1 boundary cases with orders and
  gaps far beyond the author's census.  A failing ``(d0,d1,g)`` is printed.

Discriminating inputs are built in:

* ``--mutate-drop-letter`` deletes omega_N from Theorem D and must fail at
  ``seed=1, prefix=0, letter=1``.
* ``--mutate-anchor-carry-sign`` replaces ``+(2**g-1)`` by its twin sign in
  the block matrix and must fail at ``d=(1,1), g=(1), stage=1``.

This route is disjoint from the author (word-first, two lifts tested by orbit
replay, bespoke anchor recurrence) and the first verifier (word-prefix endpoint
automaton, the same bespoke anchor recurrence): the tape domain is seeds, and
the anchor primitive is generic matrix multiplication.
"""

from __future__ import annotations

import argparse
from itertools import product


Matrix = tuple[int, int, int, int]


class Counterexample(Exception):
    """An exact witness against a checked clause."""


def matmul(left: Matrix, right: Matrix) -> Matrix:
    """Generic 2-by-2 product: ``left`` acts after ``right``."""
    a, b, c, d = left
    e, f, g, h = right
    return (
        a * e + b * g,
        a * f + b * h,
        c * e + d * g,
        c * f + d * h,
    )


IDENTITY: Matrix = (1, 0, 0, 1)
EVEN_STEP: Matrix = (1, 0, 0, 2)
ODD_STEP: Matrix = (3, 1, 0, 2)


def affine_parts(matrix: Matrix) -> tuple[int, int, int]:
    a, b, c, d = matrix
    if c != 0 or d <= 0:
        raise Counterexample(f"non-affine matrix={matrix}")
    return a, b, d


def compose_word(word: tuple[int, ...]) -> Matrix:
    matrix = IDENTITY
    for letter in word:
        matrix = matmul(ODD_STEP if letter else EVEN_STEP, matrix)
    return matrix


def t_step(value: int) -> int:
    return (3 * value + 1) // 2 if value & 1 else value // 2


def observed_word(seed: int, length: int) -> tuple[tuple[int, ...], int]:
    value = seed
    letters: list[int] = []
    for _ in range(length):
        letters.append(value & 1)
        value = t_step(value)
    return tuple(letters), value


def seed_first_tape(max_bits: int, mutate_drop_letter: bool) -> dict[str, int]:
    modulus = 1 << max_bits
    word_codes: set[int] = set()
    prefix_checks = digit_checks = canonical_checks = 0
    ones_seed = None

    for seed in range(modulus):
        word, final_value = observed_word(seed, max_bits)
        code = sum(letter << index for index, letter in enumerate(word))
        if code in word_codes:
            raise Counterexample(
                f"seed_first_bijection duplicate_word={code} seed={seed}"
            )
        word_codes.add(code)
        if code == modulus - 1:
            ones_seed = seed

        full_a, full_c, full_q = affine_parts(compose_word(word))
        if full_a * seed + full_c != full_q * final_value:
            raise Counterexample(
                "seed_first_full_affine "
                f"seed={seed} word={word} A={full_a} C={full_c} "
                f"Q={full_q} value={final_value}"
            )

        matrix = IDENTITY
        seen_one = False
        for prefix in range(max_bits + 1):
            a_mul, carry, denominator = affine_parts(matrix)
            expected_denominator = 1 << prefix
            if denominator != expected_denominator:
                raise Counterexample(
                    f"seed_first_denominator seed={seed} prefix={prefix} "
                    f"Q={denominator} expected={expected_denominator}"
                )
            residue = seed & (expected_denominator - 1)
            numerator = a_mul * residue + carry
            if numerator % denominator:
                raise Counterexample(
                    f"seed_first_integrality seed={seed} prefix={prefix} "
                    f"A={a_mul} C={carry} Q={denominator} R={residue}"
                )
            endpoint = numerator // denominator
            prefix_checks += 1
            if not 0 <= endpoint < a_mul:
                raise Counterexample(
                    f"seed_first_all_low seed={seed} prefix={prefix} "
                    f"word={word[:prefix]} A={a_mul} C={carry} "
                    f"Q={denominator} endpoint={endpoint}"
                )
            closed_residue = (-carry * pow(a_mul, -1, denominator)) % denominator
            if residue != closed_residue:
                raise Counterexample(
                    f"seed_first_closed_residue seed={seed} prefix={prefix} "
                    f"R={residue} closed={closed_residue}"
                )
            if seen_one:
                canonical_checks += 1
                canonical = (carry * pow(denominator, -1, a_mul)) % a_mul
                if endpoint != canonical:
                    raise Counterexample(
                        f"seed_first_canonical seed={seed} prefix={prefix} "
                        f"endpoint={endpoint} canonical={canonical}"
                    )

            if prefix < max_bits:
                letter = word[prefix]
                residue_digit = (seed >> prefix) & 1
                predicted = endpoint & 1
                if not mutate_drop_letter:
                    predicted = (predicted + letter) & 1
                digit_checks += 1
                if residue_digit != predicted:
                    raise Counterexample(
                        f"seed_first_digit seed={seed} prefix={prefix} "
                        f"letter={letter} endpoint={endpoint} "
                        f"digit={residue_digit} predicted={predicted}"
                    )
                seen_one = seen_one or bool(letter)
                matrix = matmul(ODD_STEP if letter else EVEN_STEP, matrix)

    if len(word_codes) != modulus:
        raise Counterexample(
            f"seed_first_bijection unique={len(word_codes)} expected={modulus}"
        )
    if ones_seed != modulus - 1:
        raise Counterexample(
            f"seed_first_all_ones seed={ones_seed} expected={modulus - 1}"
        )
    ones_word = (1,) * max_bits
    a_mul, carry, denominator = affine_parts(compose_word(ones_word))
    endpoint = (a_mul * ones_seed + carry) // denominator
    if endpoint != 3**max_bits - 1:
        raise Counterexample(
            f"seed_first_tightness seed={ones_seed} endpoint={endpoint} "
            f"expected={3**max_bits - 1}"
        )

    return {
        "seed_residues": modulus,
        "unique_words": len(word_codes),
        "prefix_checks": prefix_checks,
        "digit_checks": digit_checks,
        "canonical_checks": canonical_checks,
        "nonempty_word_inventory": (1 << (max_bits + 1)) - 2,
    }


def anchor_block_matrix(
    depth: int, gap: int, next_depth: int, mutate_carry_sign: bool
) -> Matrix:
    carry = (1 << gap) - 1
    if mutate_carry_sign:
        carry = -carry
    return (3**depth, carry, 0, 1 << (gap + next_depth))


def word_for_anchor_prefix(
    depths: tuple[int, ...], gaps: tuple[int, ...], stage: int
) -> tuple[int, ...]:
    letters: list[int] = []
    for index in range(stage + 1):
        letters.extend([1] * depths[index])
        if index < stage:
            letters.extend([0] * gaps[index])
    return tuple(letters)


def matrix_anchor_census(mutate_carry_sign: bool) -> dict[str, object]:
    stage_cases = boundary = divisible = nonboundary_divisible = 0
    intermediate_oddness = 0
    terminal_even = 0
    smallest_boundary = None
    smallest_converse = None
    smallest_terminal_even = None

    for gap_count in range(1, 4):
        for depths in product(range(1, 4), repeat=gap_count + 1):
            for gaps in product(range(1, 7), repeat=gap_count):
                block_prefixes: list[Matrix] = []
                block_matrix = IDENTITY
                for index in range(gap_count):
                    block = anchor_block_matrix(
                        depths[index],
                        gaps[index],
                        depths[index + 1],
                        mutate_carry_sign,
                    )
                    block_matrix = matmul(block, block_matrix)
                    block_prefixes.append(block_matrix)

                for stage in range(1, gap_count + 1):
                    stage_cases += 1
                    p_anchor, c_anchor, q_anchor = affine_parts(
                        block_prefixes[stage - 1]
                    )
                    rbar = (-c_anchor * pow(p_anchor, -1, q_anchor)) % q_anchor
                    anchor_num = p_anchor * rbar + c_anchor
                    if anchor_num % q_anchor:
                        raise Counterexample(
                            f"matrix_anchor_integrality d={depths} g={gaps} "
                            f"stage={stage} numerator={anchor_num} Q={q_anchor}"
                        )
                    anchor_endpoint = anchor_num // q_anchor

                    word = word_for_anchor_prefix(depths, gaps, stage)
                    tape_a, tape_c, tape_q = affine_parts(compose_word(word))
                    tape_residue = (-tape_c * pow(tape_a, -1, tape_q)) % tape_q
                    tape_endpoint = (tape_a * tape_residue + tape_c) // tape_q
                    expected_seed = (1 << depths[0]) * rbar - 1
                    if tape_residue != expected_seed:
                        raise Counterexample(
                            f"matrix_anchor_residue d={depths} g={gaps} "
                            f"stage={stage} tape_R={tape_residue} "
                            f"expected={expected_seed}"
                        )
                    if tape_endpoint + 1 != 3 ** depths[stage] * anchor_endpoint:
                        raise Counterexample(
                            f"matrix_anchor_mantissa d={depths} g={gaps} "
                            f"stage={stage} tape_a={tape_endpoint} "
                            f"anchor_a={anchor_endpoint}"
                        )
                    if anchor_endpoint > p_anchor:
                        raise Counterexample(
                            f"matrix_anchor_ceiling d={depths} g={gaps} "
                            f"stage={stage} a={anchor_endpoint} P={p_anchor}"
                        )

                    if not rbar & 1:
                        raise Counterexample(
                            f"matrix_anchor_m0_even d={depths} g={gaps} "
                            f"stage={stage} rbar={rbar}"
                        )
                    for prefix_stage in range(1, stage + 1):
                        p_pre, c_pre, q_pre = affine_parts(
                            block_prefixes[prefix_stage - 1]
                        )
                        value_num = p_pre * rbar + c_pre
                        if value_num % q_pre:
                            raise Counterexample(
                                f"matrix_anchor_prefix_nonintegral d={depths} "
                                f"g={gaps} stage={stage} prefix={prefix_stage}"
                            )
                        value = value_num // q_pre
                        intermediate_oddness += 1
                        if not value & 1:
                            if prefix_stage < stage:
                                raise Counterexample(
                                    f"matrix_anchor_intermediate_even d={depths} "
                                    f"g={gaps} stage={stage} "
                                    f"prefix={prefix_stage} m={value}"
                                )
                            terminal_even += 1
                            terminal_key = (
                                sum(depths) + sum(gaps),
                                depths,
                                gaps,
                                stage,
                                rbar,
                                value,
                            )
                            if (
                                smallest_terminal_even is None
                                or terminal_key < smallest_terminal_even
                            ):
                                smallest_terminal_even = terminal_key

                    previous_depth = depths[stage - 1]
                    previous_gap = gaps[stage - 1]
                    order = 2 * 3 ** (previous_depth - 1)
                    is_boundary = anchor_endpoint == p_anchor
                    is_divisible = previous_gap % order == 0
                    key = (sum(depths) + sum(gaps), depths, gaps, stage)
                    if is_boundary:
                        boundary += 1
                        if previous_gap & 1 or not is_divisible:
                            raise Counterexample(
                                f"matrix_anchor_boundary d={depths} g={gaps} "
                                f"stage={stage} order={order}"
                            )
                        if smallest_boundary is None or key < smallest_boundary:
                            smallest_boundary = key
                    if is_divisible:
                        divisible += 1
                        if not is_boundary:
                            nonboundary_divisible += 1
                            if smallest_converse is None or key < smallest_converse:
                                smallest_converse = key
                    scope_admitted = c_anchor % 3 != 0
                    if scope_admitted != bool(previous_gap & 1):
                        raise Counterexample(
                            f"matrix_anchor_scope d={depths} g={gaps} "
                            f"stage={stage} C={c_anchor}"
                        )

    expected = {
        "stage_cases": 54_486,
        "boundary": 4_974,
        "divisible": 12_108,
        "nonboundary_divisible": 7_134,
    }
    actual = {
        "stage_cases": stage_cases,
        "boundary": boundary,
        "divisible": divisible,
        "nonboundary_divisible": nonboundary_divisible,
    }
    if actual != expected:
        raise Counterexample(f"matrix_anchor_counts actual={actual} expected={expected}")
    expected_boundary = (4, (1, 1), (2,), 1)
    expected_converse = (6, (1, 1, 1), (1, 2), 2)
    if smallest_boundary != expected_boundary:
        raise Counterexample(
            f"matrix_anchor_smallest_boundary actual={smallest_boundary} "
            f"expected={expected_boundary}"
        )
    if smallest_converse != expected_converse:
        raise Counterexample(
            f"matrix_anchor_smallest_converse actual={smallest_converse} "
            f"expected={expected_converse}"
        )
    expected_terminal_even = (4, (1, 2), (1,), 1, 5, 2)
    if smallest_terminal_even != expected_terminal_even:
        raise Counterexample(
            f"matrix_anchor_terminal_mantissa actual={smallest_terminal_even} "
            f"expected={expected_terminal_even}"
        )
    actual["intermediate_oddness"] = intermediate_oddness
    actual["terminal_even"] = terminal_even
    actual["smallest_boundary"] = smallest_boundary
    actual["smallest_converse"] = smallest_converse
    actual["smallest_terminal_even"] = smallest_terminal_even
    return actual


def large_order_boundaries(mutate_carry_sign: bool) -> dict[str, int]:
    cases = 0
    max_order = max_gap = 0
    for previous_depth in range(1, 9):
        order = 2 * 3 ** (previous_depth - 1)
        for next_depth in (1, 2):
            for multiplier in (1, 2, 3):
                gap = multiplier * order
                matrix = anchor_block_matrix(
                    previous_depth, gap, next_depth, mutate_carry_sign
                )
                conductor, carry, denominator = affine_parts(matrix)
                rbar = (-carry * pow(conductor, -1, denominator)) % denominator
                endpoint = (conductor * rbar + carry) // denominator
                cases += 1
                max_order = max(max_order, order)
                max_gap = max(max_gap, gap)
                if endpoint != conductor:
                    raise Counterexample(
                        f"large_order_boundary d0={previous_depth} d1={next_depth} "
                        f"g={gap} order={order} a={endpoint} P={conductor}"
                    )
    return {"cases": cases, "max_order": max_order, "max_gap": max_gap}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-seed-bits", type=int, default=16)
    parser.add_argument("--mutate-drop-letter", action="store_true")
    parser.add_argument("--mutate-anchor-carry-sign", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.max_seed_bits <= 18:
        parser.error("--max-seed-bits must lie in 1..18")
    try:
        tape = seed_first_tape(args.max_seed_bits, args.mutate_drop_letter)
        anchor = matrix_anchor_census(args.mutate_anchor_carry_sign)
        large = large_order_boundaries(args.mutate_anchor_carry_sign)
    except Counterexample as error:
        print(f"LOT_A_SECOND_REPRO_FAIL {error}")
        return 1
    print(f"PASS seed_first_tape {tape}")
    print(f"PASS matrix_anchor {anchor}")
    print(f"PASS large_order_boundaries {large}")
    print("LOT_A_SECOND_REPRO_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
