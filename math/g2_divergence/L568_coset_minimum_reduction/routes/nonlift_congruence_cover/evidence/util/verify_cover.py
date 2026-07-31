#!/usr/bin/env python3
"""Separate certificate verifier for the S-1 rung-(27,17) probe."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("certificate")
    args = ap.parse_args()
    data = json.loads(Path(args.certificate).read_text())
    rung = data["rung"]
    p = rung["P"]
    checks: list[tuple[str, bool]] = [
        ("D recomputed", abs((1 << rung["A"]) - 3 ** rung["K"]) == rung["D"]),
        ("period pin", p == 1_001_140),
        ("four distinct keys", len(set(rung["coset_keys"])) == 4),
        ("overall survived", data["verdict"] == "SURVIVED"),
    ]
    for row in data["rows"]:
        prefix = f"coset {row['coset_key']}"
        checks.extend(
            [
                (prefix + " >=4 labels", row["label_count"] >= 4),
                (prefix + " sign accounting", sum(row["sign_counts"].values()) == row["label_count"]),
                (prefix + " exact partition", row["cover_multiplicity"] == {"1": p}),
                (prefix + " no missed heads", all(v == 0 for v in row["unlicensed_heads_by_v"].values())),
                (prefix + " mutation count", row["mutation_uncovered_count"] == p // 4),
                (prefix + " mutation class", row["mutation_uncovered_classes_mod4"] == [3]),
                (
                    prefix + " head class sum",
                    all(
                        sum(row["head_offset_classes_mod4_by_v"][v])
                        == row["zone_ii_heads_by_v"][v]
                        for v in row["zone_ii_heads_by_v"]
                    ),
                ),
            ]
        )
    failed = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'} {name}")
    print(f"VERIFIER={'PASS' if not failed else 'FAIL'} checks={len(checks)}")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
