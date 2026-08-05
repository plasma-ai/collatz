"""Evidence battery for L643 (the margin-event gate theorem G1-G4).

One leg; failure exits nonzero. Standard library only, exact integer
arithmetic throughout.

  1. governance_check.py --bits 14 --m-max 5001 --k-steps 300 -- at every
     first mismatch over unit heads < 2^14, both bump levels: the z-orbit
     retrace, G1 at every k <= j, G2's valuation/deviation equalities to
     the gate with the mod-9 steering law, G3's signs and k* < j, G4's
     Q_{k*+1} >= t and the boundary layer j <= k*+1+d (+e0 for even
     heads); plus the pure-orbit box (identity + sign for every odd unit
     |m| <= 5001 to depth 300). ~30 s. A larger run reproduces at
     --bits 16 --m-max 20001 --k-steps 400.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

LEGS = [
    [sys.executable, str(HERE / "governance_check.py"), "--bits", "14",
     "--m-max", "5001", "--k-steps", "300",
     "--output", "output/governance.json"],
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
    print("all L643 legs passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
