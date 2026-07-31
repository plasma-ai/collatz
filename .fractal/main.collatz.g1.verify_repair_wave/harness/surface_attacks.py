#!/usr/bin/env python3
"""Reproduce repaired-card surface failures from frozen bytes in scratch copies."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


def run_aggregate(source: Path, timeout: int) -> tuple[int, str]:
    result = subprocess.run(
        [sys.executable, "main.py"],
        cwd=source,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
        check=False,
    )
    return result.returncode, result.stdout


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    if text.count(old) != 1:
        raise AssertionError(("mutation target count", path, text.count(old), old))
    path.write_text(text.replace(old, new))


def l600_attack(pin: Path, timeout: int) -> dict[str, Any]:
    evidence = pin / "math/g1_tower/L600_post_tape_universality/evidence"
    stale_source = (evidence / "extended_post_tape.py").read_text()
    stale_clause = (
        "every depth, gap, pd flag and clearance inside the window) is FIXED"
    )
    if stale_clause not in stale_source:
        raise AssertionError("the stale excised clearance clause was not found")

    with tempfile.TemporaryDirectory(prefix="l600_surface_") as raw:
        copy = Path(raw) / "evidence"
        shutil.copytree(evidence, copy)
        target = copy / "extended_post_tape3.py"
        replace_once(
            target,
            "target = (-pow(8, -1, 3 ** k)) % 3 ** k",
            "target = ((-pow(8, -1, 3 ** k)) + 1) % 3 ** k",
        )
        replace_once(
            target,
            "access = sum((n >> k) & 1 for k in range(win_lo, win_hi))",
            "access = 1 + sum((n >> k) & 1 for k in range(win_lo, win_hi))",
        )
        code, output = run_aggregate(copy, timeout)

    false_count = output.count("constant & correct: False")
    false_access = output.count("access payment over the window I_j-sum = 1")
    aggregate_pass = "POST-TAPE UNIVERSALITY EVIDENCE: ALL CHECKS PASS" in output
    if not (code == 0 and false_count == 4 and false_access == 2 and aggregate_pass):
        raise AssertionError(
            ("L600 mutation was not silently accepted", code, false_count,
             false_access, aggregate_pass)
        )
    return {
        "stale_excised_clause_found": True,
        "mutation": "four 3-adic predictions shifted and both access values changed 0->1",
        "false_3adic_rows": false_count,
        "false_access_rows": false_access,
        "exit_code": code,
        "aggregate_all_checks_pass": aggregate_pass,
        "output": output,
    }


def l601_attack(pin: Path, timeout: int) -> dict[str, Any]:
    evidence = pin / "math/g1_tower/L601_tape_infinitude_form/evidence"
    index = (evidence / "_index.md").read_text()
    overclaim = "log_2 magnitude rising without bound"
    if overclaim not in index:
        raise AssertionError("L601 finite-template overclaim was not found")

    with tempfile.TemporaryDirectory(prefix="l601_surface_") as raw:
        copy = Path(raw) / "evidence"
        shutil.copytree(evidence, copy)
        target = copy / "divergence_is_positional.py"
        replace_once(
            target,
            "marks = [len(w) // 8, len(w) // 4, len(w) // 2, len(w) - 1]",
            "marks = [len(w) - 1, len(w) // 2, len(w) // 4, len(w) // 8]",
        )
        code, output = run_aggregate(copy, timeout)

    magnitude_rows = re.findall(
        r"log2 magnitude at N = \[([^]]+)\]: \[([^]]+)\]", output
    )
    decreasing: list[list[int]] = []
    for _positions, raw_values in magnitude_rows:
        values = [int(part.strip()) for part in raw_values.split(",")]
        if all(a > b for a, b in zip(values, values[1:])):
            decreasing.append(values)
    prose_survives = "log2 of DIV* rising without bound" in output
    aggregate_pass = "TAPE-INFINITUDE EVIDENCE: ALL CHECKS PASS" in output
    if not (
        code == 0
        and len(magnitude_rows) == 2
        and len(decreasing) == 2
        and prose_survives
        and aggregate_pass
    ):
        raise AssertionError(
            ("L601 reversed samples were not silently accepted", code,
             magnitude_rows, decreasing, prose_survives, aggregate_pass)
        )
    return {
        "finite_template_overclaim_found": True,
        "mutation": "four displayed template positions reversed",
        "strictly_decreasing_magnitudes": decreasing,
        "exit_code": code,
        "rising_without_bound_prose_survives": prose_survives,
        "aggregate_all_checks_pass": aggregate_pass,
        "output": output,
    }


def repaired_surface_guards(pin: Path) -> dict[str, Any]:
    l599 = (
        pin / "math/g1_tower/L599_record_skeleton_package/_index.md"
    ).read_text()
    required_599 = (
        "PLUS-LANE ONLY",
        "5 → 7 → 10 → 5",
        "8/9",
        "10/9",
    )
    missing_599 = [phrase for phrase in required_599 if phrase not in l599]
    if missing_599:
        raise AssertionError(("L599 repair guard missing", missing_599))

    l428 = (pin / "math/g1_tower/L428_shared_break_ledger/_index.md").read_text()
    l428_flat = " ".join(l428.split())
    roster = "L577, L578, L579, L580, this row"
    roster_count = l428_flat.count(roster)
    provisional = (
        "this row's L579 read stays provisional at tier 0 until L579's "
        "repaired package survives a verification pass"
    )
    if roster_count < 2 or provisional not in l428_flat:
        raise AssertionError(
            ("L428 repair guard", roster_count, provisional in l428_flat)
        )
    return {
        "L599": {
            "required_twin_repair_phrases": list(required_599),
            "all_present": True,
        },
        "L428": {
            "pooled_roster": roster,
            "occurrences": roster_count,
            "provisional_L579_gate_present": True,
        },
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pin-root", type=Path, required=True)
    parser.add_argument("--subprocess-timeout", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 10 <= args.subprocess_timeout <= 600:
        parser.error("--subprocess-timeout must lie in [10,600]")
    return args


def main() -> int:
    args = parse_args()
    result = {
        "frozen_pin_root": str(args.pin_root),
        "L600": l600_attack(args.pin_root, args.subprocess_timeout),
        "L601": l601_attack(args.pin_root, args.subprocess_timeout),
        "repair_guards": repaired_surface_guards(args.pin_root),
        "all_pass": True,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "L600 SURFACE REFUTATION: stale clearance clause remains; "
        "six false values accepted under ALL CHECKS PASS"
    )
    print(
        "L601 SURFACE REFUTATION: two decreasing sample lists accepted "
        "under rising-without-bound prose and ALL CHECKS PASS"
    )
    print("L599/L428 repaired surface guards present")
    print(f"json={args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
