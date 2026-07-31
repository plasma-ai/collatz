#!/usr/bin/env python3
"""Check the frozen per-site script's own j=3..13 coverage sentence."""

from __future__ import annotations

import argparse
import ast
import sys
from pathlib import Path


SOURCE = (
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse/leads/adjacent_cluster_transport/"
    "evidence/new_adjacent_cluster.py"
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument(
        "--control", choices=("repair_coverage_note",), default=None
    )
    args = parser.parse_args()
    source = (Path(args.frozen_root).resolve() / SOURCE).read_text()
    if args.control == "repair_coverage_note":
        source = source.replace(
            "and the coalesced formula at all levels",
            "and the coalesced formula through j <= 8",
            1,
        )
    module = ast.parse(source)
    doc = ast.get_docstring(module) or ""
    has_all_levels_claim = "coalesced formula at all levels" in doc
    has_break_at_nine = any(
        isinstance(node, ast.If)
        and isinstance(node.test, ast.Compare)
        and any(isinstance(child, ast.Break) for child in ast.walk(node))
        and "j >= 9" in ast.unparse(node.test)
        for node in ast.walk(module)
    )
    print(f"doc_claims_all_levels={has_all_levels_claim}")
    print(f"loop_breaks_at_j_ge_9={has_break_at_nine}")
    if has_all_levels_claim and has_break_at_nine:
        print(
            "SOURCE-COVERAGE FINDING CONFIRMED: the script's reproducibility "
            "note claims j=3..13 coalesced checks, but execution stops before j=9."
        )
        return 0
    print("SOURCE-COVERAGE FINDING ABSENT (note repaired or loop changed)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
