#!/usr/bin/env python3
# evidence: manual
"""Independent exact-integer adversarial reproduction for frozen L568.

This verifier does not import any claim code.  The elementary dictionary is
reconstructed from modular inverses of the denominator modulo powers of two
(rational long division), while the 18 window cells are reconstructed by
independent modular exponentiation at each offset.  Neither route uses the
artifact's inverse-doubling digit recurrence or its state-to-state forward /
reverse table scans.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path


SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)


def conductor(pair: tuple[int, int]) -> int:
    """Return the exact S-unit conductor at a rung."""
    a_exp, k_exp = pair
    return abs((1 << a_exp) - 3**k_exp)


def valuation_two(value: int) -> int:
    """Return v_2(value) for a positive integer."""
    if value <= 0:
        raise AssertionError(f"valuation input must be positive: {value}")
    return (value & -value).bit_length() - 1


def direct_power_orbit(base: int, modulus: int) -> list[int]:
    """Enumerate <base> by independent modular powers, not a recurrence."""
    if modulus <= 1 or math.gcd(base, modulus) != 1:
        raise AssertionError(
            f"orbit input must be a unit: base={base}, modulus={modulus}"
        )
    result: list[int] = []
    exponent = 0
    while True:
        value = pow(base, exponent, modulus)
        if exponent > 0 and value == 1:
            return result
        if value in result:
            raise AssertionError(
                "orbit repeated away from one: "
                f"base={base}, modulus={modulus}, exponent={exponent}, value={value}"
            )
        result.append(value)
        exponent += 1
        if exponent > modulus:
            raise AssertionError(
                f"orbit exceeded Euler-safe bound: base={base}, modulus={modulus}"
            )


def rational_period_data(
    modulus: int, numerator: int
) -> tuple[list[int], list[int], list[tuple[int, int, int]]]:
    """Recover one period of -numerator/modulus by modular-inverse division.

    Returns (bits, states, cyclic zero runs).  A run record is
    (opening_index, length, closing_odd_state).
    """
    subgroup = direct_power_orbit(2, modulus)
    period = len(subgroup)
    bit_modulus = 1 << (2 * period)
    residue = (-numerator * pow(modulus, -1, bit_modulus)) % bit_modulus
    bits = [(residue >> index) & 1 for index in range(2 * period)]
    if bits[:period] != bits[period:]:
        raise AssertionError(
            f"rational digit period mismatch: D={modulus}, b={numerator}, P={period}"
        )

    states: list[int] = []
    for index in range(period):
        prefix = residue & ((1 << index) - 1)
        residual_numerator = numerator + modulus * prefix
        if residual_numerator % (1 << index):
            raise AssertionError(
                f"nonintegral residual: D={modulus}, b={numerator}, t={index}"
            )
        state = residual_numerator >> index
        if not 0 < state < modulus:
            raise AssertionError(
                f"residual left section: D={modulus}, b={numerator}, "
                f"t={index}, state={state}"
            )
        if (state & 1) != bits[index]:
            raise AssertionError(
                f"digit/residual mismatch: D={modulus}, b={numerator}, "
                f"t={index}, state={state}, digit={bits[index]}"
            )
        states.append(state)

    runs: list[tuple[int, int, int]] = []
    period_bits = bits[:period]
    if not any(bit == 0 for bit in period_bits):
        raise AssertionError(f"all-odd coset: D={modulus}, b={numerator}")
    for start in range(period):
        if period_bits[start] != 0 or period_bits[(start - 1) % period] != 1:
            continue
        length = 0
        while period_bits[(start + length) % period] == 0:
            length += 1
            if length > period:
                raise AssertionError(
                    f"zero run did not close: D={modulus}, b={numerator}, t={start}"
                )
        closing_index = (start + length) % period
        runs.append((start, length, states[closing_index]))
    return period_bits, states, runs


def dictionary_sweep(max_odd_modulus: int) -> dict[str, object]:
    """Exhaustively attack the elementary dictionary through an odd bound."""
    pair_count = 0
    digit_count = 0
    run_count = 0
    split_count = 0
    nonsplit_count = 0
    principal_count = 0
    nonprincipal_count = 0
    wrap_example: dict[str, int] | None = None

    for modulus in range(3, max_odd_modulus + 1, 2):
        subgroup = direct_power_orbit(2, modulus)
        subgroup_set = set(subgroup)
        for numerator in range(1, modulus):
            if math.gcd(numerator, modulus) != 1:
                continue
            pair_count += 1
            bits, states, runs = rational_period_data(modulus, numerator)
            digit_count += len(bits)
            run_count += len(runs)

            coset = {
                numerator * pow(2, exponent, modulus) % modulus
                for exponent in range(len(subgroup))
            }
            if set(states) != coset:
                raise AssertionError(
                    f"failing input dictionary-state-coset: D={modulus}, b={numerator}"
                )

            for start, length, _closing in runs:
                opening_state = states[start]
                if length != valuation_two(opening_state):
                    raise AssertionError(
                        "failing input zero-run: "
                        f"D={modulus}, b={numerator}, t={start}, "
                        f"state={opening_state}, observed={length}, "
                        f"v2={valuation_two(opening_state)}"
                    )
                if start + length >= len(bits) and wrap_example is None:
                    wrap_example = {
                        "D": modulus,
                        "b": numerator,
                        "start": start,
                        "length": length,
                    }

            minimum = min(coset)
            if minimum % 2 == 0:
                raise AssertionError(
                    f"failing input odd minimum: D={modulus}, b={numerator}, m={minimum}"
                )
            longest = max(length for _start, length, _closing in runs)
            integer_floor = ((modulus - 1) // minimum).bit_length() - 1
            if minimum * (1 << integer_floor) >= modulus:
                raise AssertionError(
                    "failing input floor lower bracket: "
                    f"D={modulus}, b={numerator}, m={minimum}, z={integer_floor}"
                )
            if modulus > minimum * (1 << (integer_floor + 1)):
                raise AssertionError(
                    "failing input floor upper bracket: "
                    f"D={modulus}, b={numerator}, m={minimum}, z={integer_floor}"
                )
            if modulus == minimum * (1 << integer_floor):
                raise AssertionError(
                    "failing input forbidden power boundary: "
                    f"D={modulus}, b={numerator}, m={minimum}, z={integer_floor}"
                )
            if longest != integer_floor:
                raise AssertionError(
                    "failing input z_max: "
                    f"D={modulus}, b={numerator}, m={minimum}, "
                    f"observed={longest}, expected={integer_floor}"
                )

            run_closers = [closing for _start, _length, closing in runs]
            census = sorted(y for y in coset if y & 1 and 2 * y < modulus)
            if sorted(run_closers) != census or len(set(run_closers)) != len(runs):
                raise AssertionError(
                    "failing input run census: "
                    f"D={modulus}, b={numerator}, closers={sorted(run_closers)}, "
                    f"census={census}"
                )

            negative_coset = {(-value) % modulus for value in coset}
            expected_same = (modulus - 1) in subgroup_set
            if (negative_coset == coset) != expected_same:
                raise AssertionError(
                    "failing input twin split: "
                    f"D={modulus}, b={numerator}, minus_one_in_H={expected_same}"
                )
            if expected_same:
                nonsplit_count += 1
            else:
                split_count += 1

            principal = coset == subgroup_set
            if principal:
                principal_count += 1
            else:
                nonprincipal_count += 1
                for divisor in range(2, minimum + 1):
                    if minimum % divisor == 0 and divisor in subgroup_set:
                        raise AssertionError(
                            "failing input sieve: "
                            f"D={modulus}, b={numerator}, m={minimum}, "
                            f"q={divisor}, quotient={minimum // divisor}"
                        )

    if wrap_example is None:
        raise AssertionError(
            f"failing input wrap-census coverage: no wrap run through D={max_odd_modulus}"
        )
    return {
        "max_odd_modulus": max_odd_modulus,
        "unit_pairs": pair_count,
        "period_digits": digit_count,
        "maximal_zero_runs": run_count,
        "split_pairs": split_count,
        "nonsplit_pairs": nonsplit_count,
        "principal_pairs": principal_count,
        "nonprincipal_pairs": nonprincipal_count,
        "wrap_example": wrap_example,
    }


def expected_rows(artifact: Path) -> list[dict[str, str]]:
    """Read the pinned 18-cell data contract."""
    table = (
        artifact
        / "math/g2_divergence/L568_coset_minimum_reduction/evidence/"
        "windowed_table_independent/windowed_table.csv"
    )
    with table.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 18:
        raise AssertionError(
            f"failing input table row count: path={table}, observed={len(rows)}"
        )
    return rows


def direct_window_row(
    rung: int,
    pair: tuple[int, int],
    previous: tuple[int, int] | None,
    sign: int,
    window_offset: int,
    window_length: int,
    anchor_three_exponent: int,
    base_prime: int = 2,
) -> dict[str, object]:
    """Compute a cell with one modular-power call per offset."""
    modulus = conductor(pair)
    if modulus == 1:
        return {
            "rung": rung,
            "A": pair[0],
            "K": pair[1],
            "D": modulus,
            "D_prev": None,
            "sign": sign,
            "effective_window_length": 0,
            "period": None,
            "minimum": None,
            "witness": None,
            "chain_count": 0,
            "raw_minimum": None,
            "raw_witness": None,
            "head_occurrences": {},
        }
    if previous is None:
        raise AssertionError(f"failing input missing previous conductor: rung={rung}")
    prior = conductor(previous)
    anchor = (
        sign * pow(3, anchor_three_exponent, modulus) * pow(prior, -1, modulus)
    ) % modulus
    states: set[int] = set()
    heads: set[int] = set()
    occurrences: dict[int, list[int]] = defaultdict(list)
    minimum: int | None = None
    witness: int | None = None
    raw_minimum: int | None = None
    raw_witness: int | None = None
    period: int | None = None
    for local_offset in range(window_length):
        exponent = window_offset + local_offset
        state = anchor * pow(base_prime, exponent, modulus) % modulus
        if state in states and period is None:
            period = local_offset
            break
        states.add(state)
        if raw_minimum is None or state < raw_minimum:
            raw_minimum = state
            raw_witness = exponent
        if state & 1 and 2 * state < modulus:
            heads.add(state)
            occurrences[state].append(exponent)
            if minimum is None or state < minimum:
                minimum = state
                witness = exponent
    if minimum is None or witness is None:
        raise AssertionError(
            "failing input empty chain-head window: "
            f"rung={rung}, sign={sign}, prime={base_prime}, "
            f"window=[{window_offset},{window_offset + window_length})"
        )
    return {
        "rung": rung,
        "A": pair[0],
        "K": pair[1],
        "D": modulus,
        "D_prev": prior,
        "sign": sign,
        "effective_window_length": len(states),
        "period": period,
        "minimum": minimum,
        "witness": witness,
        "chain_count": len(heads),
        "raw_minimum": raw_minimum,
        "raw_witness": raw_witness,
        "head_occurrences": dict(occurrences),
    }


def optional_int(text: str) -> int | None:
    """Decode an empty CSV integer as None."""
    return None if text == "" else int(text)


def compare_row(actual: dict[str, object], expected: dict[str, str]) -> None:
    """Fail with the exact cell and field on any pinned-table mismatch."""
    mapping = {
        "rung": int(expected["rung"]),
        "A": int(expected["A"]),
        "K": int(expected["K"]),
        "D": int(expected["D"]),
        "D_prev": optional_int(expected["D_prev"]),
        "sign": 1 if expected["sign"] == "+1" else -1,
        "effective_window_length": int(expected["effective_window_length"]),
        "period": optional_int(expected["period_if_detected"]),
        "minimum": optional_int(expected["minimum"]),
        "witness": optional_int(expected["witness_two_exponent"]),
        "chain_count": int(expected["chain_count"]),
    }
    for field, wanted in mapping.items():
        observed = actual[field]
        if observed != wanted:
            raise AssertionError(
                "failing input inside-window table: "
                f"rung={mapping['rung']}, sign={mapping['sign']}, "
                f"field={field}, observed={observed}, expected={wanted}"
            )


def full_period_chain_minimum(
    anchor: int, modulus: int, max_steps: int
) -> tuple[int, int, int]:
    """Drop the window fence and walk one complete doubling period."""
    state = anchor
    minimum: int | None = None
    witness: int | None = None
    for exponent in range(max_steps):
        if exponent > 0 and state == anchor:
            if minimum is None or witness is None:
                raise AssertionError(
                    f"failing input full-period no head: D={modulus}, anchor={anchor}"
                )
            return minimum, witness, exponent
        if state & 1 and 2 * state < modulus:
            if minimum is None or state < minimum:
                minimum = state
                witness = exponent
        state = 2 * state % modulus
    raise AssertionError(
        "failing input full-period cap exhausted: "
        f"D={modulus}, anchor={anchor}, max_steps={max_steps}"
    )


def table_and_filter_sweep(
    artifact: Path, window_offset: int, window_length: int, full_period_max_steps: int
) -> tuple[list[dict[str, object]], dict[str, object]]:
    """Attack all 18 cells and explicitly drop each load-bearing fence."""
    pinned = expected_rows(artifact)
    actual_rows: list[dict[str, object]] = []
    for index, pair in enumerate(SPINE):
        previous = None if index == 0 else SPINE[index - 1]
        for sign in (1, -1):
            row = direct_window_row(
                index + 1,
                pair,
                previous,
                sign,
                window_offset,
                window_length,
                0,
            )
            compare_row(row, pinned[len(actual_rows)])
            actual_rows.append(row)

    # Window removal: the rung-five plus cell has a smaller chain head just
    # outside [0, 200000).  Full closure proves it is the full-period minimum.
    pair5 = SPINE[4]
    prior5 = conductor(SPINE[3])
    modulus5 = conductor(pair5)
    anchor5 = pow(prior5, -1, modulus5)
    outside_value = anchor5 * pow(2, 202742, modulus5) % modulus5
    if outside_value != 13 or not (outside_value & 1 and 2 * outside_value < modulus5):
        raise AssertionError(
            "failing input window-drop witness: "
            f"D={modulus5}, offset=202742, observed={outside_value}, expected=13"
        )
    full5 = full_period_chain_minimum(anchor5, modulus5, full_period_max_steps)
    if full5 != (13, 202742, 1001140):
        raise AssertionError(
            f"failing input full-period rung five: observed={full5}, "
            "expected=(13, 202742, 1001140)"
        )

    # The named unwindowed principal-hover witness.
    modulus4 = conductor(SPINE[3])
    prior4 = conductor(SPINE[2])
    anchor4 = pow(prior4, -1, modulus4)
    full4 = full_period_chain_minimum(anchor4, modulus4, full_period_max_steps)
    if full4 != (1, 370, 1705):
        raise AssertionError(
            f"failing input principal-hover witness: observed={full4}, "
            "expected=(1, 370, 1705)"
        )

    # Chain-head removal changes the inventoried set even where its least value
    # happens not to change.  At D=5 the plus orbit is 1,2,4,3 while the ruled
    # chain-head inventory contains only 1.
    d2 = conductor(SPINE[1])
    a2 = pow(conductor(SPINE[0]), -1, d2)
    chain_states = [
        a2 * pow(2, exponent, d2) % d2
        for exponent in range(4)
    ]
    chain_eligible = [
        {"value": value, "offset": exponent}
        for exponent, value in enumerate(chain_states)
        if value & 1 and 2 * value < d2
    ]
    chain_excluded = [
        {"value": value, "offset": exponent}
        for exponent, value in enumerate(chain_states)
        if not (value & 1 and 2 * value < d2)
    ]
    if chain_states != [1, 2, 4, 3] or chain_eligible != [{"value": 1, "offset": 0}]:
        raise AssertionError(
            "failing input chain-head filter exhibit: "
            f"D=5, states={chain_states}, eligible={chain_eligible}"
        )

    # Dedup removal: at D=5 the same head occurs every four offsets.  The
    # direct window routine deliberately stops at the first repeated state, so
    # certify two raw occurrences independently.
    duplicate_values = [a2 * pow(2, exponent, d2) % d2 for exponent in (0, 4)]
    if duplicate_values != [1, 1]:
        raise AssertionError(
            f"failing input dedup exhibit: D=5, offsets=(0,4), values={duplicate_values}"
        )

    # Index removal: b=1 means multiplying the anchor by 3.  It changes the
    # rung-five plus minimum from 39 to 47.
    indexed = direct_window_row(
        5, pair5, SPINE[3], 1, window_offset, window_length, 1
    )
    if (indexed["minimum"], indexed["witness"]) != (47, 111581):
        raise AssertionError(
            "failing input index filter: "
            f"rung=5, sign=+1, b=1, observed="
            f"{(indexed['minimum'], indexed['witness'])}, expected=(47, 111581)"
        )

    # Prime-family removal: a <3>-offset scan is a different finite object.
    prime_three = direct_window_row(
        5, pair5, SPINE[3], 1, window_offset, window_length, 0, base_prime=3
    )
    if prime_three["minimum"] == actual_rows[8]["minimum"]:
        raise AssertionError(
            "failing input per-prime exhibit: "
            f"rung=5, sign=+1, both minima={prime_three['minimum']}"
        )

    # Mutation: the verdict-carrying comparison must reject a false pinned
    # minimum.  This check invokes the real comparator on an in-memory copy.
    mutated = dict(pinned[8])
    mutated["minimum"] = str(int(mutated["minimum"]) + 1)
    mutation_message = ""
    try:
        compare_row(actual_rows[8], mutated)
    except AssertionError as exc:
        mutation_message = str(exc)
    if "failing input inside-window table" not in mutation_message:
        raise AssertionError(
            "failing input mutation sensitivity: minimum+1 was not rejected"
        )

    filters = {
        "window_drop": {
            "D": modulus5,
            "ruled_window": [window_offset, window_offset + window_length],
            "window_minimum": actual_rows[8]["minimum"],
            "window_witness": actual_rows[8]["witness"],
            "outside_value": outside_value,
            "outside_offset": 202742,
            "full_period_minimum": full5[0],
            "full_period_witness": full5[1],
            "period": full5[2],
        },
        "principal_hover_unwindowed": {
            "D": modulus4,
            "minimum": full4[0],
            "witness": full4[1],
            "period": full4[2],
        },
        "chain_head_drop": {
            "rung": 2,
            "sign": 1,
            "D": d2,
            "all_values": chain_states,
            "eligible": chain_eligible,
            "excluded": chain_excluded,
            "all_value_count": len(chain_states),
            "chain_head_count": actual_rows[2]["chain_count"],
        },
        "dedup_drop": {
            "D": d2,
            "value": 1,
            "offsets": [0, 4],
            "ruled_chain_count": actual_rows[2]["chain_count"],
        },
        "index_drop": {
            "rung": 5,
            "sign": 1,
            "b0_minimum": actual_rows[8]["minimum"],
            "b0_witness": actual_rows[8]["witness"],
            "b1_minimum": indexed["minimum"],
            "b1_witness": indexed["witness"],
        },
        "prime_drop": {
            "rung": 5,
            "sign": 1,
            "two_side_minimum": actual_rows[8]["minimum"],
            "two_side_witness": actual_rows[8]["witness"],
            "three_side_minimum": prime_three["minimum"],
            "three_side_witness": prime_three["witness"],
        },
        "mutation_failing_input": mutation_message,
    }
    return actual_rows, filters


def emit_rows(rows: list[dict[str, object]]) -> None:
    """Print the exact cell-level reproduction."""
    for row in rows:
        sign = "+1" if row["sign"] == 1 else "-1"
        minimum = "EMPTY" if row["minimum"] is None else str(row["minimum"])
        witness = "EMPTY" if row["witness"] is None else str(row["witness"])
        print(
            "CELL PASS "
            f"rung={row['rung']} A={row['A']} K={row['K']} D={row['D']} "
            f"sign={sign} minimum={minimum} witness={witness} "
            f"chains={row['chain_count']} effective={row['effective_window_length']}"
        )


def main() -> int:
    """Run all independent legs."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact", type=Path, required=True)
    parser.add_argument("--max-odd-modulus", type=int, required=True)
    parser.add_argument("--window-offset", type=int, required=True)
    parser.add_argument("--window-length", type=int, required=True)
    parser.add_argument("--full-period-max-steps", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.max_odd_modulus < 3 or args.max_odd_modulus % 2 == 0:
        raise SystemExit("--max-odd-modulus must be odd and at least 3")
    if args.window_offset < 0 or args.window_length <= 0:
        raise SystemExit("window bounds must satisfy offset >= 0 and length > 0")
    if args.full_period_max_steps <= 0:
        raise SystemExit("--full-period-max-steps must be positive")

    dictionary = dictionary_sweep(args.max_odd_modulus)
    print(
        "DICTIONARY_LONG_DIVISION PASS "
        f"max_odd_D={dictionary['max_odd_modulus']} "
        f"unit_pairs={dictionary['unit_pairs']} "
        f"period_digits={dictionary['period_digits']} "
        f"maximal_zero_runs={dictionary['maximal_zero_runs']} "
        f"split_pairs={dictionary['split_pairs']} "
        f"nonsplit_pairs={dictionary['nonsplit_pairs']} "
        "failing_input=(D,b,t,state) on first law mismatch"
    )
    wrap = dictionary["wrap_example"]
    print(
        "CENSUS_WRAP_EDGE PASS "
        f"D={wrap['D']} b={wrap['b']} start={wrap['start']} length={wrap['length']} "
        "failing_input=(D,b,run_start,run_end,y) on first bijection mismatch"
    )

    rows, filters = table_and_filter_sweep(
        args.artifact,
        args.window_offset,
        args.window_length,
        args.full_period_max_steps,
    )
    emit_rows(rows)
    print(
        "WINDOW_TABLE_DIRECT_POW PASS "
        f"cells={len(rows)} window=[{args.window_offset},"
        f"{args.window_offset + args.window_length}) "
        "failing_input=(rung,sign,offset,value,eligibility) on first mismatch"
    )
    for name in (
        "window_drop",
        "principal_hover_unwindowed",
        "chain_head_drop",
        "dedup_drop",
        "index_drop",
        "prime_drop",
    ):
        print(f"FILTER_EXHIBIT {name} {json.dumps(filters[name], sort_keys=True)}")
    print(f"MUTATION_CONTROL PASS {filters['mutation_failing_input']}")

    output = {
        "result": "PASS",
        "arithmetic": "exact Python integers only",
        "routes": {
            "dictionary": "modular-inverse rational long division",
            "window_table": "independent modular exponentiation at each offset",
        },
        "bounds": {
            "max_odd_modulus": args.max_odd_modulus,
            "window_offset": args.window_offset,
            "window_length": args.window_length,
            "full_period_max_steps": args.full_period_max_steps,
        },
        "dictionary": dictionary,
        "cells": [
            {
                key: value
                for key, value in row.items()
                if key
                not in {
                    "head_occurrences",
                }
            }
            for row in rows
        ],
        "filters": filters,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    print(
        "L568_DISJOINT_REPRODUCTION PASS "
        f"output={args.output} "
        "failing_input=any exact dictionary tuple, table cell, filter exhibit, "
        "or mutated expectation named above"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
