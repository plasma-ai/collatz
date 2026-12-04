"""Check all terminal branches and constants of the late-head barrier.

Run from the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6078_late_shadow_head_barrier/evidence/main.py
Full and quick modes coincide. Exact integers and Fraction; standard library
and tools.Checker only. Expected under one minute and 1 GiB.
The finite checks support the displayed proofs; they do not prove Collatz
convergence, fixed-source coverage, or exclusion of an infinite block language.
"""
import json
import sys
from pathlib import Path
from tools import Checker, evidence_parser
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/"util"))
from support import checks
import barrier_checks as b

def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker=Checker()
    report=b.run()
    checker.check("complete off-cycle terminal set",report["targets"]==[4,8,11,23,30,31,67,89])
    checker.check("specified rational first-wrong-parity controls",report["rational_parity_checks"]==1600)
    checker.check("all exact local guards", checks.passed)
    output=HERE/"output"
    output.mkdir(exist_ok=True)
    (output/"checks.json").write_text(json.dumps(report,indent=2)+"\n")
    return checker.finish()

if __name__=="__main__":
    raise SystemExit(main())
