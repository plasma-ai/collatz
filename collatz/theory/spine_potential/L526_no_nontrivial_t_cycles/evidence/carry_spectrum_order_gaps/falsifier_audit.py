#!/usr/bin/env python3
"""Adversarial exact audit of the raw T1--T3 variation."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
from pathlib import Path
from typing import Any


def sig(row: dict[str, Any]) -> tuple[int, ...]:
    return tuple(row["below_offsets"] + row["above_offsets"])


def reduced(row: dict[str, Any]) -> tuple[int, ...]:
    vector = sig(row)
    assert vector
    return tuple(v - vector[0] for v in vector)


def compact(row: dict[str, Any]) -> dict[str, Any]:
    return {
        "x": row["x"],
        "target": row["target"],
        "rank": row["insertion_rank"],
        "raw": list(sig(row)),
        "anchor_free": list(reduced(row)),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tables", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    cells = [json.loads(line) for line in args.tables.read_text().splitlines() if line]

    # Exact decomposition of same-cell/same-rank variation.
    same_rank_groups = same_rank_pairs = 0
    first_decomposition = None
    for cell in cells:
        groups: dict[int, list[dict[str, Any]]] = collections.defaultdict(list)
        for row in cell["targets"]:
            if row["full_window"]:
                groups[row["insertion_rank"]].append(row)
        for rank, rows in groups.items():
            if len(rows) < 2:
                continue
            same_rank_groups += 1
            for left, right in itertools.combinations(rows, 2):
                same_rank_pairs += 1
                shift = left["target"] - right["target"]
                differences = tuple(b - a for a, b in zip(sig(left), sig(right)))
                assert all(value == shift for value in differences)
                assert reduced(left) == reduced(right)
                if first_decomposition is None:
                    first_decomposition = {
                        "cell": cell["cell"],
                        "rank": rank,
                        "left": compact(left),
                        "right": compact(right),
                        "coordinatewise_right_minus_left": shift,
                        "target_left_minus_target_right": shift,
                        "anchor_free_shapes_equal": True,
                    }

    # T1 after quotienting the uniform anchor translation.
    by_k: dict[int, list[dict[str, Any]]] = collections.defaultdict(list)
    for cell in cells:
        by_k[cell["cell"]["K"]].append(cell)
    strata: dict[str, dict[str, int]] = collections.defaultdict(lambda: {"comparisons": 0, "raw_equal": 0, "anchor_free_equal": 0})
    first_anchor_free_difference = None
    for k, group in sorted(by_k.items()):
        for left, right in itertools.combinations(group, 2):
            lm = {r["x"]: r for r in left["targets"] if r["full_window"]}
            rm = {r["x"]: r for r in right["targets"] if r["full_window"]}
            signs = sorted([left["cell"]["sign"], right["cell"]["sign"]])
            stratum = "+".join(signs)
            for x in sorted(lm.keys() & rm.keys()):
                row = strata[stratum]
                row["comparisons"] += 1
                row["raw_equal"] += int(sig(lm[x]) == sig(rm[x]))
                row["anchor_free_equal"] += int(reduced(lm[x]) == reduced(rm[x]))
                if first_anchor_free_difference is None and reduced(lm[x]) != reduced(rm[x]):
                    first_anchor_free_difference = {
                        "K": k,
                        "x": x,
                        "left_cell": left["cell"],
                        "right_cell": right["cell"],
                        "left": compact(lm[x]),
                        "right": compact(rm[x]),
                    }

    # T2, raw and quotient shapes, plus a supplementary partial-window count.
    t2_rows = []
    eligible_full = full_raw_varying = full_reduced_varying = 0
    eligible_all = all_raw_varying = 0
    for cell in cells:
        full = [r for r in cell["targets"] if r["full_window"]]
        all_rows = cell["targets"]
        raw_unique = len({sig(r) for r in full})
        reduced_unique = len({reduced(r) for r in full})
        all_unique = len({sig(r) for r in all_rows})
        rank_unique = len({r["insertion_rank"] for r in full})
        if len(full) >= 2:
            eligible_full += 1
            full_raw_varying += int(raw_unique > 1)
            full_reduced_varying += int(reduced_unique > 1)
            # The anchor-free neighborhood is a function of cell and rank;
            # different ranks may coincidentally share a shape.
            assert reduced_unique <= rank_unique
        if len(all_rows) >= 2:
            eligible_all += 1
            all_raw_varying += int(all_unique > 1)
        t2_rows.append({
            "cell": cell["cell"],
            "full_targets": len(full),
            "full_raw_unique": raw_unique,
            "full_anchor_free_unique": reduced_unique,
            "full_unique_ranks": rank_unique,
            "all_targets_including_boundaries": len(all_rows),
            "all_raw_unique_including_boundaries": all_unique,
        })

    output = {
        "same_cell_same_rank_decomposition": {
            "groups": same_rank_groups,
            "pairs": same_rank_pairs,
            "all_raw_variation_is_uniform_anchor_translation": True,
            "all_anchor_free_shapes_equal_within_group": True,
            "first_witness": first_decomposition,
        },
        "T1_anchor_free": {
            "strata": dict(strata),
            "total": {
                key: sum(row[key] for row in strata.values())
                for key in ["comparisons", "raw_equal", "anchor_free_equal"]
            },
            "first_anchor_free_difference": first_anchor_free_difference,
        },
        "T2_anchor_free": {
            "full_window_eligible_cells": eligible_full,
            "raw_varying_cells": full_raw_varying,
            "anchor_free_varying_cells": full_reduced_varying,
            "boundary_inclusive_eligible_cells": eligible_all,
            "boundary_inclusive_raw_varying_cells": all_raw_varying,
            "cell_rows": t2_rows,
        },
        "audit_read": {
            "T1": "cell dependence survives removal of the tautological anchor translation iff anchor_free_equal < comparisons",
            "T2": "x changes the anchor in every eligible cell, but changes the local neighborhood only when the insertion rank changes",
            "T3": "mixed: raw target-centered vectors are not rank-only, while their quotient by uniform translation is exactly cell-and-rank local",
        },
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    total = output["T1_anchor_free"]["total"]
    print(json.dumps({
        "same_rank_groups": same_rank_groups,
        "same_rank_pairs": same_rank_pairs,
        "T1_anchor_free_total": total,
        "T1_strata": dict(strata),
        "T2": {k: output["T2_anchor_free"][k] for k in [
            "full_window_eligible_cells", "raw_varying_cells",
            "anchor_free_varying_cells", "boundary_inclusive_eligible_cells",
            "boundary_inclusive_raw_varying_cells"]},
        "T3_read": output["audit_read"]["T3"],
    }, indent=2))
    print("AUDIT_OK")


if __name__ == "__main__":
    main()
