"""Regenerate and replay the retained surplus-count witnesses.

Run from the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6079_surplus_head_subcylinders/evidence/main.py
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
from construct import construct

def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker=Checker()
    expected=json.loads((HERE/"assets/surplus_heads.json").read_text())
    report=[construct(s) for s in (2,12,25,2500)]
    checker.check("exact retained sources, words and entire conductors",report==expected)
    long=report[-1]
    checker.check("long escape crosses the count bound",(long["N"],long["O"],long["full_M"],long["full_P"],long["formal_comparison_denominator_power"])==(7509,5006,20364,13576,8576))
    checker.check("all exact local guards", checks.passed)
    output=HERE/"output"
    output.mkdir(exist_ok=True)
    (output/"checks.json").write_text(json.dumps(report,indent=2)+"\n")
    return checker.finish()

if __name__=="__main__":
    raise SystemExit(main())
