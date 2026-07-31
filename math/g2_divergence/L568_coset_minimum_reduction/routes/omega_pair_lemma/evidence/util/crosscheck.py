#!/usr/bin/env python3
"""Independent direct check of the two unregistered near-gap base events."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    modulus = 7_153
    rows = []
    for y_from, y_to, gap, expected_wrap in (
        (73, 27, 22, 42_805),
        (49, 47, 25, 229_857),
    ):
        numerator = y_from * 2**gap - y_to
        rows.append(
            {
                "from": y_from,
                "to": y_to,
                "gap": gap,
                "modular_identity": pow(2, gap, modulus)
                == y_to * pow(y_from, -1, modulus) % modulus,
                "divisible": numerator % modulus == 0,
                "wrap": numerator // modulus,
                "expected_wrap": expected_wrap,
                "below_2^20": numerator // modulus <= 2**20,
            }
        )
    status = "PASS" if all(
        row["modular_identity"]
        and row["divisible"]
        and row["wrap"] == row["expected_wrap"]
        and row["below_2^20"]
        for row in rows
    ) else "FAIL"
    result = {"status": status, "rows": rows}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    if status != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
