#!/usr/bin/env python3
"""Evidence for the signed_schreier_geometry lead: two probe legs.

Leg 1 (util/schreier_probe.py): class-transposition sanity, the
complete residue-class replay of Kohl's Proposition 2.1/2.2
identities, the orbit/component correspondence identities, the
Schreier-ball and descent profiles for G_T and G_5, and the negative
BFS control; writes output/results.json.

Leg 2 (util/descent_probe.py): the orbit-count corollary on Z (at
least five G_T-orbits) and the descent-depth comparison against the
stopping time (the proved bound d(n) <= 3 sigma_T(s(n)) + 1, the
measured envelope, and the hard-seed census).

Deterministic, standard library only, no network. Expected runtime:
about one to three minutes total. Exit 0 iff both legs exit 0 (every
exact check passes; BFS legs are evidence only within their stated
radii).
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEGS = ["schreier_probe.py", "descent_probe.py"]


def main() -> int:
    for leg in LEGS:
        script = HERE / "util" / leg
        print(f"== running {leg} ==", flush=True)
        rc = subprocess.run([sys.executable, str(script)]).returncode
        if rc != 0:
            print(f"LEG FAILED ({leg}): exit {rc}", flush=True)
            return rc
    print("== both legs green ==", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
