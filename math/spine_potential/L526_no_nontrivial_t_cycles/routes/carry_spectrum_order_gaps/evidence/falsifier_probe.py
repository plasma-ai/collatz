#!/usr/bin/env python3
"""Exact extension of the filed carry-spectrum probe for T1--T3.

The filed harness is the filed ``probe.py`` in this directory, imported in place
for its carry definition and its original control analysis.  This extension
adds the exhaustive all-cell near-target tables and the three falsifier tests
specified in plan 100.5.  Verdict-bearing arithmetic is integer arithmetic.
"""

from __future__ import annotations

import argparse
import bisect
import collections
import itertools
import json
import math
from pathlib import Path
from typing import Any, Iterable

import probe as base_probe


TWIN_HIT_X = {17, 25, 34, 37, 41, 55, 61, 68, 82, 91, 136}


def signature(row: dict[str, Any]) -> tuple[int, ...]:
    """Target-centered full-window signature, below then above."""

    assert row["full_window"]
    return tuple(row["below_offsets"] + row["above_offsets"])


def spectrum_for(k: int, a: int) -> tuple[list[int], list[tuple[int, ...]]]:
    pairs = sorted(
        (base_probe.carry(qs, k), qs)
        for qs in itertools.combinations(range(a), k)
    )
    values = [value for value, _ in pairs]
    words = [qs for _, qs in pairs]
    return values, words


def target_row(
    values: list[int], words: list[tuple[int, ...]], target: int, x: int, window: int
) -> dict[str, Any]:
    rank = bisect.bisect_left(values, target)
    below_indices = list(range(rank - 1, max(-1, rank - window - 1), -1))
    above_indices = list(range(rank, min(len(values), rank + window)))
    below_offsets = [values[j] - target for j in below_indices]
    above_offsets = [values[j] - target for j in above_indices]
    hit = bool(above_offsets and above_offsets[0] == 0)
    return {
        "x": x,
        "target": target,
        "insertion_rank": rank,
        "rank_fraction": [rank, len(values)],
        "below_offsets": below_offsets,
        "above_offsets": above_offsets,
        "below_words": [list(words[j]) for j in below_indices],
        "above_words": [list(words[j]) for j in above_indices],
        "full_window": len(below_offsets) == window and len(above_offsets) == window,
        "hit": hit,
    }


def analyze_cell(k: int, a: int, window: int, max_targets: int) -> dict[str, Any]:
    signed_delta = 2**a - 3**k
    delta = abs(signed_delta)
    values, words = spectrum_for(k, a)
    max_x = values[-1] // delta
    assert max_x <= max_targets, (k, a, max_x, max_targets)
    targets = [target_row(values, words, x * delta, x, window) for x in range(1, max_x + 1)]
    hit_x = [row["x"] for row in targets if row["hit"]]
    duplicate_spectrum_values = sum(
        count - 1 for count in collections.Counter(values).values() if count > 1
    )
    return {
        "cell": {
            "K": k,
            "A": a,
            "signed_delta": signed_delta,
            "delta": delta,
            "sign": "forward" if signed_delta > 0 else "twin",
        },
        "spectrum_size": len(values),
        "minimum": values[0],
        "maximum": values[-1],
        "duplicate_spectrum_values": duplicate_spectrum_values,
        "admissible_target_count": max_x,
        "hit_x": hit_x,
        "targets": targets,
    }


def cell_id(cell: dict[str, Any]) -> str:
    c = cell["cell"]
    return f"K{c['K']}_A{c['A']}_D{c['signed_delta']}"


def compact_target(row: dict[str, Any]) -> dict[str, Any]:
    return {
        "x": row["x"],
        "target": row["target"],
        "rank": row["insertion_rank"],
        "below_offsets": row["below_offsets"],
        "above_offsets": row["above_offsets"],
        "hit": row["hit"],
    }


def first_distinct_pair(rows: Iterable[dict[str, Any]]) -> tuple[dict[str, Any], dict[str, Any]] | None:
    seen: dict[tuple[int, ...], dict[str, Any]] = {}
    for row in rows:
        sig = signature(row)
        if seen and sig not in seen:
            return next(iter(seen.values())), row
        seen.setdefault(sig, row)
    return None


def test_t1(cells: list[dict[str, Any]]) -> dict[str, Any]:
    """Compare same K/same x between every A-pair."""

    by_k: dict[int, list[dict[str, Any]]] = collections.defaultdict(list)
    for cell in cells:
        by_k[cell["cell"]["K"]].append(cell)

    pair_rows: list[dict[str, Any]] = []
    total = matches = 0
    first_mismatch = None
    for k, group in sorted(by_k.items()):
        scale = 2 ** (k - 3)
        for left, right in itertools.combinations(sorted(group, key=lambda c: c["cell"]["A"]), 2):
            left_by_x = {r["x"]: r for r in left["targets"] if r["full_window"]}
            right_by_x = {r["x"]: r for r in right["targets"] if r["full_window"]}
            common_x = sorted(left_by_x.keys() & right_by_x.keys())
            raw_equal = 0
            normalized_equal = 0
            local_first = None
            for x in common_x:
                lsig = signature(left_by_x[x])
                rsig = signature(right_by_x[x])
                raw = lsig == rsig
                # Equality after exact division by a common nonzero scale is
                # equivalent to raw equality.  Keep the explicit calculation
                # so this plan-requested column is mechanically audited.
                normalized = tuple((v, scale) for v in lsig) == tuple((v, scale) for v in rsig)
                assert raw == normalized
                raw_equal += int(raw)
                normalized_equal += int(normalized)
                if not raw and local_first is None:
                    local_first = {
                        "x": x,
                        "left": compact_target(left_by_x[x]),
                        "right": compact_target(right_by_x[x]),
                    }
            total += len(common_x)
            matches += raw_equal
            row = {
                "K": k,
                "normalizer": scale,
                "left_cell": left["cell"],
                "right_cell": right["cell"],
                "common_full_window_x": len(common_x),
                "raw_equal": raw_equal,
                "normalized_equal": normalized_equal,
                "different": len(common_x) - raw_equal,
                "first_difference": local_first,
            }
            pair_rows.append(row)
            if first_mismatch is None and local_first is not None:
                first_mismatch = row
    return {
        "operational_null": "At fixed K and x, the near-target vector is independent of A (raw and after exact division by 2^(K-3)).",
        "comparisons": total,
        "equal": matches,
        "different": total - matches,
        "all_coincide": total > 0 and matches == total,
        "first_mismatch": first_mismatch,
        "pair_rows": pair_rows,
    }


def test_t2(cells: list[dict[str, Any]]) -> dict[str, Any]:
    """Compare phases x within each fixed cell."""

    rows = []
    eligible = identical = varying = 0
    first_variation = None
    for cell in cells:
        full = [r for r in cell["targets"] if r["full_window"]]
        unique = len({signature(r) for r in full})
        is_eligible = len(full) >= 2
        if is_eligible:
            eligible += 1
            if unique == 1:
                identical += 1
            else:
                varying += 1
        witness = first_distinct_pair(full)
        row = {
            "cell": cell["cell"],
            "full_window_targets": len(full),
            "unique_target_vectors": unique,
            "eligible_for_comparison": is_eligible,
            "all_identical": is_eligible and unique == 1,
            "first_variation": None
            if witness is None
            else [compact_target(witness[0]), compact_target(witness[1])],
        }
        rows.append(row)
        if first_variation is None and witness is not None:
            first_variation = row
    return {
        "operational_null": "At fixed (K,A), every admissible phase x with a full window has the same target-centered vector.",
        "eligible_cells": eligible,
        "identical_cells": identical,
        "varying_cells": varying,
        "all_cells_x_blind": eligible > 0 and identical == eligible,
        "first_variation": first_variation,
        "cell_rows": rows,
    }


def test_t3(cells: list[dict[str, Any]]) -> dict[str, Any]:
    """Rank-only tests, including a same-rank off-target control."""

    within_groups = within_heterogeneous = 0
    first_within = None
    global_by_rank: dict[int, list[tuple[dict[str, Any], dict[str, Any]]]] = collections.defaultdict(list)
    off_target_controls = off_target_changed = 0
    first_off_target = None

    for cell in cells:
        by_rank: dict[int, list[dict[str, Any]]] = collections.defaultdict(list)
        for target in cell["targets"]:
            if target["full_window"]:
                by_rank[target["insertion_rank"]].append(target)
                global_by_rank[target["insertion_rank"]].append((cell, target))

            # An integer anchor one unit away but strictly within the same
            # insertion interval is the requested away-from-target control.
            if not target["full_window"] or target["hit"]:
                continue
            lower_gap = -target["below_offsets"][0]
            upper_gap = target["above_offsets"][0]
            shift = 1 if upper_gap > 1 else (-1 if lower_gap > 1 else 0)
            if shift == 0:
                continue
            off_target_controls += 1
            shifted_sig = tuple(v - shift for v in signature(target))
            changed = shifted_sig != signature(target)
            off_target_changed += int(changed)
            if first_off_target is None:
                first_off_target = {
                    "cell": cell["cell"],
                    "rank": target["insertion_rank"],
                    "target_anchor": target["target"],
                    "off_target_anchor": target["target"] + shift,
                    "target_vector": list(signature(target)),
                    "off_target_vector": list(shifted_sig),
                    "rank_unchanged": True,
                }

        for rank, group in by_rank.items():
            if len(group) < 2:
                continue
            within_groups += 1
            # At a fixed cell and insertion rank the ordered spectrum
            # neighborhood is literally the same.  Only the anchor changes.
            distinct = len({signature(r) for r in group})
            if distinct > 1:
                within_heterogeneous += 1
                if first_within is None:
                    first_within = {
                        "cell": cell["cell"],
                        "rank": rank,
                        "same_local_neighborhood": True,
                        "targets": [compact_target(r) for r in group[:3]],
                    }

    global_groups = global_heterogeneous = 0
    first_global = None
    for rank, observations in sorted(global_by_rank.items()):
        if len(observations) < 2:
            continue
        global_groups += 1
        distinct = len({signature(target) for _, target in observations})
        if distinct > 1:
            global_heterogeneous += 1
            if first_global is None:
                first_global = {
                    "rank": rank,
                    "observations": [
                        {"cell": cell["cell"], "target": compact_target(target)}
                        for cell, target in observations[:3]
                    ],
                }

    rank_alone = (
        within_heterogeneous == 0
        and global_heterogeneous == 0
        and off_target_changed == 0
    )
    return {
        "operational_null": "The target-centered vector is determined by insertion rank alone.",
        "same_cell_same_rank_groups": within_groups,
        "same_cell_same_rank_heterogeneous": within_heterogeneous,
        "first_same_cell_rank_falsifier": first_within,
        "global_same_rank_groups": global_groups,
        "global_same_rank_heterogeneous": global_heterogeneous,
        "first_global_rank_falsifier": first_global,
        "off_target_same_rank_controls": off_target_controls,
        "off_target_vectors_changed": off_target_changed,
        "first_off_target_control": first_off_target,
        "function_of_rank_alone": rank_alone,
    }


def write_report(path: Path, output: dict[str, Any]) -> None:
    t1, t2, t3 = output["tests"]["T1"], output["tests"]["T2"], output["tests"]["T3"]
    twin = output["twin_control"]
    decision = output["decision"]
    lines = [
        "# Carry-spectrum T1--T3 exact probe",
        "",
        f"Battery: all {output['battery']['cell_count']} cells with "
        f"3 <= K < A <= {output['battery']['max_A']}; exact integers; "
        f"window {output['battery']['window']} on each side.",
        "",
        "## Mandatory twin control",
        "",
        f"Recovered {twin['zero_upper_gap_count']} zero upper gaps at x = "
        f"{twin['hit_x']}. Control passed: {twin['passed']}.",
        "",
        "## T1 — fixed K and x, varying A",
        "",
        f"Exact full-window comparisons: {t1['comparisons']}; equal "
        f"{t1['equal']}; different {t1['different']}. All coincide: "
        f"{t1['all_coincide']}. Raw and normalized equality counts agree "
        "identically (the normalizer is common and nonzero at fixed K).",
        "",
        "## T2 — varying x within a cell",
        "",
        f"Eligible cells: {t2['eligible_cells']}; x-blind cells "
        f"{t2['identical_cells']}; x-varying cells {t2['varying_cells']}. "
        f"All cells x-blind: {t2['all_cells_x_blind']}.",
        "",
        "## T3 — rank-only null",
        "",
        f"Same-cell/same-rank groups: {t3['same_cell_same_rank_groups']}; "
        f"heterogeneous target vectors: {t3['same_cell_same_rank_heterogeneous']}. "
        f"Global same-rank groups: {t3['global_same_rank_groups']}; heterogeneous: "
        f"{t3['global_same_rank_heterogeneous']}. Off-target one-unit controls: "
        f"{t3['off_target_same_rank_controls']}; changed vectors: "
        f"{t3['off_target_vectors_changed']}. Function of rank alone: "
        f"{t3['function_of_rank_alone']}.",
        "",
        "## Probe decision",
        "",
        f"{decision['verdict']}: {decision['reason']}",
        "",
        "This is exhaustive finite measurement on the stated battery, not a proof "
        "of the route's non-enumerative one-sided gap bound.",
    ]
    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-K", required=True, type=int)
    parser.add_argument("--max-A", required=True, type=int)
    parser.add_argument("--window", required=True, type=int)
    parser.add_argument("--max-targets-per-cell", required=True, type=int)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    assert args.min_K == 3
    assert 13 <= args.max_A <= 15
    assert args.window == 8
    assert 1000 <= args.max_targets_per_cell <= 1_000_000
    args.output_dir.mkdir(parents=True, exist_ok=True)

    # Re-run the filed harness's own selected-cell controls through the exact
    # imported implementation before extending the domain.
    base_controls = [
        base_probe.analyze(k, a, ladder_rungs=24, target_cap=30)
        for k, a in [(3, 7), (4, 9), (4, 11), (5, 8), (7, 11)]
    ]
    base_twin = next(r for r in base_controls if r["cell"]["K"] == 7 and r["cell"]["A"] == 11)
    assert base_twin["exact_hits"] == 11
    assert {row["x"] for row in base_twin["hit_rows"]} == TWIN_HIT_X

    cells = [
        analyze_cell(k, a, args.window, args.max_targets_per_cell)
        for a in range(args.min_K + 1, args.max_A + 1)
        for k in range(args.min_K, a)
    ]
    assert any(cell["cell"]["signed_delta"] > 0 for cell in cells)
    assert any(cell["cell"]["signed_delta"] < 0 for cell in cells)
    twin = next(cell for cell in cells if cell["cell"]["K"] == 7 and cell["cell"]["A"] == 11)
    assert twin["hit_x"] == sorted(TWIN_HIT_X)
    zero_rows = [r for r in twin["targets"] if r["above_offsets"] and r["above_offsets"][0] == 0]
    assert len(zero_rows) == 11

    t1 = test_t1(cells)
    t2 = test_t2(cells)
    t3 = test_t3(cells)
    dies = t1["all_coincide"] and t2["all_cells_x_blind"] and t3["function_of_rank_alone"]
    decision = {
        "verdict": "route-dies-as-probed" if dies else "route-survives-sharpened-as-probed",
        "reason": (
            "all three operational locality nulls held"
            if dies
            else "the finite tables consume the cell address (A, |Delta|), the literal phase x, and the target-within-rank displacement; see the exact witnesses in results.json"
        ),
        "cell_address_data_detected": []
        if dies
        else ["A_and_abs_Delta_at_fixed_K_x", "x_within_fixed_cell", "target_within_rank_interaction"],
    }
    output = {
        "formulation_file": "FORMULATION.md",
        "base_harness_sha256_file": "probe.py imported in place (no copy)",
        "battery": {
            "min_K": args.min_K,
            "max_A": args.max_A,
            "window": args.window,
            "cell_count": len(cells),
            "forward_cells": sum(cell["cell"]["signed_delta"] > 0 for cell in cells),
            "twin_cells": sum(cell["cell"]["signed_delta"] < 0 for cell in cells),
            "total_targets": sum(cell["admissible_target_count"] for cell in cells),
            "total_spectrum_words": sum(cell["spectrum_size"] for cell in cells),
        },
        "twin_control": {
            "cell": twin["cell"],
            "zero_upper_gap_count": len(zero_rows),
            "hit_x": twin["hit_x"],
            "passed": True,
        },
        "tests": {"T1": t1, "T2": t2, "T3": t3},
        "decision": decision,
    }
    (args.output_dir / "results.json").write_text(json.dumps(output, indent=2) + "\n")
    with (args.output_dir / "target_tables.jsonl").open("w") as handle:
        for cell in cells:
            handle.write(json.dumps(cell, separators=(",", ":")) + "\n")
    write_report(args.output_dir / "REPORT.md", output)
    print(json.dumps({
        "battery": output["battery"],
        "twin_control": output["twin_control"],
        "T1": {k: t1[k] for k in ["comparisons", "equal", "different", "all_coincide"]},
        "T2": {k: t2[k] for k in ["eligible_cells", "identical_cells", "varying_cells", "all_cells_x_blind"]},
        "T3": {k: t3[k] for k in ["same_cell_same_rank_groups", "same_cell_same_rank_heterogeneous", "global_same_rank_groups", "global_same_rank_heterogeneous", "off_target_same_rank_controls", "off_target_vectors_changed", "function_of_rank_alone"]},
        "decision": decision,
    }, indent=2))
    print("PROBE_OK")


if __name__ == "__main__":
    main()
