"""Rebuild exact height, word-count, witness, and carry-chain evidence.

Run: uv run --no-sync python wiki/research/models_computation/unit_return_trace/height_carry/evidence/main.py
The default performs every stage in dependency order. Arithmetic decisions
use integers and Fraction with certified log enclosures. Floating outputs are
diagnostics only. Expected time is a few minutes on one thread, memory below
2 GiB. These author checks do not prove the remaining Collatz cycle exclusion.
"""

import os
import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
STAGES = (
    "height_floor",
    "rigorous_counts",
    "minimum_counts",
    "close_low_range",
    "analytic_checks",
    "check_pair_witness",
    "small_prime_test",
    "slow_drift",
    "structural_tests",
    "carry_boundary",
    "carry_chains",
)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        "--only",
        nargs="+",
        choices=STAGES,
        help="Reduced coverage. Count stages require their earlier rebuilt outputs.",
    )
    args = parser.parse_args()
    output = BASE / "output"
    output.mkdir(exist_ok=True)
    checker = Checker()
    env = dict(
        os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", PYTHONHASHSEED="0"
    )
    for stage in args.only or STAGES:
        log = output / (stage + ".log")
        with log.open("w") as stream:
            result = subprocess.run(
                [
                    sys.executable,
                    *(["-O"] if sys.flags.optimize else []),
                    str(BASE / "util" / (stage + ".py")),
                ],
                stdout=stream,
                stderr=subprocess.STDOUT,
                env=env,
                check=False,
            )
        checker.check(stage, result.returncode == 0, log.read_text()[-2000:])
        if result.returncode:
            break
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
