#!/usr/bin/env python3
"""Require every T16 mutation to break its named predicate."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from deposit_ledger_probe import MUTATIONS


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", type=Path,
                    default=Path(__file__).with_name("mutation_outputs"))
    ap.add_argument("--run-stamp", default="unstamped")
    args = ap.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    driver = Path(__file__).with_name("deposit_ledger_probe.py")
    rows = []
    for mutation in MUTATIONS:
        proc = subprocess.run(
            [sys.executable, str(driver), "--mutation", mutation,
             "--output", str(args.output_dir / f"{mutation}.json"),
             "--run-stamp", args.run_stamp],
            text=True, capture_output=True,
        )
        (args.output_dir / f"{mutation}.log").write_text(proc.stdout + proc.stderr)
        if proc.returncode == 0:
            raise AssertionError(f"mutation survived: {mutation}")
        rows.append({"mutation": mutation, "returncode": proc.returncode,
                     "fired": True,
                     "last_line": (proc.stdout + proc.stderr).strip().splitlines()[-1]})
    report = {"status": "PASS", "run_stamp": args.run_stamp,
              "fired": len(rows), "expected": len(MUTATIONS),
              "rows": rows}
    (args.output_dir / "summary.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n"
    )
    print(f"[{args.run_stamp}] T16 MUTATION BATTERY PASS: "
          f"{len(rows)}/{len(MUTATIONS)} fired")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
