"""Replay literal source completion, rank controls and declared finite calibrations.

Run: uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_completion/evidence/main.py
Exact integers/Fraction and the installed SymPy dependency. Runs in minutes,
writes no files, and reads only the tree's declared assets and existing helpers.
Universal statements have written proofs; these author checks award no tier.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "util"))
from tools import Checker, evidence_parser
import completion_checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name in (
        "witnesses",
        "incidence",
        "bounded_censuses",
        "constructors",
        "windows",
        "population_checks",
        "random_comparison",
        "component_calibration",
    ):
        print("Checking " + name + " ...", flush=True)
        try:
            detail = getattr(completion_checks, name)()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(detail, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
