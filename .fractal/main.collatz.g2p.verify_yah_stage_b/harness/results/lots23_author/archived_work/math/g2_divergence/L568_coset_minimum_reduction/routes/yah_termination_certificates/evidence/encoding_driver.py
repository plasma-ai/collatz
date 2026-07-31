#!/usr/bin/env python3
"""Stage-(a) end-marked-string driver for the parity-transfer rule schema.

This checks the dynamic arithmetic rule on the exact LEG1 domain.  It
does not claim to provide the auxiliary local base-conversion rules or a
termination certificate.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import random
import time


SEED = 20260730
N_WORDS = 40
LENGTH = 60
EXPECTED_TRANSITIONS = 2360


def inv(a: int, modulus: int) -> int:
    return pow(a, -1, modulus)


def canon_b(carry: int, h_exp: int, d_exp: int) -> int:
    modulus = 3**d_exp
    return carry * inv(pow(2, h_exp, modulus), modulus) % modulus


def encode_binary(value: int) -> str:
    assert value > 0
    return "◁" + format(value, "b") + "▷"


def decode_binary(word: str) -> int:
    assert word.startswith("◁") and word.endswith("▷")
    digits = word[1:-1]
    assert digits and digits[0] == "1" and set(digits) <= {"0", "1"}
    return int(digits, 2)


def encode_power3(exponent: int) -> str:
    # Exact ternary representation of 3^D; retained as exponent in the
    # compact output, but constructed and decoded on every transition.
    assert exponent >= 0
    return "◁1" + "0" * exponent + "▷"


def decode_ternary(word: str) -> int:
    assert word.startswith("◁") and word.endswith("▷")
    digits = word[1:-1]
    assert digits and digits[0] != "0" and set(digits) <= {"0", "1", "2"}
    return int(digits, 3)


def dynamic_rule(
    input_word: str,
    conductor_word: str,
    d_current: int,
    d_next: int,
    deposit: int = 1,
) -> dict[str, object]:
    """Exact digit-level instance of A+jP followed by terminal-zero removal."""
    assert d_current in (1, 2) and d_next in (1, 2)
    b = decode_binary(input_word)
    conductor = decode_ternary(conductor_word)
    e = 1 + d_next
    A = 3**d_current * b + deposit
    correction = (-A * inv(conductor, 1 << e)) % (1 << e)
    numerator = A + correction * conductor
    assert numerator > 0 and numerator % (1 << e) == 0
    numerator_digits = format(numerator, "b")
    assert numerator_digits.endswith("0" * e)
    output_value = numerator >> e
    output_word = encode_binary(output_value)
    correction_lift = (
        -A * inv(conductor, 1 << (e + 1))
    ) % (1 << (e + 1))
    parity = (correction_lift - correction) // (1 << e)
    assert parity in (0, 1)
    return {
        "input_value": b,
        "A": A,
        "e": e,
        "correction": correction,
        "correction_lift": correction_lift,
        "numerator": numerator,
        "terminal_zero_count_removed": e,
        "output_value": output_value,
        "output_word": output_word,
        "parity_from_top_correction_bit": parity,
    }


def twin_shortcut_orbit(seed: int, cap: int = 100) -> list[int]:
    orbit = []
    value = seed
    for _ in range(cap):
        if value in orbit:
            start = orbit.index(value)
            assert start == 0
            return orbit
        orbit.append(value)
        value = (3 * value - 1) // 2 if value & 1 else value // 2
    raise AssertionError("registered twin orbit did not close")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--rows", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    rng = random.Random(SEED)
    checked = 0
    parity_ones = 0
    max_bits = 0
    digest = hashlib.sha256()
    first_rows = []
    args.rows.write_text("")

    for word_index in range(N_WORDS):
        depth_word = [rng.choice((1, 2)) for _ in range(LENGTH + 2)]
        d_exp = h_exp = carry = 0
        sequence = []
        for index in range(LENGTH + 1):
            d_current = depth_word[index]
            d_next = depth_word[index + 1]
            carry = 3**d_current * carry + 2**h_exp
            d_exp += d_current
            h_exp += 1 + d_next
            sequence.append((d_exp, h_exp, carry))

        for index in range(1, LENGTH):
            d0, h0, c0 = sequence[index - 1]
            d1, h1, c1 = sequence[index]
            d_current = depth_word[index]
            d_next = depth_word[index + 1]
            b0 = canon_b(c0, h0, d0)
            b1_direct = canon_b(c1, h1, d1)
            assert 0 < b0 < 3**d0
            assert 0 < b1_direct < 3**d1

            input_word = encode_binary(b0)
            conductor_word = encode_power3(d1)
            # Round trips are deliberately separate from rule arithmetic.
            assert decode_binary(input_word) == b0
            assert decode_ternary(conductor_word) == 3**d1
            rule = dynamic_rule(
                input_word, conductor_word, d_current, d_next, deposit=1
            )
            assert decode_binary(rule["output_word"]) == rule["output_value"]
            assert rule["output_value"] == b1_direct
            assert rule["parity_from_top_correction_bit"] == b1_direct % 2
            assert 0 < rule["output_value"] < 3**d1

            # Twin conjugacy control: b^- = P-b and deposit -1.
            b0_minus = 3**d0 - b0
            b1_minus_expected = 3**d1 - b1_direct
            twin = dynamic_rule(
                encode_binary(b0_minus),
                conductor_word,
                d_current,
                d_next,
                deposit=-1,
            )
            assert twin["output_value"] == b1_minus_expected
            assert twin["output_value"] % 2 == 1 - (b1_direct % 2)

            compact = {
                "word_index": word_index,
                "transition_index": index,
                "d_current": d_current,
                "d_next": d_next,
                "D_input": d0,
                "D_output": d1,
                "H_input": h0,
                "H_output": h1,
                "input_b": str(b0),
                "input_binary": input_word,
                "conductor_ternary_exponent": d1,
                "A": str(rule["A"]),
                "e": rule["e"],
                "j": rule["correction"],
                "jhat": rule["correction_lift"],
                "numerator": str(rule["numerator"]),
                "output_b": str(rule["output_value"]),
                "output_binary": rule["output_word"],
                "direct_output_b": str(b1_direct),
                "parity": rule["parity_from_top_correction_bit"],
                "twin_output_b": str(twin["output_value"]),
            }
            encoded = json.dumps(compact, sort_keys=True)
            digest.update((encoded + "\n").encode())
            with args.rows.open("a") as handle:
                handle.write(encoded + "\n")
            if len(first_rows) < 8:
                first_rows.append(compact)
            checked += 1
            parity_ones += int(rule["parity_from_top_correction_bit"])
            max_bits = max(
                max_bits,
                len(input_word) - 2,
                len(rule["output_word"]) - 2,
            )

    assert checked == EXPECTED_TRANSITIONS
    twin_cycles = {
        str(seed): twin_shortcut_orbit(seed) for seed in (1, 5, 17)
    }
    assert twin_cycles["1"] == [1]
    assert twin_cycles["5"] == [5, 7, 10]
    assert twin_cycles["17"] == [
        17,
        25,
        37,
        55,
        82,
        41,
        61,
        91,
        136,
        68,
        34,
    ]
    ghost_relation_holds = 2 * 6 == 3 * 4 + 1
    assert not ghost_relation_holds
    result = {
        "probe": "YAH_stage_a_dynamic_encoding_faithfulness",
        "scope": (
            "dynamic parity-transfer rule instances only; auxiliary local "
            "base-conversion, side-condition language, and termination "
            "certificate remain unbuilt"
        ),
        "seed": SEED,
        "words": N_WORDS,
        "word_draw_length": LENGTH + 2,
        "transitions_per_word": LENGTH - 1,
        "transitions_checked": checked,
        "all_plus_rule_instances_match_direct_canonical_definition": True,
        "all_binary_and_ternary_round_trips_pass": True,
        "all_cone_bounds_pass": True,
        "all_top_correction_parities_pass": True,
        "all_twin_conjugacy_controls_pass": True,
        "parity_one_count": parity_ones,
        "maximum_representative_bits": max_bits,
        "transition_jsonl_sha256": digest.hexdigest(),
        "first_rows": first_rows,
        "registered_twin_cycles": twin_cycles,
        "twin_termination_certificate_soundness_control": (
            "the registered literal cycles make a sound termination "
            "certificate for the deposit-minus-one system impossible"
        ),
        "L34_ghost_cleared_relation_holds": ghost_relation_holds,
        "stage_a_arithmetic_faithfulness_passes": True,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "RESULT "
        + json.dumps(
            {
                key: result[key]
                for key in (
                    "transitions_checked",
                    "all_plus_rule_instances_match_direct_canonical_definition",
                    "all_twin_conjugacy_controls_pass",
                    "parity_one_count",
                    "maximum_representative_bits",
                    "stage_a_arithmetic_faithfulness_passes",
                    "elapsed_seconds",
                )
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

