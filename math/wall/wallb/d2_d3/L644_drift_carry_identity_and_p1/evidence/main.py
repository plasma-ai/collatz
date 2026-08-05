"""Evidence battery for L644 (drift/carry defect identity, P1/C1, corridor,
addenda).

Six legs, run in order; any failure exits nonzero. Standard library only,
exact int/Fraction arithmetic throughout.

  1. p1_lemma.py --bits 14    -- the identity (I) asserted term by term at
     every first mismatch, eta >= zeta/2 on every e >= 1 trace (all with
     m < 0), P1 and C1 at every positive-margin event. ~25 s.
  2. independent_l1.py --bits 18 -- the closed identity, the bit-length
     ledger, the window law and the carry cap asserted at all 630 plus and
     589 twin first mismatches; margin-class census (the finite offset
     floors d >= 4 plus / d >= 3 twin). ~60 s.
  3. offset_is_logratio.py --bits 13 -- addendum (L)'s identity at every
     event; the (3^(j+1)+r)/2^dd locus probe (|r| <= 600, j <= 60), zero
     hits at d <= 2. ~15 s.
  4. val1_rigidity.py 40000 18 -- addendum (V) both directions plus
     sharpness on every odd |m| <= 40000. ~5 s.
  5. twin_family.py --kmax 25 --bits 16 -- the twin d = 3 family
     (9^(k+2)-1)/8 fires as stated at every member (the offset floor is
     not sign-generic), plus the plus-sign low-offset census. ~20 s.
  6. corridor_hunt.py -- 3-adic perturbations of family members far past
     the exhaustive domain: reported minima only, no floor asserted. ~5 s.

Addendum (B) has no separate leg: it is a two-line pigeonhole whose budget
identity sum(v_k - 1) = S_j is asserted at every event by L643's evidence.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

LEGS = [
    [sys.executable, str(HERE / "p1_lemma.py"), "--bits", "14",
     "--output", "output/p1_lemma.json"],
    [sys.executable, str(HERE / "independent_l1.py"), "--bits", "18",
     "--output", "output/independent_l1.json"],
    [sys.executable, str(HERE / "offset_is_logratio.py"), "--bits", "13",
     "--jmax", "60", "--R", "600", "--output", "output/offset_is_logratio.json"],
    [sys.executable, str(HERE / "val1_rigidity.py"), "40000", "18"],
    [sys.executable, str(HERE / "twin_family.py"), "--kmax", "25",
     "--bits", "16", "--output", "output/twin_family.json"],
    [sys.executable, str(HERE / "corridor_hunt.py"),
     "--output", "output/corridor_hunt.json"],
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
    print("all L644 legs passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
