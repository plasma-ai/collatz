#!/usr/bin/env python3
"""Summarize and hash the exact survivor TSVs without changing their order."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path


def analyze(
    path: Path, valid_count: int, modulus: int, window: int
) -> dict[str, object]:
    rows: list[dict[str, str]]
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    keys = [
        (
            f"{row['s1']},{row['s2']},{row['s3']},"
            f"{row['c1']},{row['c2']},{row['c3']},"
            f"{row['x']},{row['rho_mod']}\n"
        )
        for row in rows
    ]
    digest = hashlib.sha256()
    for key in sorted(keys):
        digest.update(key.encode())
    sign_patterns = Counter(
        f"({row['c1']},{row['c2']},{row['c3']})" for row in rows
    )
    gap_pairs = Counter(f"({row['gap12']},{row['gap23']})" for row in rows)
    result: dict[str, object] = {
        "path": path.name,
        "rows": len(rows),
        "valid_count": valid_count,
        "survival_fraction": str(Fraction(len(rows), valid_count)),
        "uniform_residue_baseline_window_fraction": str(
            Fraction(window, modulus)
        ),
        "uniform_residue_baseline_expected_survivors": str(
            Fraction(valid_count * window, modulus)
        ),
        "survivor_key_sha256": digest.hexdigest(),
        "sign_pattern_counts": dict(sorted(sign_patterns.items())),
        "distinct_gap_pairs": len(gap_pairs),
        "most_common_gap_pairs": [
            {"pair": pair, "count": count}
            for pair, count in gap_pairs.most_common(12)
        ],
    }
    if rows:
        for field in ("s1", "s2", "s3", "x", "rho_mod", "rho_prime"):
            values = [int(row[field]) for row in rows]
            result[f"{field}_min"] = min(values)
            result[f"{field}_max"] = max(values)
            result[f"{field}_distinct"] = len(set(values))
        result["equality_count"] = sum(int(row["equality"]) for row in rows)
    else:
        result["equality_count"] = 0
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--directory", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    result = {
        "cells": [
            analyze(
                args.directory / "survivors_j5.tsv",
                12752,
                7153,
                2173,
            ),
            analyze(
                args.directory / "survivors_j7.tsv",
                7295302,
                420491770248316829,
                203490,
            ),
        ]
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
