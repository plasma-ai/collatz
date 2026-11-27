"""Exact selector classes and finite diagnostic tests.

From the repository root run uv run --no-sync python -O and this path.
Default coverage includes the complete 33-cell reduction through K=1023,
all at-most-three-descent compositions, 273 folded-block interface cases,
the finite small-gcd and sparse samples, flat words, anchored residues,
and seven native controls. Integer and rational arithmetic carries all
verdicts. Allow tens of seconds on one CPU. L328 and the prose reductions
are premises, not facts established by these finite calculations.
"""
import json
from pathlib import Path
from tools import Checker, evidence_parser
from util import classes, folded, small_gcd, diagnostics

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker=Checker(); result={}
    groups=(('complete selector remainder',classes.check),
            ('folded shared blocks',folded.finite_tests),
            ('small-gcd diagnostic samples',small_gcd.run),
            ('anchored rational control',diagnostics.rational_and_abc),
            ('flat boundary examples',diagnostics.flat_test),
            ('coprime-shift diagnostic samples',diagnostics.sparse_test),
            ('native controls',diagnostics.controls))
    for label,fn in groups:
        try:
            result[label]=fn(); checker.check(label,True)
        except (ValueError,TypeError,KeyError,IndexError,OSError,ZeroDivisionError) as exc:
            checker.check(label,False,str(exc))
    out=Path(__file__).resolve().parent/'output'; out.mkdir(exist_ok=True)
    (out/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
