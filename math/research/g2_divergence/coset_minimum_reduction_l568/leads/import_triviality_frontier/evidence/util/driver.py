#!/usr/bin/env python3
"""Deterministic FD-4 staging driver: corrected import bar + S-4 census."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(cmd: list[str]) -> str:
    return subprocess.run(cmd, check=True, text=True, capture_output=True).stdout


def canonical_bytes(data: object) -> bytes:
    return (json.dumps(data, indent=2, sort_keys=True) + "\n").encode()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--certificate", type=Path)
    args = ap.parse_args()
    with tempfile.TemporaryDirectory(prefix="fd4-") as td_raw:
        td = Path(td_raw)
        boundary_paths = (td / "boundary_1.json", td / "boundary_2.json")
        boundary_stdout = []
        for out in boundary_paths:
            boundary_stdout.append(
                run(
                    [
                        sys.executable,
                        str(HERE / "boundary.py"),
                        "--output",
                        str(out),
                        "--base-v-min",
                        "3",
                        "--base-v-max",
                        "13",
                        "--next-v-min",
                        "12",
                        "--next-v-max",
                        "22",
                        "--max-candidates",
                        "2000",
                    ]
                )
            )
        assert boundary_paths[0].read_bytes() == boundary_paths[1].read_bytes()
        boundary = json.loads(boundary_paths[0].read_text())

        demand_paths = (td / "demand_1.json", td / "demand_2.json")
        demand_stdout = []
        for out in demand_paths:
            demand_stdout.append(
                run(
                    [
                        sys.executable,
                        str(HERE / "deepen.py"),
                        "--output",
                        str(out),
                        "--max-offsets",
                        "1001141",
                        "--v-min",
                        "12",
                    ]
                )
            )
        assert demand_paths[0].read_bytes() == demand_paths[1].read_bytes()
        demand = json.loads(demand_paths[0].read_text())

    assert boundary["verdict"] == "FALSIFIED_AS_PROBED"
    assert [r["mixed_character_conductor"] for r in boundary["rungs"]] == [7153, 1015513]
    over = [
        round(r["boundaries_ignoring_epsilon"]["survey_overstates_depth_bits"], 6)
        for r in boundary["rungs"]
    ]
    assert over == [1.130890, 1.537437]
    second = boundary["rungs"][1]["boundaries_ignoring_epsilon"]
    assert round(second["termwise_gap_to_deep"], 6) == 2.645951
    assert round(second["survey_gap_to_deep"], 6) == 1.108514
    aggregate_changed_cells = 0
    total_cells = 0
    aggregate_unchanged: list[dict[str, object]] = []
    structural_changed_cells = 0
    for rung in boundary["rungs"]:
        for row in rung["census"]:
            for cell, exact in row["exact_sign_cells"].items():
                total_cells += 1
                changed = row["mutation_without_mixed"][cell] != exact
                aggregate_changed_cells += changed
                if not changed:
                    aggregate_unchanged.append(
                        {"rung": rung["name"], "v": row["v"], "cell": cell}
                    )
                ep = 1 if cell[0] == "+" else -1
                eq = 1 if cell[1] == "+" else -1
                exact_pointwise = Fraction((1 + ep * ep) * (1 + eq * eq), 4)
                deleted_pointwise = Fraction(1 + ep * ep + eq * eq, 4)
                structural_changed_cells += exact_pointwise != deleted_pointwise
    assert (aggregate_changed_cells, total_cells) == (80, 88)
    assert (structural_changed_cells, total_cells) == (88, 88)
    assert aggregate_unchanged == [
        {"rung": "(19,12)", "v": 6, "cell": c}
        for c in ("++", "+-", "-+", "--")
    ] + [
        {"rung": "(19,12)", "v": 13, "cell": c}
        for c in ("++", "+-", "-+", "--")
    ]

    s = demand["summary"]
    assert demand["verdict"] == "SURVIVED_COVER_GENERIC_DEMAND_UNSUPPORTED"
    assert s["total_unique_zone_ii_heads"] == 475
    assert s["distinct_argmin_t_global"] == 330
    assert s["ladder_union_hits"] == 1
    assert s["advertised_hits"] == {"t_mediant": 0, "t_star": 0}
    medians = [row["argmin_t_median"] for row in demand["rows"]]
    assert medians == [28446, 31136, 18215, 17602]

    certificate = {
        "probe": "FD-4 corrected import boundary and generic-demand census",
        "arithmetic": "exact Python integers except displayed logarithms",
        "bounds": {
            "boundary_v_ranges": [[3, 13], [12, 22]],
            "max_candidates": 2000,
            "demand_max_offsets": 1_001_141,
            "demand_v_min": 12,
        },
        "boundary": boundary,
        "generic_demand": demand,
        "registered_figures": {
            "mixed_conductors": [7153, 1015513],
            "depth_overstatements_bits_rounded_6": over,
            "second_termwise_gap_rounded_6": round(second["termwise_gap_to_deep"], 6),
            "second_survey_gap_rounded_6": round(second["survey_gap_to_deep"], 6),
            "aggregate_mutation_changed_sign_cells": aggregate_changed_cells,
            "aggregate_mutation_unchanged_cells": aggregate_unchanged,
            "structural_mutation_changed_sign_cells": structural_changed_cells,
            "mutation_total_sign_cells": total_cells,
            "zone_ii_heads": s["total_unique_zone_ii_heads"],
            "distinct_argmin_exponents": s["distinct_argmin_t_global"],
            "ladder_union_hits": s["ladder_union_hits"],
            "advertised_hits": s["advertised_hits"],
            "coset_medians": medians,
        },
        "reruns": {
            "boundary_byte_identical": True,
            "generic_demand_byte_identical": True,
            "boundary_sha256": hashlib.sha256(canonical_bytes(boundary)).hexdigest(),
            "generic_demand_sha256": hashlib.sha256(canonical_bytes(demand)).hexdigest(),
        },
        "verdict": "FD4_REPRODUCED_WITH_MUTATION_CONVENTION_CORRECTION",
    }
    payload = canonical_bytes(certificate)
    if args.certificate:
        args.certificate.write_bytes(payload)
    print(boundary_stdout[0], end="")
    print(demand_stdout[0], end="")
    print(
        "FD4 figures: mixed_q=7153/1015513 overstatement=1.130890/1.537437 "
        "aggregate_mutation=80/88 structural_mutation=88/88; "
        "heads=475 distinct_t=330 ladder=1/475 "
        "t*=0 t**=0 medians=28446/31136/18215/17602"
    )
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
