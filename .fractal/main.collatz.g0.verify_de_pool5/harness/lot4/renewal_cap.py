#!/usr/bin/env python3
"""Exhibit silent CF-cap truncation in the cited Theorem-R checker."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


DOOR = Path(
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse"
)


def replace_once(text: str, old: str, new: str) -> str:
    count = text.count(old)
    if count != 1:
        raise AssertionError(
            f"expected one mutation carrier, found {count}: {old!r}"
        )
    return text.replace(old, new)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument("--control", choices=("repair_length_gate",))
    args = parser.parse_args()
    root = Path(args.frozen_root).resolve()
    source_path = root / DOOR / "evidence/depth_free/renewal_reach.py"
    source = source_path.read_text()
    source = replace_once(
        source,
        "    cf, (lo, hi) = certified_cf(NT)",
        "    cf, (lo, hi) = certified_cf(NT, series_terms=75)",
    )
    if args.control == "repair_length_gate":
        source = replace_once(
            source,
            '    rep["certified_digits_returned"] = len(cf)',
            '    rep["certified_digits_returned"] = len(cf)\n'
            "    if len(cf) != NT:\n"
            '        failures.append(f"certified only {len(cf)}/{NT} digits")',
        )

    scratch = root.parent / "lot4_renewal_cap"
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True)
    mutant = scratch / "renewal_low_precision.py"
    mutant.write_text(source)
    try:
        result = subprocess.run(
            [sys.executable, str(mutant)],
            cwd=scratch,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=120,
            check=False,
        )
        print(f"low-precision renewal checker return code={result.returncode}")
        try:
            payload = json.loads(result.stdout)
        except json.JSONDecodeError:
            print("non-JSON checker output:")
            print(result.stdout[-4_000:])
            return 1
        reached = {
            row["r"]: (row["R_reach_from_W2"], row["R_reach_from_G"])
            for row in payload.get("reach_comparison", [])
            if row["r"] in (8, 13, 19, 23, 30, 35)
        }
        print(
            "precision fields: "
            f"certified_digits={payload.get('certified_digits_returned')}, "
            f"levels_tested={payload.get('levels_tested')}, "
            f"status={payload.get('status')}, "
            f"failures={payload.get('failures')}, "
            f"commissioned_rows={reached}"
        )
    finally:
        shutil.rmtree(scratch)

    truncated = (
        payload.get("certified_digits_returned") == 74
        and payload.get("levels_tested") == 64
        and set(reached) == {8, 13, 19, 23, 30, 35}
    )
    if args.control == "repair_length_gate":
        repaired = (
            truncated
            and result.returncode != 0
            and payload.get("status") == "fail"
            and payload.get("failures")
        )
        if repaired:
            print(
                "CONTROL: requiring all 120 requested digits rejects the "
                "truncated Theorem-R run."
            )
            return 1
        print("CONTROL FAILURE: renewal length gate did not reject.")
        return 0

    finding = (
        truncated
        and result.returncode == 0
        and payload.get("status") == "pass"
        and payload.get("failures") == []
    )
    if finding:
        print(
            "RENEWAL-CAP FINDING: the checker requested 120 digits but "
            "silently accepted 74 at the series cap, reduced its sweep to "
            "64 levels, and returned zero."
        )
        return 0
    print("RENEWAL-CAP FINDING ABSENT")
    return 1


if __name__ == "__main__":
    sys.exit(main())
