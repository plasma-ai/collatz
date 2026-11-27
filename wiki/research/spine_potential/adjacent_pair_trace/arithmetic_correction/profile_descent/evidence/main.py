"""Exact evidence for conditional profile descent and its scoped obstructions.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/evidence/main.py

Default/full only: seven depths, all 64 six-block histories per depth, six
complete previous-depth clock classifications, all 28927 potentially
improving sources for the carry witness, all 23 independent-filter phases,
and the bounded-offset witness. Integer/Fraction arithmetic only. Dependencies:
Python standard library and the repository tools harness. One thread, normally
under one minute. The optional output is disposable, never an input. The
infinite assertions require the written proofs; no divergent orbit or global
source-selection theorem is certified by these finite computations.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser

import carry
import clocks
import filters
import profiles


def main():
    evidence_parser("Replay exact profile-descent and filter obligations.", quick=False).parse_args()
    check = Checker()
    results = {}
    tasks = (
        ("two_depths", "448 literal guarded histories and failed controls", profiles.two_depths),
        ("clocks", "six complete clock classes and every equality identity", clocks.run),
        ("even_burst", "noncontracting finite prefix defeats bounded offsets", profiles.even_burst),
        ("carry", "all-source optimum with normalized carry greater than four", carry.run),
        ("filters", "complete independent-bit phase certificate and controls", filters.run),
    )
    for key, label, operation in tasks:
        try:
            results[key] = operation()
            check.check(label, True)
        except Exception as error:
            check.check(label, False, str(error))
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    (output / "result.json").write_text(json.dumps(results, indent=2) + "\n")
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
