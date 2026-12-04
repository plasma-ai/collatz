"""Exact signed projection, wider shifts and coprime refit checks.

Requires SymPy and the prepared Python environment. Allow five seconds
and four GiB. Runs the complete stated fixed-source domains and controls,
not a cycle census or a universal ordinary-source existence test.
From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/joint_run_shifts/evidence/projection.py
"""
# evidence: entry
from pathlib import Path
import sys
from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
from checks import CHECKER
from projection_profiles import main as profiles
from projection_refits import run as refits


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    profiles()
    refits()
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
