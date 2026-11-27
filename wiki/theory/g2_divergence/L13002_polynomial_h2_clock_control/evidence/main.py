"""Run exact finite feedback-word checks, supplementing the infinite proof.

From the repository root: uv run --no-sync python -O and this path.
Default and --quick test16,64,256,1024 chosen blocks in a few seconds.
Standard library and tools.Checker. No ordinary integer realization is tested.
"""
from contextlib import redirect_stdout
from pathlib import Path
import json
import runpy
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    checker=Checker()
    out=HERE/'output'
    out.mkdir(exist_ok=True)
    try:
        with (out/'clock.log').open('w') as log,redirect_stdout(log):
            runpy.run_path(str(HERE/'util/clock_control.py'),run_name='__main__')
        data=json.loads((out/'clock_control.json').read_text())
        if [r['blocks'] for r in data]!=[16,64,256,1024]:
            raise ArithmeticError('declared finite domain changed')
        r=data[-1]
        if (r['length'],r['A'],r['B'])!=(2796,739,285):
            raise ArithmeticError('declared feedback example changed')
    except Exception as exc:
        checker.check('feedback_envelope_and_formal_affine_prefixes',False,str(exc))
    else:
        checker.check('feedback_envelope_and_formal_affine_prefixes',True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
