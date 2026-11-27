"""Exact finite digit-margin check.

Run from the repository root with uv run --no-sync python -O and this path.
Checks all set-bit states for a=1..2500, e=2..min(48,a+1), and
b<=floor((50(a-e+2)-1)/11). A safe integer margin covers most states;
all exceptions use exact integer powers. NumPy supplies only integer bit
arrays. Allow tens of seconds on one CPU. This checks neither abc nor
the unbounded uniform cost inequality. Default coverage is complete.
"""
import json
from pathlib import Path
from tools import Checker, evidence_parser
from util import digits

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker=Checker(); result={}
    groups=(('complete stated bit-state domain',digits.main),)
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
