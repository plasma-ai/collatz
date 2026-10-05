"""Evidence driver for the tif_demand_law_reduction lead.

Runs the three independent legs of the cylinder-equivalence and
L614-obstruction package, each exact-integer, and fails if any leg fails:

1. trajectory_checks -- the primary driver: unique parity-cylinder lift at
   every hop of three word families (L614 saturation, AP ramp w_{1,2,1},
   near-critical greedy) to 4,096 hops, the closed cylinder formula
   R_N = [-C_N 3^{-O_N}]_{2^N}, the affine iterate identity, both signs of
   the affine-square bridge, the two-zero factor families at
   K = 261/300/512, and the R_512 finite witness -- with seven firing
   mutation classes.
2. independent_audit -- no lift or carry recurrence: evaluates the 2-adic
   series directly, replays T raw from the resulting residue, tests the
   all-even/all-odd/boundary words, and cross-reads leg 1's report.
3. direct_t_replay_check -- written from the corpus pages' own word rules;
   finds every representative by running T and reading parities, and pins
   leg 1's generators letter-for-letter.

Expected runtime ~40 s. Exit 0 = all legs green.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
UTIL = HERE / "util"
OUT = HERE / "output"


def run(name: str, cmd: list[str]) -> None:
    print(f"== {name} ==", flush=True)
    proc = subprocess.run(cmd, cwd=HERE, text=True, capture_output=True)
    sys.stdout.write(proc.stdout)
    sys.stderr.write(proc.stderr)
    if proc.returncode != 0:
        print(f"LEG FAILED: {name} (exit {proc.returncode})")
        raise SystemExit(1)


def main() -> int:
    OUT.mkdir(exist_ok=True)
    py = sys.executable
    run(
        "trajectory_checks",
        [py, str(UTIL / "trajectory_checks.py"), str(OUT), "--length", "4096"],
    )
    run(
        "independent_audit",
        [
            py,
            str(UTIL / "independent_audit.py"),
            str(OUT / "independent_audit.json"),
            "--report",
            str(OUT / "report.json"),
        ],
    )
    run(
        "direct_t_replay_check",
        [
            py,
            str(UTIL / "direct_t_replay_check.py"),
            str(OUT / "direct_t_replay_check.json"),
            str(OUT / "report.json"),
        ],
    )
    print("ALL LEGS GREEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
