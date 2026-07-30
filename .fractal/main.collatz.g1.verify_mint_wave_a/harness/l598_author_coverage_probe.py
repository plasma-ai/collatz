#!/usr/bin/env python3
"""Mutation probe for an unwatched exact-E clause in pinned L598 evidence.

The pinned NBT-Q control prints four exact E iterates, but its failure list
checks only that they are strictly increasing.  This probe changes E(444) by
one in a temporary copy.  It goes RED if the mutated author control still
prints GREEN with the false fourth iterate.  No judged bytes are modified.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile


NEEDLE = "    target = 1 << (10 * D)\n"
REPLACEMENT = (
    "    if D == 444:\n"
    "        return 6_627_434_400\n"
    "    target = 1 << (10 * D)\n"
)


def parse_first_json(text: str) -> dict:
    start = text.find("{")
    if start < 0:
        raise ValueError("mutated author output contains no JSON")
    payload, _ = json.JSONDecoder().raw_decode(text[start:])
    if not isinstance(payload, dict):
        raise ValueError("author payload is not an object")
    return payload


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--author-file", type=Path, required=True)
    parser.add_argument("--seed-max", type=int, default=100_000)
    args = parser.parse_args()
    source = args.author_file.read_text()
    if source.count(NEEDLE) != 1:
        raise RuntimeError("expected exact_E target line exactly once")

    with tempfile.TemporaryDirectory(prefix="l598_coverage_probe_") as tmp:
        mutated = Path(tmp) / "nbtq_control_wrong_e4.py"
        mutated.write_text(source.replace(NEEDLE, REPLACEMENT))
        proc = subprocess.run(
            [
                sys.executable,
                str(mutated),
                "--m-max",
                "2000",
                "--g-max",
                "64",
                "--d-max",
                "400",
                "--seed-max",
                str(args.seed_max),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        payload = parse_first_json(proc.stdout)

    wrong_value = payload.get("Q2_E4_99") == 6_627_434_400
    author_green = (
        proc.returncode == 0
        and payload.get("failure_count") == 0
        and "NBTQ CONTROL RESULT GREEN" in proc.stdout
    )
    defect = wrong_value and author_green
    print("L598 PINNED AUTHOR COVERAGE PROBE")
    print("mutation=E(444) := 6,627,434,400")
    print(
        f"reported_E4={payload.get('Q2_E4_99')} "
        f"failure_count={payload.get('failure_count')} "
        f"author_exit={proc.returncode} author_green={author_green}"
    )
    if defect:
        print(
            "FAIL the exact E^4(99) statement can be false while the control stays GREEN"
        )
    print("failure_count=" + ("1" if defect else "0"))
    print("L598 AUTHOR COVERAGE PROBE RESULT " + ("RED" if defect else "GREEN"))
    return 1 if defect else 0


if __name__ == "__main__":
    raise SystemExit(main())
