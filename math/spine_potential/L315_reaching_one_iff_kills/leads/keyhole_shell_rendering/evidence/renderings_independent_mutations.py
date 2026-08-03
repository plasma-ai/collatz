#!/usr/bin/env python3
"""Require renderings_independent.py to fail closed under content mutations."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path


MUTATIONS = (
    (
        "positioned_numerator",
        "numerator = (conductor * (seed % modulus)) % modulus",
        "numerator = ((conductor + 2) * (seed % modulus)) % modulus",
    ),
    (
        "cylinder_sign",
        "return (-C * pow(3**O, -1, modulus)) % modulus",
        "return (C * pow(3**O, -1, modulus)) % modulus",
    ),
    (
        "eventual_tail_fixed_point",
        "return Fraction(-(2 ** len(prefix) + C), 3**O)",
        "return Fraction(2 ** len(prefix) + C, 3**O)",
    ),
    (
        "lift_loss_conductor",
        "D = 5",
        "D = 7",
    ),
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("output")
        / "renderings_independent_mutations.json",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source_path = Path(__file__).with_name("renderings_independent.py")
    source = source_path.read_text()
    rows = []
    all_fired = True
    with tempfile.TemporaryDirectory(prefix="keyhole-independent-mutations-") as td:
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
            script = root / f"{name}.py"
            output = root / f"{name}.json"
            script.write_text(source.replace(old, new, 1))
            proc = subprocess.run(
                [sys.executable, str(script), str(output)],
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                check=False,
            )
            named_failure = any(
                line.startswith("FAIL ") for line in proc.stdout.splitlines()
            )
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
    print(("PASS" if all_fired else "FAIL"), "renderings independent mutation audit")
    print("WROTE", args.output)
    return 0 if all_fired else 1


if __name__ == "__main__":
    raise SystemExit(main())
