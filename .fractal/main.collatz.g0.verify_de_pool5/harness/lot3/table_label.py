#!/usr/bin/env python3
"""Exhibit the un-floored logarithm labels in the horizon exact-data table."""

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
    parser.add_argument("--control", choices=("floor_headers",))
    args = parser.parse_args()
    root = Path(args.frozen_root)
    page = (root / DOOR / "horizon_frame_rule.md").read_text()
    checker = (
        root / DOOR / "evidence/depth_free/horizon_rule_prove.py"
    ).read_text()
    if args.control == "floor_headers":
        page = page.replace(
            "| j | q_j | p_j | m | log2\\|D_j\\| | log2 K_{8,j} |",
            "| j | q_j | p_j | m | floor(log2\\|D_j\\|) | "
            "floor(log2 K_{8,j}) |",
        )

    unqualified = (
        "| j | q_j | p_j | m | log2\\|D_j\\| | log2 K_{8,j} |"
        in page
    )
    implementation_is_floor = (
        '"log2_abs_Dj": L.D.bit_length() - 1' in checker
        and '"log2_K": L.K.bit_length() - 1' in checker
    )
    D10 = abs((1 << 50508) - 3**31867)
    exact_witness = (
        D10 > 1
        and D10 % 2 == 1
        and D10.bit_length() - 1 == 50490
        and D10 != (1 << 50490)
    )
    finding = unqualified and implementation_is_floor and exact_witness
    print(f"unqualified logarithm headers present: {unqualified}")
    print(f"checker records bit_length()-1 floors: {implementation_is_floor}")
    print(
        "D10 witness: odd>1, floor(log2|D10|)=50490, "
        f"|D10|!=2^50490: {exact_witness}"
    )
    if finding:
        print(
            "TABLE-LABEL FINDING: the table displays log2 values as integers, "
            "but the certificate computes their floors."
        )
        return 0
    print("TABLE-LABEL FINDING ABSENT")
    return 1


if __name__ == "__main__":
    sys.exit(main())
