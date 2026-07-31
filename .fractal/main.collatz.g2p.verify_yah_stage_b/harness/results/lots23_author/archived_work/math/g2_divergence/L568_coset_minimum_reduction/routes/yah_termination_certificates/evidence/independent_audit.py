#!/usr/bin/env python3
"""Independent audit and mutation teeth for stage-(a) transition JSONL.

This script does not import the producing driver.  It regenerates the
registered words and carry recurrence, validates each serialized rule
instance, then checks that three in-memory corruptions are rejected.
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
EXPECTED = N_WORDS * (LENGTH - 1)


def decode_binary(word: str) -> int:
    if not (word.startswith("◁") and word.endswith("▷")):
        raise ValueError("missing end marker")
    digits = word[1:-1]
    if not digits or digits[0] != "1" or set(digits) - {"0", "1"}:
        raise ValueError("noncanonical binary word")
    return int(digits, 2)


def canonical(carry: int, h_exp: int, d_exp: int) -> int:
    modulus = 3**d_exp
    return carry * pow(2**h_exp, -1, modulus) % modulus


def validate_row(
    row: dict[str, object],
    expected: dict[str, int],
    *,
    require_serialized_output: bool = True,
) -> None:
    for key in (
        "word_index",
        "transition_index",
        "d_current",
        "d_next",
        "D_input",
        "D_output",
        "H_input",
        "H_output",
    ):
        if int(row[key]) != expected[key]:
            raise ValueError(f"{key} mismatch")
    b0 = decode_binary(str(row["input_binary"]))
    b1 = decode_binary(str(row["output_binary"]))
    if b0 != int(row["input_b"]) or b0 != expected["b0"]:
        raise ValueError("input decode mismatch")
    if b1 != int(row["output_b"]) or b1 != expected["b1"]:
        raise ValueError("output decode mismatch")
    if int(row["direct_output_b"]) != expected["b1"]:
        raise ValueError("direct output mismatch")
    e = 1 + expected["d_next"]
    conductor = 3 ** expected["D_output"]
    A = 3 ** expected["d_current"] * b0 + 1
    j = (-A * pow(conductor, -1, 1 << e)) % (1 << e)
    jhat = (-A * pow(conductor, -1, 1 << (e + 1))) % (1 << (e + 1))
    numerator = A + j * conductor
    if any(
        (
            int(row["A"]) != A,
            int(row["e"]) != e,
            int(row["j"]) != j,
            int(row["jhat"]) != jhat,
            int(row["numerator"]) != numerator,
            numerator % (1 << e) != 0,
            numerator >> e != b1,
            int(row["parity"]) != (jhat - j) // (1 << e),
            int(row["parity"]) != b1 % 2,
            not (0 < b1 < conductor),
        )
    ):
        raise ValueError("dynamic rule mismatch")
    if int(row["twin_output_b"]) != conductor - b1:
        raise ValueError("twin conjugacy mismatch")
    if require_serialized_output:
        expected_word = "◁" + format(expected["b1"], "b") + "▷"
        if row["output_binary"] != expected_word:
            raise ValueError("serialized output mismatch")


def registered_expectations() -> list[dict[str, int]]:
    rng = random.Random(SEED)
    expected_rows = []
    for word_index in range(N_WORDS):
        word = [rng.choice((1, 2)) for _ in range(LENGTH + 2)]
        d_exp = h_exp = carry = 0
        sequence = []
        for index in range(LENGTH + 1):
            d_current = word[index]
            d_next = word[index + 1]
            carry = 3**d_current * carry + 2**h_exp
            d_exp += d_current
            h_exp += 1 + d_next
            sequence.append((d_exp, h_exp, carry))
        for index in range(1, LENGTH):
            d0, h0, c0 = sequence[index - 1]
            d1, h1, c1 = sequence[index]
            expected_rows.append(
                {
                    "word_index": word_index,
                    "transition_index": index,
                    "d_current": word[index],
                    "d_next": word[index + 1],
                    "D_input": d0,
                    "D_output": d1,
                    "H_input": h0,
                    "H_output": h1,
                    "b0": canonical(c0, h0, d0),
                    "b1": canonical(c1, h1, d1),
                }
            )
    assert len(expected_rows) == EXPECTED
    return expected_rows


def mutation_rejected(
    row: dict[str, object], expected: dict[str, int], mutation: str
) -> bool:
    copy = dict(row)
    if mutation == "output_bit":
        word = str(copy["output_binary"])
        last = word[-2]
        copy["output_binary"] = word[:-2] + ("0" if last == "1" else "1") + "▷"
    elif mutation == "correction":
        copy["j"] = (int(copy["j"]) + 1) % (1 << int(copy["e"]))
    elif mutation == "end_marker":
        copy["input_binary"] = str(copy["input_binary"])[1:]
    else:
        raise AssertionError(mutation)
    try:
        validate_row(copy, expected)
    except (ValueError, AssertionError):
        return True
    return False


def plus_mutation_counts(expected_rows: list[dict[str, int]]) -> dict[str, int]:
    deposit_zero_mismatch = 0
    old_phase_parity_mismatch = 0
    for expected in expected_rows:
        b = expected["b0"]
        e = 1 + expected["d_next"]
        correct_conductor = 3 ** expected["D_output"]
        A0 = 3 ** expected["d_current"] * b
        j0 = (-A0 * pow(correct_conductor, -1, 1 << e)) % (1 << e)
        output0 = (A0 + j0 * correct_conductor) >> e
        if output0 != expected["b1"]:
            deposit_zero_mismatch += 1

        correct_A = A0 + 1
        old_conductor = 3 ** expected["D_input"]
        j_old = (-correct_A * pow(old_conductor, -1, 1 << e)) % (1 << e)
        jh_old = (
            -correct_A * pow(old_conductor, -1, 1 << (e + 1))
        ) % (1 << (e + 1))
        parity_old = (jh_old - j_old) // (1 << e)
        if parity_old != expected["b1"] % 2:
            old_phase_parity_mismatch += 1
    return {
        "deposit_zero_output_mismatches": deposit_zero_mismatch,
        "old_conductor_phase_parity_mismatches": old_phase_parity_mismatch,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, required=True)
    parser.add_argument("--producer-result", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    raw_lines = args.rows.read_text().splitlines()
    rows = [json.loads(line) for line in raw_lines]
    expectations = registered_expectations()
    if len(rows) != EXPECTED:
        raise SystemExit(f"row count {len(rows)} != {EXPECTED}")
    for row, expected in zip(rows, expectations, strict=True):
        validate_row(row, expected)

    canonical_stream = "".join(
        json.dumps(row, sort_keys=True) + "\n" for row in rows
    ).encode()
    digest = hashlib.sha256(canonical_stream).hexdigest()
    producer = json.loads(args.producer_result.read_text())
    if digest != producer["transition_jsonl_sha256"]:
        raise SystemExit("producer digest mismatch")
    teeth = {
        mutation: mutation_rejected(rows[0], expectations[0], mutation)
        for mutation in ("output_bit", "correction", "end_marker")
    }
    assert all(teeth.values())
    mutation_counts = plus_mutation_counts(expectations)
    assert all(value > 0 for value in mutation_counts.values())
    result = {
        "probe": "independent_YAH_stage_a_audit",
        "rows_checked": len(rows),
        "producer_sha256_reproduced": True,
        "all_rows_regenerated_and_validated": True,
        "mutation_teeth_rejected": teeth,
        **mutation_counts,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print("RESULT " + json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()

