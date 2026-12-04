"""Check the strict trigger and pure-run transport.

Run from the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6076_guarded_two_block_trigger/evidence/main.py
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
import head_checks as h

def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker=Checker()
    report={"trigger":h.check_witness(),"transport":h.trigger_transport()}
    checker.check("least trigger source",report["trigger"]["source"]==2346656054608019259387)
    checker.check("all specified pure and mixed prefixes",len(report["transport"]["pure_run_family"])==8 and report["transport"]["mixed_price_checks"]==20)
    checker.check("all exact local guards", checks.passed)
    output=HERE/"output"
    output.mkdir(exist_ok=True)
    (output/"checks.json").write_text(json.dumps(report,indent=2)+"\n")
    return checker.finish()

if __name__=="__main__":
    raise SystemExit(main())
