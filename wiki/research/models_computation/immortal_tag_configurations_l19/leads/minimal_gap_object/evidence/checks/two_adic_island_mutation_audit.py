#!/usr/bin/env python3
"""Fault-twin audit for the two-adic island probe.

Usage: two_adic_island_mutation_audit.py [output_dir]
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output" / "mutations"
    out.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        [sys.executable, str(here / "two_adic_island_probe.py"),
         "--output-dir", str(out / "fault"), "--inject-fault"],
        text=True, capture_output=True, check=False)
    text = proc.stdout + proc.stderr
    (out / "console.log").write_text(text)
    killed = proc.returncode != 0 and "FAIL: 1024 exact witnesses" in text
    report = {"returncode": proc.returncode, "fault_killed": killed}
    (out / "two_adic_island_mutation_audit.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"[{'PASS' if killed else 'FAIL'}] decrement-erasure fault twin: "
          f"rc={proc.returncode}")
    print("RESULT " + ("PASS" if killed else "FAIL"))
    return 0 if killed else 1


if __name__ == "__main__":
    raise SystemExit(main())
