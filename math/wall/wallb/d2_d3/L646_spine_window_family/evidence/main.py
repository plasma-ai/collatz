"""Evidence battery for L646 (the event spine, window law, and family).

Two legs, run in order; any failure exits nonzero. Standard library only,
exact integer/Fraction arithmetic throughout.

  1. spine_inventory.py -- S1-S4 spine structure for t <= 120, the complete
     event-state box (t <= 120 at -11 <= m < 0, t <= 60 at 0 < m <= 7,
     depth t+60) with the window law asserted on every event, the in-window
     census (= the family exactly; zero in-window l=1; zero both-l heads),
     the events of record, the twin scoping table. ~15 s.
  2. family_firing.py -- the closed firing lemma asserted member by member
     for all 100 family members t <= 400 (closed form, contraction, firing,
     base word). ~30 s.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

LEGS = [
    [sys.executable, str(HERE / "spine_inventory.py"),
     "--t-max", "120", "--m-neg-max", "11", "--t-pos-max", "60",
     "--m-pos-max", "7", "--depth-extra", "60", "--structure-t-max", "120",
     "--family-t-max", "120", "--output", "output/spine_inventory.json"],
    [sys.executable, str(HERE / "family_firing.py"), "--t-max", "400"],
]


def main():
    (HERE / "output").mkdir(exist_ok=True)
    for cmd in LEGS:
        name = Path(cmd[1]).name
        print(f"== {name}")
        if subprocess.run(cmd, cwd=str(HERE)).returncode != 0:
            print(f"[FAIL] {name}")
            return 1
        print(f"[PASS] {name}")
    print("all L646 legs passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
