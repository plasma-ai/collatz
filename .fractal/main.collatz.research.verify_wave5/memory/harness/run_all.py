#!/usr/bin/env python3
"""Run all four preserved disjoint verification legs."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


EXPECTED = {
    "a": "PASS_WITH_REFUTATION_FINDINGS",
    "b": "PASS",
    "c": "PASS",
    "d": "REFUTATION_FOUND",
}


def result_word(lot: str, data: dict[str, object]) -> str:
    if lot in {"a", "b"}:
        return str(data["result"])
    return str(data["verdict"])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-root", type=Path, required=True)
    parser.add_argument("--results-dir", type=Path, required=True)
    args = parser.parse_args()

    here = Path(__file__).resolve().parent
    args.results_dir.mkdir(parents=True, exist_ok=True)
    failures: list[str] = []
    for lot in ("a", "b", "c", "d"):
        output = args.results_dir / f"lot_{lot}.json"
        command = [
            sys.executable,
            str(here / f"lot_{lot}_disjoint.py"),
            "--artifact-root",
            str(args.artifact_root.resolve()),
            "--output",
            str(output.resolve()),
        ]
        run = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            timeout=600,
        )
        print(f"LOT {lot.upper()} return={run.returncode}")
        print(run.stdout, end="")
        if run.stderr:
            print(run.stderr, file=sys.stderr, end="")
        if run.returncode:
            failures.append(f"lot {lot}: return {run.returncode}")
            continue
        data = json.loads(output.read_text())
        actual = result_word(lot, data)
        if actual != EXPECTED[lot]:
            failures.append(
                f"lot {lot}: result {actual!r}, expected {EXPECTED[lot]!r}"
            )

    if failures:
        for failure in failures:
            print(f"FAIL {failure}")
        print("WAVE5_DISJOINT_HARNESS_FAIL")
        return 1
    print("WAVE5_DISJOINT_HARNESS_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
