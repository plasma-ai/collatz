#!/usr/bin/env python3
"""Re-run the exact (7,5) orbit compression into a chosen directory."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().with_name("exemplar_recheck"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    root = Path.cwd()
    source = root / (
        "collatz/research/spine_potential/no_nontrivial_t_cycles_l526/routes/"
        "conductor_discrepancy_orbit/evidence/orbit_probe"
    )
    committed = json.loads((source / "orbit_compression.json").read_text())
    expectation = {
        "cells": [{"j": 7, **committed["factored_census"]}]
    }
    expectation_path = args.output_dir / "expectation.json"
    expectation_path.write_text(json.dumps(expectation, indent=2) + "\n")

    output_path = args.output_dir / "orbit_compression.json"
    command = [
        sys.executable,
        str(source / "orbit_compression.py"),
        "--output",
        str(output_path),
        "--states-tsv",
        str(args.output_dir / "states.tsv"),
        "--triples-tsv",
        str(args.output_dir / "triples.tsv"),
        "--census-json",
        str(expectation_path),
        "--timeout-seconds",
        "1800",
    ]
    proc = subprocess.run(command, text=True, capture_output=True, check=False)
    (args.output_dir / "stdout.log").write_text(proc.stdout)
    (args.output_dir / "stderr.log").write_text(proc.stderr)

    generated = json.loads(output_path.read_text()) if output_path.exists() else {}
    state = generated.get("state_space", {})
    identity = generated.get("identity", {}).get("normalized_pin", {})
    census = generated.get("factored_census", {})
    checks = {
        "subprocess_returncode_zero": proc.returncode == 0,
        "generated_status_pass": generated.get("status") == "pass",
        "realized_triples_32444": state.get("realized_signed_state_triples") == 32444,
        "distinct_residues_31939": state.get("distinct_pins_from_state_triples") == 31939,
        "normalized_checks_32444": identity.get("state_triple_checks") == 32444,
        "actual_window_hits_zero": census.get("in_window_survivors") == 0,
    }
    status = "pass" if all(checks.values()) else "fail"
    report = {
        "status": status,
        "command": command,
        "checks": checks,
        "generated": {
            "realized_triples": state.get("realized_signed_state_triples"),
            "distinct_residues": state.get("distinct_pins_from_state_triples"),
            "normalized_checks": identity.get("state_triple_checks"),
            "actual_window_hits": census.get("in_window_survivors"),
        },
    }
    (args.output_dir / "driver_report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n"
    )
    print(f"checks={len(checks)} failures={sum(not x for x in checks.values())}")
    print(f"status={status}")
    return 0 if status == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
