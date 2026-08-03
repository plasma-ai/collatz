#!/usr/bin/env python3
"""Deepen Q-4 from minimal-deep rows to every c=4 principal-census pair."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

from probe import classify_pair


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    source = json.loads(args.input.read_text())
    records = []
    pow_checks = 0
    for cell in source["rows"]:
        a, k = int(cell["A"]), int(cell["K"])
        modulus = int(cell["D"])
        period = int(cell["period"])
        values = {
            int(row["value"]): int(row["dlog"])
            for row in cell["values_and_dlogs"]
        }
        for value, exponent in values.items():
            assert pow(2, exponent, modulus) == value % modulus
            pow_checks += 1
        for y1, y2 in itertools.combinations(sorted(values), 2):
            gap = (values[y2] - values[y1]) % period
            records.append(
                classify_pair(
                    a=a,
                    k=k,
                    period=period,
                    y1=y1,
                    y2=y2,
                    gap_12=gap,
                    source="principal_deep",
                    group=f"{a}_{k}_c4_complete",
                )
            )
    nonanchor = [row for row in records if not row["anchor_pair"]]
    counts = {
        stratum: sum(row["stratum"] == stratum for row in records)
        for stratum in ("anchor", "near_gap", "smooth", "rough_far", "unclassified")
    }
    checks = {
        "four_cells": len(source["rows"]) == 4,
        "all_74_input_dlogs_reverified": pow_checks == 74,
        "complete_pair_count_678": len(records) == 678,
        "all_nonanchor_pairs_rough_far": bool(nonanchor)
        and all(row["stratum"] == "rough_far" for row in nonanchor),
        "no_unclassified": counts["unclassified"] == 0,
        "all_mutations_factor_two": all(
            row["mutation"]["factor_two_exact"] for row in records
        ),
        "all_applicable_jacobi_checks_pass": all(
            not row["jacobi_parity"]["applicable"]
            or row["jacobi_parity"]["passed"]
            for row in records
        ),
    }
    result = {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scope": (
            "all unordered pairs in the exact c=4 principal-coset windows "
            "at (46,29),(65,41),(84,53),(149,94)"
        ),
        "checks": checks,
        "counts": counts,
        "nonanchor_pair_count": len(nonanchor),
        "records": records,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "status": result["status"],
                "checks": checks,
                "counts": counts,
                "nonanchor_pair_count": len(nonanchor),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
