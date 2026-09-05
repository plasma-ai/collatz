"""Evidence battery for the mechanical_pad_z_exposure lead.

Four legs, run in order; any failure exits nonzero. Pinned invocations
(the arguments below are load-bearing -- defaults differ):

  1. band_rigidity_check.py --length 1200 --intercepts 30   (4/4)
  2. mingap_ceiling_check.py                                 (no violation)
  3. wall_squeeze_probe.py --slow-stages 4                   (5/5)
  4. z_bisections.py  (imports z_extension; the exact ceilings, 5/5)

Standard library only; exact integer arithmetic in every leg.
Leg 4 recomputes the mechanical word to length 53000 and the full
phase-defect curves at the plateau edges -- minutes-scale, the heavy leg.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

LEGS = [
    [sys.executable, str(HERE / "band_rigidity_check.py"),
     "--length", "1200", "--intercepts", "30"],
    [sys.executable, str(HERE / "mingap_ceiling_check.py")],
    [sys.executable, str(HERE / "wall_squeeze_probe.py"),
     "--slow-stages", "4"],
    [sys.executable, str(HERE / "z_bisections.py")],
]


def main():
    for cmd in LEGS:
        name = Path(cmd[1]).name
        print(f"== {name} {' '.join(cmd[2:])}")
        result = subprocess.run(cmd, cwd=str(HERE))
        if result.returncode != 0:
            print(f"[FAIL] {name} exited {result.returncode}")
            return 1
        print(f"[PASS] {name}")
    print("all mechanical_pad_z_exposure legs passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
