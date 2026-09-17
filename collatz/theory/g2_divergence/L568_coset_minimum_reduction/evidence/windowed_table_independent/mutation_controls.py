#!/usr/bin/env python3
"""Firing controls for the Subject 5 table legs."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def chain_minimum(anchor: int, modulus: int, length: int) -> tuple[int, int]:
    state = anchor
    best = None
    witness = None
    for offset in range(length):
        if state & 1 and 2 * state < modulus:
            if best is None or state < best:
                best, witness = state, offset
        state = (2 * state) % modulus
    if best is None or witness is None:
        raise AssertionError("control window has no chain head")
    return best, witness


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = list(csv.DictReader(args.table.open()))
    if len(rows) != 18:
        raise AssertionError("canonical table does not have 18 rows")
    empties = [row for row in rows if row["status"].startswith("empty:")]
    if len(empties) != 2 or {(row["A"], row["K"]) for row in empties} != {("3", "2")}:
        raise AssertionError("degenerate boundary rows are not explicit")

    # Control 1: perturb only the plus anchor at the deepest rung.
    deepest_plus = next(
        row for row in rows if row["rung"] == "9" and row["sign"] == "+1"
    )
    modulus = int(deepest_plus["D"])
    previous = int(deepest_plus["D_prev"])
    canonical_anchor = pow(previous, -1, modulus)
    mutated_anchor = (canonical_anchor + 1) % modulus
    mutated_min, mutated_offset = chain_minimum(mutated_anchor, modulus, 200_000)
    canonical_pair = (
        int(deepest_plus["minimum"]),
        int(deepest_plus["witness_two_exponent"]),
    )
    if (mutated_min, mutated_offset) == canonical_pair:
        raise AssertionError("anchor perturbation did not change the deepest plus row")
    if (mutated_min * previous - pow(2, mutated_offset, modulus)) % modulus == 0:
        raise AssertionError("off-coset anchor accidentally passed canonical witness algebra")

    # Control 2: an exact short-window boundary whose final point is load-bearing.
    d5 = abs(2**27 - 3**17)
    d4 = abs(2**19 - 3**12)
    minus_anchor = (-pow(d4, -1, d5)) % d5
    full_short = chain_minimum(minus_anchor, d5, 5)
    truncated_short = chain_minimum(minus_anchor, d5, 4)
    if full_short != (33363, 4) or truncated_short != (319433, 0):
        raise AssertionError(
            f"short-window boundary control changed: {full_short}, {truncated_short}"
        )

    # Control 3: at D=7153 the two sign cosets have different full-period heads.
    d4 = abs(2**19 - 3**12)
    d3 = abs(2**8 - 3**5)
    plus = chain_minimum(pow(d3, -1, d4), d4, 1705)
    minus = chain_minimum((-pow(d3, -1, d4)) % d4, d4, 1705)
    if plus == minus:
        raise AssertionError("sign-flip control chose a sign-blind rung")
    table_plus = next(row for row in rows if row["rung"] == "4" and row["sign"] == "+1")
    table_minus = next(row for row in rows if row["rung"] == "4" and row["sign"] == "-1")
    if int(table_plus["minimum"]) != plus[0] or int(table_minus["minimum"]) != minus[0]:
        raise AssertionError("canonical sign rows do not match the independent control")

    result = {
        "result": "PASS",
        "controls": [
            {
                "name": "anchor_plus_one",
                "failing_input": "rung 9, sign +1, anchor a0 replaced by a0+1",
                "canonical": {
                    "minimum": canonical_pair[0],
                    "offset": canonical_pair[1],
                },
                "mutated": {
                    "minimum": mutated_min,
                    "offset": mutated_offset,
                    "canonical_witness_congruence": False,
                },
            },
            {
                "name": "short_window_last_offset",
                "failing_input": "rung (27,17), sign -1, length 5 shortened to 4",
                "length_5": {"minimum": full_short[0], "offset": full_short[1]},
                "length_4": {
                    "minimum": truncated_short[0],
                    "offset": truncated_short[1],
                },
            },
            {
                "name": "sign_flip",
                "failing_input": "rung (19,12), plus anchor replaced by minus anchor",
                "plus": {"minimum": plus[0], "offset": plus[1]},
                "minus": {"minimum": minus[0], "offset": minus[1]},
            },
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "MUTATION_CONTROLS PASS controls=3 "
        f"anchor={canonical_pair}->{(mutated_min, mutated_offset)} "
        f"boundary={full_short}->{truncated_short} sign={plus}->{minus}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
