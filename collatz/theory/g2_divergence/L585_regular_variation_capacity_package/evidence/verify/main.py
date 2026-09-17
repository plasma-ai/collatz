#!/usr/bin/env python3
"""Run the preserved independent lot-2 verification leg.

The verifier-authored checker is frozen from the independent fresh-context
verify steward that audited the lots pinned at ``000f274e``.  This
claim-specific driver is new plumbing only; it does not alter the checks.
"""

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
    parser.add_argument("--smt-timeout-ms", type=int, default=30_000)
    parser.add_argument("--dps", type=int, default=100)
    parser.add_argument("--resolvent-terms", type=int, default=40)
    args = parser.parse_args(argv)
    if not __debug__:
        print("frozen verifier leg refuses python -O", file=sys.stderr)
        return 2
    args.output_dir.mkdir(parents=True, exist_ok=True)
    command = [
        sys.executable,
        str(HERE / "lot2_independent.py"),
        "--smt-timeout-ms",
        str(args.smt_timeout_ms),
        "--dps",
        str(args.dps),
        "--resolvent-terms",
        str(args.resolvent_terms),
    ]
    completed = subprocess.run(command, capture_output=True, text=True)
    log = args.output_dir / "lot2_independent.log"
    log.write_text(completed.stdout + completed.stderr)
    sentinel = "LOT 2 STRUCTURALLY DISJOINT ASSERTIONS PASSED"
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
    print(f"preserved lot-2 verifier: {'PASS' if passed else 'FAIL'}")
    print(f"log: {log}")
    print(f"results: {result}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
