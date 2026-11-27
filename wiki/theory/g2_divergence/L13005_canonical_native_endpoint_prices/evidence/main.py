"""Check the full native price formula and positive full-H2 witness.
From repository root: uv run --no-sync python -O and this path.
Default and --quick check all63764 actual pairs, the exact witness,46
primitive CF controls, upward-rounded glide constants and11220 fixed-source
canonical insertions with three supported positive controls. Exact Python
integers/Fraction; standard library and tools.Checker; usually a few seconds.
Finite controls supplement the general proof and do not prove AF.
"""
from contextlib import redirect_stdout
from pathlib import Path
import json
import runpy
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[4]


def main():
    args=evidence_parser(__doc__).parse_args()
    checker=Checker()
    out=HERE/'output'
    out.mkdir(exist_ok=True)
    try:
        with (out/'checks.log').open('w') as log,redirect_stdout(log):
            ns=runpy.run_path(str(HERE/'util/native_checks.py'))
            result=ns['canonical_checks']()
            result['cf_controls']=ns['cf_controls']()
            runpy.run_path(str(HERE/'util/canonical_insertion.py'),run_name='__main__')
            (out/'native_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    except Exception as exc:
        checker.check('declared_exact_obligations',False,str(exc))
    else:
        checker.check('declared_exact_obligations',True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
