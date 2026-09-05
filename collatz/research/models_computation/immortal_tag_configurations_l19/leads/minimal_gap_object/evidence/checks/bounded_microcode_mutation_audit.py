#!/usr/bin/env python3
"""Fault-twin audit for the bounded-microcode evidence legs.

Usage: bounded_microcode_mutation_audit.py [output_dir]
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "output" / "mutations"
    out.mkdir(parents=True, exist_ok=True)
    rows: dict[str, object] = {}
    ok_all = True
    for script in ("microcode_masking_probe.py", "radical_fence_probe.py"):
        cell = out / script.removesuffix(".py")
        proc = subprocess.run(
            [sys.executable, str(HERE / script), "--output-dir", str(cell),
             "--inject-fault"],
            text=True, capture_output=True, check=False)
        text = proc.stdout + proc.stderr
        (out / f"{script}.log").write_text(text)
        killed = proc.returncode != 0 and "FAIL:" in text
        rows[script] = {"returncode": proc.returncode, "killed": killed}
        ok_all &= killed
        print(f"[{'PASS' if killed else 'FAIL'}] fault twin {script}: "
              f"rc={proc.returncode}")
    report = {"fault_twins": rows, "all_killed": ok_all}
    target = out / "bounded_microcode_mutation_audit.json"
    target.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print("RESULT " + ("PASS" if ok_all else "FAIL"))
    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main())
