#!/usr/bin/env python3
"""Independent modular audit of the Q-4 c=4 deepening artifact."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def powers_three(prime: int) -> set[int]:
    seen: set[int] = set()
    value = 1
    while value not in seen:
        seen.add(value)
        value = 3 * value % prime
    return seen


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    witness_count = 0
    for row in data["records"]:
        modulus = int(row["D"])
        direction = row["selected_direction"]
        y_from = int(direction["from"])
        y_to = int(direction["to"])
        gap = int(direction["gap"])
        assert y_from * pow(2, gap, modulus) % modulus == y_to % modulus
        witness = row["wrap"]["nonsmooth_witness"]
        if witness is not None:
            witness_count += 1
            prime = int(witness["prime"])
            residue = (
                (y_from * pow(2, gap, prime) - y_to)
                * pow(modulus, -1, prime)
            ) % prime
            assert residue == int(witness["wrap_residue"])
            assert residue not in powers_three(prime)
    checks = {
        "main_reported_PASS": data["status"] == "PASS",
        "main_checks_green": all(data["checks"].values()),
        "all_678_rows_seen": len(data["records"]) == 678,
        "all_nonsmooth_witnesses_rechecked": witness_count
        == sum(
            row["wrap"]["smooth_status"] == "not_smooth"
            for row in data["records"]
        ),
    }
    status = "PASS" if all(checks.values()) else "FAIL"
    result = {"status": status, "checks": checks, "witness_count": witness_count}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    if status != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
