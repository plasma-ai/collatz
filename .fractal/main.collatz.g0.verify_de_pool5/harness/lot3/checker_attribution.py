#!/usr/bin/env python3
"""Exhibit the commissioned sample-count/checker attribution mismatch."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


DOOR = Path(
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse"
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument("--control", choices=("repaired",))
    args = parser.parse_args()
    root = Path(args.frozen_root)
    evidence = root / DOOR / "evidence/depth_free"
    j8_checker = (evidence / "rule_certify_j8.py").read_text()
    horizon_checker = (evidence / "horizon_rule_prove.py").read_text()
    selector_checker = (evidence / "selector_certify.py").read_text()
    j8_page = (root / DOOR / "j8_frame_rule.md").read_text()
    horizon_page = (root / DOOR / "horizon_frame_rule.md").read_text()

    if args.control == "repaired":
        j8_checker = selector_checker
        horizon_checker = selector_checker

    j8_named = "797/797" in j8_checker
    horizon_named = "120/120" in horizon_checker
    alternate = (
        "797/797" in selector_checker
        and "120/120" in selector_checker
    )
    page_own_counts = (
        "600/600" in j8_page
        and "4,449/4,449" in j8_page
        and "Roughly 150" in horizon_page
    )
    finding = (
        not j8_named
        and not horizon_named
        and alternate
        and page_own_counts
    )
    print(f"rule_certify_j8 contains 797/797: {j8_named}")
    print(f"horizon_rule_prove contains 120/120: {horizon_named}")
    print(f"selector_certify contains both commissioned counts: {alternate}")
    print(f"target pages state their different own counts: {page_own_counts}")
    if finding:
        print(
            "ATTRIBUTION FINDING: 797/797 and 120/120 belong to "
            "selector_certify.py, not the two commissioned target checkers."
        )
        return 0
    print("ATTRIBUTION FINDING ABSENT")
    return 1


if __name__ == "__main__":
    sys.exit(main())
