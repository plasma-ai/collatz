#!/usr/bin/env python3
"""Mutation audit for the exit-determining ESSCOUNT evidence wrapper."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent


def stage_mutant(root: Path, name: str, old: str, new: str) -> Path:
    mutant = root / name
    if mutant.exists():
        shutil.rmtree(mutant)
    (mutant / "util").mkdir(parents=True)
    shutil.copy2(HERE / "util" / "verify_leg.py", mutant / "util" / "verify_leg.py")
    source = (HERE / "main.py").read_text()
    if source.count(old) != 1:
        raise RuntimeError(f"{name}: mutation target count is {source.count(old)}, not 1")
    (mutant / "main.py").write_text(source.replace(old, new))
    return mutant


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "output_dir", nargs="?", type=Path, default=HERE / "output" / "mutation_output"
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    specs = [
        (
            "rank_expectation",
            "== [3, 5, 7, 9]",
            "== [4, 5, 7, 9]",
            "symbolic ranks are 3,5,7,9",
        ),
        (
            "chain_count_expectation",
            '{"1": 5000, "2": 5000, "3": 5000, "4": 5000}',
            '{"1": 4999, "2": 5000, "3": 5000, "4": 5000}',
            "20,000 distinct real chains checked",
        ),
    ]
    records: list[dict[str, object]] = []
    for name, old, new, killed_check in specs:
        mutant = stage_mutant(args.output_dir, name, old, new)
        run_output = mutant / "output"
        completed = subprocess.run(
            [sys.executable, str(mutant / "main.py"), str(run_output)],
            text=True,
            capture_output=True,
            check=False,
        )
        (mutant / "console.log").write_text(completed.stdout + completed.stderr)
        payload = json.loads((run_output / "results.json").read_text())
        killed = (
            completed.returncode != 0
            and payload["result"] == "FAIL"
            and payload["checks"][killed_check] is False
        )
        records.append(
            {
                "name": name,
                "returncode": completed.returncode,
                "expected_failed_check": killed_check,
                "killed": killed,
            }
        )
        print(f"{'PASS' if killed else 'FAIL'} killed {name}")

    result = {
        "mutants": records,
        "all_mutants_killed": all(record["killed"] for record in records),
    }
    target = args.output_dir / "mutation_results.json"
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    reread = json.loads(target.read_text())
    return 0 if reread == result and result["all_mutants_killed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
