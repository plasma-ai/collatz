#!/usr/bin/env python3
"""Independent certificate audit for q1_q4_strata/result.json."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def powers_of_three_mod(prime: int) -> set[int]:
    values: set[int] = set()
    value = 1
    while value not in values:
        values.add(value)
        value = 3 * value % prime
    return values


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(args.input.read_text())

    expected_status = "PASS" if all(data["checks"].values()) else "FAIL"
    checks: dict[str, bool] = {
        "reported_status_consistent": data["status"] == expected_status,
        "failure_certificate_present": (
            data["status"] == "FAIL"
            and not data["checks"]["base_exactly_three_near_gap_pairs"]
            and not data["checks"]["base_near_wraps_5_7_481"]
            and data["checks"]["four_failure_pairs_all_rough_far"]
            and data["checks"]["all_nonanchor_deep_pairs_rough_far"]
        ),
    }
    row_count = 0
    witness_count = 0
    for row in data["records"]:
        row_count += 1
        modulus = int(row["D"])
        direction = row["selected_direction"]
        y_from = int(direction["from"])
        y_to = int(direction["to"])
        gap = int(direction["gap"])
        assert y_from * pow(2, gap, modulus) % modulus == y_to % modulus

        mutation = row["mutation"]
        assert y_from * pow(2, int(mutation["new_gap"]), modulus) % modulus == int(
            mutation["new_target"]
        )
        assert int(mutation["new_target"]) == 2 * y_to

        witness = row["wrap"]["nonsmooth_witness"]
        if witness is not None:
            witness_count += 1
            prime = int(witness["prime"])
            wrap_residue = (
                (y_from * pow(2, gap, prime) - y_to)
                * pow(modulus, -1, prime)
            ) % prime
            assert wrap_residue == int(witness["wrap_residue"])
            assert wrap_residue not in powers_of_three_mod(prime)

        small_wrap = row["wrap"]["value_if_at_most_2^20"]
        if small_wrap is not None:
            numerator = (y_from << gap) - y_to
            assert numerator % modulus == 0
            assert numerator // modulus == int(small_wrap)
            assert int(small_wrap) <= 1 << 20

    checks["all_rows_reverified"] = row_count == data["bounds"]["record_count"]
    checks["every_nonsmooth_row_has_audited_witness"] = witness_count == sum(
        row["wrap"]["smooth_status"] == "not_smooth" for row in data["records"]
    )
    status = "PASS" if all(checks.values()) else "FAIL"
    output = {
        "status": status,
        "checks": checks,
        "row_count": row_count,
        "nonsmooth_witness_count": witness_count,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))
    if status != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
