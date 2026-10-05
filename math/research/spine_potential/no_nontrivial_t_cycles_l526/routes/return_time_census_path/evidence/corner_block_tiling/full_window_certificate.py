#!/usr/bin/env python3
"""Exact tiling certificate for the N=25 corner-budget marginal."""
from __future__ import annotations

import argparse
import json
from decimal import Decimal, getcontext
from pathlib import Path

FLOOR_T = 11235001691093021257301
XSTAR = 17233559145553948757361
FIXED_LIVE_ODD_MINIMA = 2999134612042387894158


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--result",
        type=Path,
        default=Path(__file__).with_name("output") / "validation" / "result.json",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).with_name("full_window_certificate.json"),
    )
    args = parser.parse_args()
    data = json.loads(args.result.read_text())
    rows = [
        row
        for row in data["rows"]
        if row["kind"] == "corner" and row["N"] == 25
    ]
    assert len(rows) == 1
    row = rows[0]
    audit = row["full_prefix_audit"]
    assert audit["discrepancy_points"] == 0
    assert audit["max_descent_threshold_below_corner_low"] is True
    assert audit["pathmerge_boundary_crossings"] == 0
    assert audit["pathmerge_endpoint_equalities"] == 0

    N = 25
    width = 1 << N
    domain = 1 << (N - 2)
    low = FLOOR_T + 2
    high = XSTAR
    # A full n==3 mod 4 block is base+3,...,base+2^N-1.
    first_base = ceil_div(low - 3, width) * width
    last_base = ((high - (width - 1)) // width) * width
    assert first_base <= last_base
    blocks = (last_base - first_base) // width + 1
    assert first_base + 3 >= low
    assert last_base + width - 1 <= high

    path_survivors = row["configs"]["pathmerge"]["survivors"]
    budget_survivors = row["configs"]["corner_budget"]["survivors"]
    budget_marginal_per_block = path_survivors - budget_survivors
    class_nodes_per_block = row["configs"]["corner_budget"]["nodes"]
    assert budget_marginal_per_block == 343765
    assert class_nodes_per_block == 284795
    assert (
        row["configs"]["corner_budget"]["weighted_reasons"]["coefficient"] == 0
    )

    excluded = blocks * budget_marginal_per_block
    class_ops = blocks * class_nodes_per_block
    raw_odd_window = (high - low) // 2 + 1
    assert raw_odd_window >= FIXED_LIVE_ODD_MINIMA
    # The door's earlier filters may overlap this sieve adversarially.
    # Subtract their entire possible population before claiming a live count.
    prior_nonlive_upper = raw_odd_window - FIXED_LIVE_ODD_MINIMA
    live_excluded_lower = max(0, excluded - prior_nonlive_upper)
    measured_certificate_iterations = (
        audit["steps"]
        + audit["pathmerge_uniformity_checks"]
        + sum(r["direct_integrated"]["direct_steps"] for r in data["rows"])
        + sum(
            config["nodes"]
            for r in data["rows"]
            for config in r["configs"].values()
        )
    )
    certificate_overhead_upper = 1_000_000_000
    assert measured_certificate_iterations < certificate_overhead_upper
    charged_class_ops = class_ops + certificate_overhead_upper
    # Exact form of class_ops < 3.5*live_excluded_lower.
    assert 2 * charged_class_ops < 7 * live_excluded_lower
    getcontext().prec = 50
    excluded_fraction = Decimal(live_excluded_lower) / Decimal(
        FIXED_LIVE_ODD_MINIMA
    )
    door_ratio = Decimal(2 * charged_class_ops) / Decimal(
        7 * live_excluded_lower
    )

    result = {
        "status": "PASS",
        "scope": (
            "complete 2^25-aligned blocks inside the certified corner "
            "window; endpoint fragments deliberately omitted"
        ),
        "uniformity_basis": {
            "parity_and_budget": "depend only on n mod 2^25",
            "descent_threshold_max": (
                f"{audit['max_descent_threshold_num']}/"
                f"{audit['max_descent_threshold_den']}"
            ),
            "descent_threshold_below_corner_low": audit[
                "max_descent_threshold_below_corner_low"
            ],
            "pathmerge_prefix_checks": audit["pathmerge_uniformity_checks"],
            "pathmerge_boundary_crossings": audit[
                "pathmerge_boundary_crossings"
            ],
            "pathmerge_endpoint_equalities": audit[
                "pathmerge_endpoint_equalities"
            ],
        },
        "tiling": {
            "N": N,
            "width": width,
            "n_3_mod_4_per_block": domain,
            "first_base": first_base,
            "first_included_n": first_base + 3,
            "last_base": last_base,
            "last_included_n": last_base + width - 1,
            "complete_blocks": blocks,
            "lower_fragment": [low, first_base + 2],
            "upper_fragment": [last_base + width, high],
            "complete_block_starts": blocks * domain,
        },
        "budget_marginal": {
            "pathmerge_survivors_per_block": path_survivors,
            "budget_survivors_per_block": budget_survivors,
            "excluded_per_block": budget_marginal_per_block,
            "raw_window_excluded_complete_blocks": excluded,
            "raw_odd_window_population": raw_odd_window,
            "fixed_live_odd_minima_denominator": FIXED_LIVE_ODD_MINIMA,
            "prior_nonlive_upper_bound": prior_nonlive_upper,
            "live_excluded_lower_bound_after_worst_overlap": live_excluded_lower,
            "certified_live_fraction_lower_decimal": str(excluded_fraction),
        },
        "price": {
            "class_nodes_per_block": class_nodes_per_block,
            "class_ops_complete_blocks": class_ops,
            "measured_certificate_iterations": measured_certificate_iterations,
            "certificate_overhead_charged_upper": certificate_overhead_upper,
            "total_charged_class_ops": charged_class_ops,
            "exact_bar_inequality": (
                f"2*{charged_class_ops} < 7*{live_excluded_lower}"
            ),
            "door_ratio_decimal": str(door_ratio),
            "passes": True,
        },
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
