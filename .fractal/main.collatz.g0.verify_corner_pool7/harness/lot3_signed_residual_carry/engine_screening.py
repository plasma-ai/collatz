#!/usr/bin/env python3
"""Screen all author PASS rows and run the false-coverage gate attacks."""

from __future__ import annotations

import argparse
import ast
import subprocess
import sys
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--scratch", required=True, type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    source = (
        root
        / "math/spine_potential/L526_no_nontrivial_t_cycles/doors/"
        "corner_window/evidence/signed_residual_carry/independent_recheck.py"
    )
    tree = ast.parse(source.read_text(), filename=str(source))
    reports = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "report"
    ]
    if len(reports) != 21:
        raise AssertionError(f"source has {len(reports)} report rows, expected 21")

    helper = Path(__file__).resolve().parent / "author_gate_mutations.py"
    result = subprocess.run(
        [
            sys.executable,
            str(helper),
            "--root",
            str(root),
            "--scratch",
            str(args.scratch.resolve() / "author_mutations"),
        ],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=180,
        check=False,
    )
    print(result.stdout, end="")
    if result.returncode:
        raise AssertionError(f"author gate mutation leg failed rc={result.returncode}")
    for carrier in ("FINDING author_coverage_gates", "FINDING valuation_row_scope"):
        if carrier not in result.stdout:
            raise AssertionError(f"missing screening carrier {carrier}")

    print(
        "PASS engine_row_inventory 21/21 report() rows located. Formula/constant "
        "rows have concrete falsifiers in controls; rows 1-3, 10, and 13-15 "
        "have unpinned advertised inventory counts, and row 6 is definition-level "
        "denominator parity rather than the claimed direct v2-position check"
    )


if __name__ == "__main__":
    main()
