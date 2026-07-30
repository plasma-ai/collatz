#!/usr/bin/env python3
"""Aggregate L585's exact legs and the repaired N9 assertion leg.

The three source-lead utilities have been copied and hardened: every
proof-relevant check is an explicit runtime check rather than a Python
``assert`` statement.  The repaired resolvent leg likewise uses explicit
checks throughout, so all four legs remain active under ``python -O``.

The output destination is caller-controlled and defaults to ``output/`` beside
this script.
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
            "rv",
            [
                sys.executable,
                str(UTIL / "rv_check.py"),
                "--output",
                str(args.output_dir / "rv_results.json"),
            ],
            "all exact/interval assertions passed",
        ),
        (
            "sharpness",
            [
                sys.executable,
                str(UTIL / "sharpness_check.py"),
                *(["--quick"] if args.quick else []),
            ],
            "ALL EXACT ASSERTIONS PASSED",
        ),
        (
            "feasibility",
            [sys.executable, str(UTIL / "feasibility_check.py")],
            "ALL EXACT ASSERTIONS PASSED",
        ),
        (
            "resolvent_n9_repair",
            [
                sys.executable,
                str(UTIL / "resolvent_assertion.py"),
                "--terms",
                "20" if args.quick else "40",
                "--output",
                str(args.output_dir / "resolvent_results.json"),
            ],
            "RESOLVENT EXACT ASSERTIONS PASSED",
        ),
    ]

    def rel(path: object) -> str:
        # record paths relative to the evidence dir -- committed outputs must
        # not embed machine-local absolute paths (binding convention 8)
        try:
            return str(Path(str(path)).resolve().relative_to(HERE))
        except ValueError:
            return str(path)

    results: dict[str, dict[str, object]] = {}
    for name, command, sentinel in commands:
        completed = subprocess.run(command, capture_output=True, text=True)
        log_path = args.output_dir / f"{name}.log"
        log_path.write_text(completed.stdout + completed.stderr)
        passed = completed.returncode == 0 and sentinel in completed.stdout
        results[name] = {
            "command": [command[0].rsplit("/", 1)[-1]] + [rel(part) for part in command[1:]],
            "exit_code": completed.returncode,
            "sentinel": sentinel,
            "sentinel_seen": sentinel in completed.stdout,
            "passed": passed,
            "log": rel(log_path),
        }
        print(
            f"{name}: {'PASS' if passed else 'FAIL'} "
            f"(exit {completed.returncode}; log {rel(log_path)})"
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
    print(f"wrote {rel(summary)}")
    print("L585 ALL EVIDENCE LEGS PASSED" if all_passed else "L585 EVIDENCE FAILURE")
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
