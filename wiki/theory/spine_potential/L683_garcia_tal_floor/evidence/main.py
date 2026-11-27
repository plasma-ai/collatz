"""Evidence for L683 (the Garcia--Tal FLOOR): runs the canonical
aggregated verify legs.

The canonical evidence lives with the import record at
wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/
garcia_tal_floor_import/evidence/ (four independently authored legs: exact
dyadic summation, Chernoff constants, disjoint reverse-lift reproduction,
3n-1 twin control).
This runner executes that aggregator and requires its aggregate verdict
line, keeping one canonical copy of the legs. Exit 0 = every leg green.
"""

import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = next(parent for parent in HERE.parents if (parent / "wiki" / "lemmas.md").is_file())
AGGREGATOR = REPO / "wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence/main.py"
VERDICT = "OVERALL PASS -- all four verify legs green"


def main() -> int:
    proc = subprocess.run(
        [sys.executable, str(AGGREGATOR)], capture_output=True, text=True
    )
    sys.stdout.write(proc.stdout)
    sys.stderr.write(proc.stderr)
    if proc.returncode != 0:
        print(f"FAIL: aggregator exit {proc.returncode}")
        return 1
    if VERDICT not in proc.stdout:
        print("FAIL: aggregate verdict line missing")
        return 1
    print("L683 OVERALL PASS -- canonical verify legs green")
    return 0


if __name__ == "__main__":
    sys.exit(main())
