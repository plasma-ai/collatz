#!/usr/bin/env python3
"""Plant content mutations in renderings_main.py and require each to fail closed.

The optional positional argument is the JSON output path.  The mutated copies
and their generated outputs live in a temporary directory and are removed on
exit; the original evidence script is read-only.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path


MUTATIONS = (
    (
        "exceptional_fiber",
        "EXPECTED_DOUBLE_FIBER = (0, 1)",
        "EXPECTED_DOUBLE_FIBER = (0, 2)",
    ),
    (
        "anchor_conductor",
        "EXPECTED_ANCHOR_CONDUCTOR = 11",
        "EXPECTED_ANCHOR_CONDUCTOR = 13",
    ),
    (
        "seed1_period",
        "EXPECTED_SEED1_PERIOD = (1, 0)",
        "EXPECTED_SEED1_PERIOD = (1, 1)",
    ),
    (
        "ghost_itinerary",
        "EXPECTED_GHOST_PREFIX = (1,)",
        "EXPECTED_GHOST_PREFIX = (0,)",
    ),
    (
        "twin_negation",
        "TWIN_NEGATION_FACTOR = -1",
        "TWIN_NEGATION_FACTOR = 1",
    ),
    (
        "witness_tail",
        "WITNESS_TAIL_BIT = 1",
        "WITNESS_TAIL_BIT = 0",
    ),
    (
        "spine_reading_source",
        "spine_r = keyhole_residue(seed, A, K)",
        "spine_r = keyhole_residue(seed + 2, A, K)",
    ),
    (
        "witness_reading_source",
        "readings_v = rational_readings_through(rational_seed, A)",
        "readings_v = rational_readings_through(rational_seed + 2, A)",
    ),
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("output") / "renderings_mutations.json",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source_path = Path(__file__).with_name("renderings_main.py")
    source = source_path.read_text()
    rows = []
    all_fired = True
    with tempfile.TemporaryDirectory(prefix="keyhole-render-mutations-") as td:
        root = Path(td)
        for name, old, new in MUTATIONS:
            count = source.count(old)
            if count != 1:
                row = {
                    "name": name,
                    "fired": False,
                    "reason": f"mutation token count {count}, expected 1",
                }
                rows.append(row)
                all_fired = False
                print("FAIL", name, row["reason"])
                continue
            mutated = source.replace(old, new, 1)
            script = root / f"{name}.py"
            output = root / f"{name}.json"
            script.write_text(mutated)
            proc = subprocess.run(
                [sys.executable, str(script), str(output)],
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                check=False,
            )
            named_failure = any(line.startswith("FAIL ") for line in proc.stdout.splitlines())
            fired = proc.returncode != 0 and named_failure
            row = {
                "name": name,
                "fired": fired,
                "returncode": proc.returncode,
                "named_failure": named_failure,
                "last_output_lines": proc.stdout.splitlines()[-8:],
            }
            rows.append(row)
            all_fired &= fired
            print(("PASS" if fired else "FAIL"), name, json.dumps(row))

    result = {
        "source": str(source_path),
        "mutations": rows,
        "all_fired": all_fired,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(("PASS" if all_fired else "FAIL"), "renderings mutation audit")
    print("WROTE", args.output)
    return 0 if all_fired else 1


if __name__ == "__main__":
    raise SystemExit(main())
