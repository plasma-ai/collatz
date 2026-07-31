#!/usr/bin/env python3
"""Exhibit false coverage mutations accepted by the frozen author engine."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def mutate_once(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise AssertionError(f"mutation carrier not unique: {old!r}")
    return text.replace(old, new)


def accepted(
    source: Path,
    scratch: Path,
    name: str,
    mutations: tuple[tuple[str, str], ...],
    required: tuple[str, ...],
) -> str:
    case = scratch / name
    case.mkdir(parents=True, exist_ok=True)
    target = case / source.name
    text = source.read_text()
    for old, new in mutations:
        text = mutate_once(text, old, new)
    target.write_text(text)
    output_dir = case / "out"
    output_dir.mkdir(exist_ok=True)
    result = subprocess.run(
        [sys.executable, str(target), str(output_dir)],
        cwd=case,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=90,
        check=False,
    )
    (case / "mutation.out").write_text(result.stdout)
    if result.returncode != 0:
        raise AssertionError(
            f"mutation {name} was detected (rc={result.returncode}); "
            "the expected frozen evidence-gate weakness disappeared"
        )
    for carrier in required:
        if carrier not in result.stdout:
            raise AssertionError(
                f"mutation {name} missed output carrier {carrier!r}"
            )
    return f"{name}:rc=0"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--scratch", required=True, type=Path)
    args = parser.parse_args()
    source = (
        args.root.resolve()
        / "math/spine_potential/L526_no_nontrivial_t_cycles/doors/"
        "corner_window/evidence/signed_residual_carry/independent_recheck.py"
    )
    scratch = args.scratch.resolve()
    scratch.mkdir(parents=True, exist_ok=True)

    findings = []
    findings.append(
        accepted(
            source,
            scratch,
            "zero_prefix_inventory",
            (("for x0 in range(1, 400):", "for x0 in range(1, 1):"),),
            (
                "0 prefix states, bad=0",
                "INDEPENDENT RECHECK PASS: 0 failures",
            ),
        )
    )
    findings.append(
        accepted(
            source,
            scratch,
            "zero_closure_inventory",
            (
                (
                    "closures = 0\nbad_member = 0\nfor c in (1, -1):\n"
                    "    for x0 in range(1, 3000):",
                    "closures = 0\nbad_member = 0\nfor c in (1, -1):\n"
                    "    for x0 in range(1, 1):",
                ),
            ),
            (
                "0 closed orbits, bad=0",
                "INDEPENDENT RECHECK PASS: 0 failures",
            ),
        )
    )
    findings.append(
        accepted(
            source,
            scratch,
            "drop_twin_representative",
            (
                (
                    "17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34",
                    "17, 25, 37, 55, 82, 41, 61, 91, 136, 68",
                ),
            ),
            (
                "14 representatives",
                "14/14",
                "INDEPENDENT RECHECK PASS: 0 failures",
            ),
        )
    )
    findings.append(
        accepted(
            source,
            scratch,
            "double_prefix_count",
            (("prefix_states += 1", "prefix_states += 2"),),
            (
                "103740 prefix states, bad=0",
                "INDEPENDENT RECHECK PASS: 0 failures",
            ),
        )
    )

    # The valuation row proves only the denominator is odd.  There is no
    # executable first-even-position valuation calculation in the engine.
    source_text = source.read_text()
    if "def valuation" in source_text or "def v2" in source_text:
        raise AssertionError("a valuation implementation appeared unexpectedly")
    if "if den % 2 != 1:" not in source_text:
        raise AssertionError("odd-denominator carrier changed")

    print(
        "FINDING author_coverage_gates "
        + " | ".join(findings)
        + "; false advertised inventories still reach the terminal PASS"
    )
    print(
        "FINDING valuation_row_scope source lines 139-167 attribute branch "
        "separation to the first-even v2 fact and say to check that directly, "
        "but executable bad_v2 checks only denominator parity while a separate "
        "set-intersection row checks disjointness; universal v2 equality is not "
        "an executable predicate"
    )


if __name__ == "__main__":
    main()
