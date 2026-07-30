#!/usr/bin/env python3
"""Evidence for the repetition-length rigidity lead: runs all three legs.

Leg 1 (repetition_law.py): the law on 97k real repetitions, with a sharpness
control that must fire on every case.
Leg 2 (enemy_refutation.py): the equality enemy grammar's finite prefixes obey the
law, and the demand/supply crossover kills every fixed seed.
Leg 3 (sharpened.py): the inequality-free form (8^j | x+5 on '110' runs) and the
saturation observation.

Exits 0 only if all three legs pass.  stdlib only; exact int/Fraction.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEGS = ("repetition_law.py", "enemy_refutation.py", "sharpened.py")


def main() -> int:
    failures = []
    for leg in LEGS:
        print(f"=== {leg} ===", flush=True)
        proc = subprocess.run([sys.executable, "-u", str(HERE / leg)], text=True)
        if proc.returncode != 0:
            failures.append(leg)
    if failures:
        print("EVIDENCE FAIL:", ", ".join(failures))
        return 1
    print("EVIDENCE PASS: all three legs green")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
