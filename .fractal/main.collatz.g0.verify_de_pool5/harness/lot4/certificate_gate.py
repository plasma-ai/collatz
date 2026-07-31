#!/usr/bin/env python3
"""Behaviorally exhibit the DE(b) checker's non-gated central result."""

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
    parser.add_argument("--control", choices=("repair_gate",))
    args = parser.parse_args()
    root = Path(args.frozen_root).resolve()
    source_path = root / DOOR / "evidence/depth_free/de_b_certificate.py"
    source = source_path.read_text()
    source = replace_once(
        source,
        "            if w and g:\n"
        "                cert.append(r)",
        "            if False and w and g:\n"
        "                cert.append(r)",
    )
    if args.control == "repair_gate":
        source = replace_once(
            source,
            '    rep["status"] = "pass" if not failures else "fail"',
            "    if bad_levels or undecided:\n"
            "        failures.append(\n"
            '            f"central DE(b) certificate failed: "\n'
            '            f"missing={bad_levels[:5]}, undecided={undecided[:5]}"\n'
            "        )\n"
            '    rep["status"] = "pass" if not failures else "fail"',
        )

    scratch = root.parent / "lot4_certificate_gate"
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True)
    mutant = scratch / "de_b_certificates_erased.py"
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
        print(f"mutated checker return code={result.returncode}")
        try:
            payload = json.loads(result.stdout)
        except json.JSONDecodeError:
            print("non-JSON checker output:")
            print(result.stdout[-4_000:])
            return 1
        print(
            "central fields: "
            f"levels_with_a_certifying_depth="
            f"{payload.get('levels_with_a_certifying_depth')}, "
            f"NONE_count={len(payload.get('levels_with_NONE', []))}, "
            f"all_levels_certified={payload.get('all_levels_certified')}, "
            f"uncovered_levels_all_certified="
            f"{payload.get('uncovered_levels_all_certified')}, "
            f"status={payload.get('status')}, "
            f"failures={payload.get('failures')}"
        )
    finally:
        shutil.rmtree(scratch)

    erased = (
        payload.get("levels_with_a_certifying_depth") == 0
        and len(payload.get("levels_with_NONE", [])) == 110
        and payload.get("all_levels_certified") is False
        and payload.get("uncovered_levels_all_certified") is False
    )
    if args.control == "repair_gate":
        repaired = (
            erased
            and result.returncode != 0
            and payload.get("status") == "fail"
            and payload.get("failures")
        )
        if repaired:
            print(
                "CONTROL: adding the missing central gate rejects the "
                "all-certificates-erased mutation."
            )
            return 1
        print("CONTROL FAILURE: repaired gate did not reject the mutation.")
        return 0

    finding = (
        erased
        and result.returncode == 0
        and payload.get("status") == "pass"
        and payload.get("failures") == []
    )
    if finding:
        print(
            "CERTIFICATE-GATE FINDING: all 110 certificates were erased, "
            "yet the target checker still returned zero and printed pass."
        )
        return 0
    print("CERTIFICATE-GATE FINDING ABSENT")
    return 1


if __name__ == "__main__":
    sys.exit(main())
