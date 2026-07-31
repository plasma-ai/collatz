#!/usr/bin/env python3
"""Exhibit silent certified-CF truncation under the checker's fixed cap."""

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
    source_path = root / DOOR / "evidence/depth_free/de_b_certificate.py"
    source = source_path.read_text()
    source = replace_once(
        source,
        "    cf = certified_cf(120)",
        "    cf = certified_cf(120, series_terms=10)",
    )
    if args.control == "repair_length_gate":
        source = replace_once(
            source,
            '    rep["certified_digits"] = len(cf)',
            '    rep["certified_digits"] = len(cf)\n'
            "    if len(cf) != 120:\n"
            '        failures.append(f"certified only {len(cf)}/120 digits")',
        )

    scratch = root.parent / "lot4_certified_cap"
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True)
    mutant = scratch / "de_b_low_precision.py"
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
        print(f"low-precision checker return code={result.returncode}")
        try:
            payload = json.loads(result.stdout)
        except json.JSONDecodeError:
            print("non-JSON checker output:")
            print(result.stdout[-4_000:])
            return 1
        print(
            "precision fields: "
            f"certified_digits={payload.get('certified_digits')}, "
            f"j_range={payload.get('j_range')}, "
            f"levels_tested={payload.get('levels_tested')}, "
            f"status={payload.get('status')}, "
            f"failures={payload.get('failures')}"
        )
    finally:
        shutil.rmtree(scratch)

    truncated = (
        payload.get("certified_digits") == 12
        and payload.get("j_range") == [8, 9]
        and payload.get("levels_tested") == 2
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
                "CONTROL: requiring 120 digits rejects the cap-truncated "
                "certificate."
            )
            return 1
        print("CONTROL FAILURE: length gate did not reject truncation.")
        return 0

    finding = (
        truncated
        and result.returncode == 0
        and payload.get("status") == "pass"
        and payload.get("failures") == []
    )
    if finding:
        print(
            "CERTIFIED-CAP FINDING: the bracket routine returned only "
            "12/120 digits at its cap and the driver silently certified "
            "only levels 8..9 while still returning zero."
        )
        return 0
    print("CERTIFIED-CAP FINDING ABSENT")
    return 1


if __name__ == "__main__":
    sys.exit(main())
