"""Verify source-height, repeated-word, and first-visit boundary evidence.

The full run checks all exact claims and reproduces separately labelled floating
diagnostics. Expected runtime is under three minutes, single threaded, below
4 GiB. Only integer/Fraction checks certify mathematical inequalities; NumPy is
used for diagnostic Padé roots. This does not prove either open limit claim.
Run from the repository root with uv run --no-sync python <this file>.
"""
from pathlib import Path
import os
import subprocess
import sys

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
STAGES = (
    "height", "controls", "ladder", "refinement", "pade", "excursions",
    "repetition", "equal_slope", "first_visit_scan", "first_visit_wide",
    "first_visit_certificate", "first_visit_renewal", "assets",
)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--only", nargs="+", choices=STAGES,
                        help="Reduced coverage; ladder needs height and controls first.")
    args = parser.parse_args()
    output = BASE / "output"
    output.mkdir(exist_ok=True)
    checker = Checker()
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", PYTHONHASHSEED="0")
    for stage in args.only or STAGES:
        log = output / (stage + ".log")
        with log.open("w") as stream:
            result = subprocess.run(
                [sys.executable, *(["-O"] if sys.flags.optimize else []),
                 str(BASE / "util" / (stage + ".py"))],
                stdout=stream, stderr=subprocess.STDOUT, env=env, check=False,
            )
        checker.check(stage, result.returncode == 0, log.read_text()[-1600:])
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
