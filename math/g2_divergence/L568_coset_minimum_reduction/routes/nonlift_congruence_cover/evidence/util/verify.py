#!/usr/bin/env python3
"""Separate certificate verifier for the staged FD-1 driver."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("certificate", type=Path)
    args = ap.parse_args()
    data = json.loads(args.certificate.read_text())
    c = data["rung_27_17"]
    b = data["rung_19_12"]
    checks: list[tuple[str, bool]] = [
        ("verdict", data["verdict"] == "SURVIVED_PROBE"),
        ("rung 27 conductor", abs((1 << 27) - 3**17) == c["rung"]["D"] == 5_077_565),
        ("rung 27 period", c["rung"]["P"] == 1_001_140),
        ("four cosets", len(c["rows"]) == c["rung"]["index"] == 4),
        (
            "full exact partitions",
            all(row["cover_multiplicity"] == {"1": 1_001_140} for row in c["rows"]),
        ),
        (
            "475 unique heads",
            sum(row["zone_ii_heads_by_v"]["12"] for row in c["rows"]) == 475,
        ),
        (
            "no missed heads",
            sum(row["unlicensed_heads_by_v"]["12"] for row in c["rows"]) == 0,
        ),
        (
            "mutation fires on heads",
            sum(row["mutation_unlicensed_heads_by_v"]["12"] for row in c["rows"]) > 0,
        ),
        ("base conductor", abs((1 << 19) - 3**12) == b["rung"]["D"] == 7153),
        ("base exact partition", b["cover_multiplicity"] == {"1": 1705}),
        ("four witnesses", [x["value"] for x in b["witnesses"]] == [25, 47, 73, 75]),
        ("base deletion control", b["mutation_missed_witness_values"] == [73]),
        ("split sigma control", b["sigma_controls"]["minus_one_outside_subgroup_mod7153"]),
        ("merged sigma control", b["sigma_controls"]["two_to_6_is_minus_one_mod13"]),
    ]
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'} {label}")
    good = all(ok for _, ok in checks)
    print(f"VERIFIER={'PASS' if good else 'FAIL'} checks={len(checks)}")
    return 0 if good else 1


if __name__ == "__main__":
    raise SystemExit(main())
