#!/usr/bin/env python3
"""Adjudicate the preserved live-ledger snapshot for lot 4."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutate-status", action="store_true")
    args = parser.parse_args()

    lines = (Path(__file__).resolve().parent / "dependency_snapshot.tsv").read_text().splitlines()
    expected_tip = "parent_tip\t1a6475f4f402b8044b5a38bc4a40260f64daa56f"
    if lines[0] != expected_tip:
        raise AssertionError("parent-tip snapshot moved")
    rows = list(csv.DictReader(lines[1:], delimiter="\t"))
    if {row["claim"] for row in rows} != {"L328", "L372"}:
        raise AssertionError("dependency inventory is incomplete")
    if args.mutate_status:
        rows[0]["stale"] = "stale"
    for row in rows:
        if row["status"] != "proved" or row["ledger_tier"] != "1" or row["stale"]:
            raise AssertionError(f"dependency standing fails: {row}")

    l328 = next(row for row in rows if row["claim"] == "L328")
    if "q_(k+1) < 360 * q_k^(133/10)" not in l328["required_text"]:
        raise AssertionError("L328 denominator interface missing")
    if "load-bearing" not in l328["role"]:
        raise AssertionError("L328 role was weakened")
    l372 = next(row for row in rows if row["claim"] == "L372")
    if "not a premise" not in l372["role"]:
        raise AssertionError("L372 was accidentally classified as a premise")

    print(
        "PASS dependency_inventory "
        "L328 proved/ledger-1/not-stale and exact denominator interface; "
        "L372 proved/ledger-1/not-stale identification-only"
    )
    print("PASS dependency_parent_tip 1a6475f4f402b8044b5a38bc4a40260f64daa56f")


if __name__ == "__main__":
    main()
