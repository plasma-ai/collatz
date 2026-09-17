#!/usr/bin/env python3
"""Run the preserved independent subject-1 integer-orbit verification leg."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir", type=Path, default=HERE / "output"
    )
    parser.add_argument("--bound", type=int, default=1_000_000)
    parser.add_argument("--max-steps", type=int, default=20_000)
    parser.add_argument("--germ-samples", type=int, default=2_000)
    parser.add_argument("--path-length", type=int, default=100)
    args = parser.parse_args(argv)
    if not __debug__:
        print("frozen verifier leg refuses python -O", file=sys.stderr)
        return 2
    args.output_dir.mkdir(parents=True, exist_ok=True)
    command = [
        sys.executable,
        str(HERE / "integer_orbits_independent.py"),
        "--bound",
        str(args.bound),
        "--max-steps",
        str(args.max_steps),
        "--germ-samples",
        str(args.germ_samples),
        "--path-length",
        str(args.path_length),
    ]
    completed = subprocess.run(command, capture_output=True, text=True)
    log = args.output_dir / "integer_orbits_independent.log"
    log.write_text(completed.stdout + completed.stderr)
    sentinel = "SUBJECT 1 INDEPENDENT INTEGER-SIDE ASSERTIONS PASSED"
    passed = completed.returncode == 0 and sentinel in completed.stdout
    result = args.output_dir / "results.json"
    result.write_text(
        json.dumps(
            {
                "command": command,
                "exit_code": completed.returncode,
                "sentinel_seen": sentinel in completed.stdout,
                "passed": passed,
            },
            indent=2,
        )
        + "\n"
    )
    print(f"preserved subject-1 verifier: {'PASS' if passed else 'FAIL'}")
    print(f"log: {log}")
    print(f"results: {result}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
