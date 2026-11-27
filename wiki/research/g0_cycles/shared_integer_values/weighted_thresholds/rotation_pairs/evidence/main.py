"""Exact finite evidence for the two-disagreement theorem and restricted three-site repair.

Run from the repository root with uv run --no-sync python -O and this path.
Default coverage is complete for the finite reductions stated on the owner.
All arithmetic is integral or rational. No external service or Lean is used.
"""
import json
from pathlib import Path
from tools import Checker, evidence_parser
from util import finite, witness, samples, scope

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker=Checker();result={}
    for module in (finite, witness, samples, scope,):
        label=module.__name__.split('.')[-1]
        try:
            result[label]=module.run()
            checker.check(label,True)
        except (AssertionError,ValueError,TypeError,KeyError,IndexError,OSError,ZeroDivisionError) as exc:
            checker.check(label,False,str(exc))
    output=Path(__file__).resolve().parent/'output'
    output.mkdir(exist_ok=True)
    (output/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
