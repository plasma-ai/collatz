#!/usr/bin/env python3
"""Evidence for the repetition-length rigidity lead: runs four legs.

Leg 1 (repetition_law.py): the law on 97k real repetitions, with a sharpness
control that must fire on every case.
Leg 2 (enemy_refutation.py): the equality enemy grammar's finite prefixes obey the
law, and the demand/supply crossover kills every fixed seed.
Leg 3 (sharpened.py): the inequality-free form (8^j | x+5 on '110' runs) and the
    saturation observation.
Leg 4 (repair_controls.py): the gap-sum counterexample, actual census horizon,
    and exact geometric-series certificate.

Exits 0 only if all four legs pass.  The optional output directory defaults
beside this script and receives one log per leg.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEGS = ("repetition_law.py", "enemy_refutation.py", "sharpened.py",
        "repair_controls.py")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path,
                        default=HERE / "evidence_output")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    failures = []
    for leg in LEGS:
        print(f"=== {leg} ===", flush=True)
        cmd = [sys.executable, "-u", str(HERE / leg)]
        if leg == "repair_controls.py":
            cmd.append(str(args.output_dir / "repair_controls"))
        proc = subprocess.run(cmd, text=True, capture_output=True)
        text = proc.stdout + proc.stderr
        (args.output_dir / f"{Path(leg).stem}.log").write_text(text)
        print(text, end="")
        if proc.returncode != 0:
            failures.append(leg)
    if failures:
        print("EVIDENCE FAIL:", ", ".join(failures))
        return 1
    print(f"EVIDENCE PASS: all four legs passed; logs={args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
