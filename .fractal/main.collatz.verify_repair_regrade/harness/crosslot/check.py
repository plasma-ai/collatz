#!/usr/bin/env python3
"""Pinned seven-lot carrier-pointer and reconciliation check."""

from __future__ import annotations

import argparse
from pathlib import Path


def need(name: str, text: str, needles: list[str]) -> None:
    missing = [needle for needle in needles if needle not in text]
    if missing:
        print(f"FAIL {name} missing={missing}")
        raise SystemExit(1)
    print(f"EDGE_SET {name} count={len(needles)}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, required=True)
    args = ap.parse_args()
    root = args.root
    base = root / "math/spine_potential"
    g2 = base / "L528_g2_prime_top_density_kill/leads"
    pages = {
        "lot1": g2 / "floor_forced_word_law/_index.md",
        "lot2": base / "L529_no_divergent_orbit/leads/dual_completion_demand_law/_index.md",
        "lot3": g2 / "band_to_digit_transfer/_index.md",
        "lot4": g2 / "repetition_length_rigidity/_index.md",
        "lot5": g2 / "escape_time_complexity_floor/_index.md",
        "lot6": g2 / "mechanism_reach_ceiling/_index.md",
        "stub": g2 / "height_complexity_collision/_index.md",
        "l583": root / "math/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index.md",
        "l584": root / "math/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index.md",
        "runner": root / "math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/main.py",
    }
    text = {name: path.read_text() for name, path in pages.items()}

    need("lot1_to", text["lot1"], ["dual_completion_demand_law", "band_to_digit_transfer"])
    need(
        "lot2_to",
        text["lot2"],
        ["floor_forced_word_law", "band_to_digit_transfer", "height_complexity_collision"],
    )
    need(
        "lot3_to",
        text["lot3"],
        [
            "floor_forced_word_law",
            "dual_completion_demand_law",
            "repetition_length_rigidity",
            "escape_time_complexity_floor",
            "height_complexity_collision",
        ],
    )
    need("lot4_to", text["lot4"], ["escape_time_complexity_floor"])
    need(
        "lot5_to",
        text["lot5"],
        ["repetition_length_rigidity", "height_complexity_collision"],
    )
    need("lot6_to", text["lot6"], ["height_complexity_collision"])
    need(
        "fold_stub",
        text["stub"],
        [
            "Folded into",
            "band_to_digit_transfer",
            "corrected cap law",
            "eventual finite localization only",
        ],
    )
    need(
        "corrected_cap_reconciliation",
        text["lot3"],
        [
            "eventual finite localization",
            "family cardinality supplies no",
            "memberwise complexity bound",
            "They are not equivalent as stated",
        ],
    )
    need(
        "remint_reciprocity",
        text["l583"] + "\n" + text["l584"],
        [
            "L584",
            "L583",
            "This row is the REMINT",
            "This row keeps",
            "Cite L583, never this row",
        ],
    )

    stale = (
        "Evidence battery for L584" in text["runner"]
        and "all L584 legs passed" in text["runner"]
    )
    if not stale:
        print("FAIL expected pinned evidence-identity drift absent")
        return 1
    print("CROSSLOT_DEFECT remint_page_pointers_consistent=1 runner_still_names_L584=1")
    print("CROSSLOT_PINNED_POINTER_CHECK_COMPLETE edge_sets=9")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
