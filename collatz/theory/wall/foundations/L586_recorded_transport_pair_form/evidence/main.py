#!/usr/bin/env python3
"""Aggregate L586's two exact finite legs.

Leg one enumerates both twins' cycle inventories and checks the pair-form
clauses on the cyclic locus; leg two checks the full-interface clauses (sign
purity, itinerary injectivity, component/tail-class equivalence, the mark
law) on the whole line.  Both legs use explicit runtime checks rather than
Python ``assert`` statements, so every check remains active under
``python -O``, and both are finite corroboration, not proofs of the
universal classification.

The output destination is caller-controlled and defaults to ``output/``
beside this script.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
UTIL = HERE / "util"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=HERE / "output",
    )
    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    commands: list[tuple[str, list[str], str]] = [
        (
            "cyclic_pair_form",
            [
                sys.executable,
                str(UTIL / "cyclic_probe.py"),
                "--bound",
                "20000" if args.quick else "100000",
                "--max-steps",
                "20000",
                "--word-depth",
                "12" if args.quick else "16",
                "--germ-samples",
                "100" if args.quick else "500",
                "--path-length",
                "40" if args.quick else "80",
                "--output-dir",
                str(args.output_dir / "cyclic_pair_form"),
            ],
            "L586 EXACT FINITE PROBE PASSED",
        ),
        (
            "full_interface",
            [
                sys.executable,
                str(UTIL / "full_interface_probe.py"),
                "--bound",
                "4000" if args.quick else "20000",
                "--depth",
                "10" if args.quick else "14",
                "--pair-bound",
                "60" if args.quick else "120",
                "--output-dir",
                str(args.output_dir / "full_interface"),
            ],
            "FULL-INTERFACE EXACT PROBE PASSED",
        ),
    ]

    results: dict[str, dict[str, object]] = {}
    for name, command, sentinel in commands:
        completed = subprocess.run(command, capture_output=True, text=True)
        log_path = args.output_dir / f"{name}.log"
        log_path.write_text(completed.stdout + completed.stderr)
        passed = completed.returncode == 0 and sentinel in completed.stdout
        results[name] = {
            "command": command,
            "exit_code": completed.returncode,
            "sentinel": sentinel,
            "sentinel_seen": sentinel in completed.stdout,
            "passed": passed,
            "log": str(log_path),
        }
        print(
            f"{name}: {'PASS' if passed else 'FAIL'} "
            f"(exit {completed.returncode}; log {log_path})"
        )

    all_passed = all(bool(result["passed"]) for result in results.values())
    summary = args.output_dir / "results.json"
    summary.write_text(
        json.dumps(
            {
                "mode": "quick" if args.quick else "full",
                "optimized_mode_safe": True,
                "suites": results,
                "all_passed": all_passed,
            },
            indent=2,
        )
        + "\n"
    )
    print(f"wrote {summary}")
    print("L586 ALL EVIDENCE LEGS PASSED" if all_passed else "L586 EVIDENCE FAILURE")
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
