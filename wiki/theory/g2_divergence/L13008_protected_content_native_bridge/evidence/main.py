"""Regenerate the protected-content bank and complete supported native blocks.
From repository root: uv run --no-sync python -O and this path.
Default and --quick both rebuild45305 enclosing triples and all declared
finite source slices; about a minute, one thread. Exact Python integers and
Fraction; imports the complete bank generator retained under L12992.
Every result is regenerated before its use. Output and binaries are ignored.
This is finite author evidence, not a whole-source forcing proof.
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
            for script in ('fibre_bank.py','source_fibres.py','native_bridge.py',
                           'source_component.py','provision_43.py'):
                print('Checking',script,flush=True)
                runpy.run_path(str(HERE/'util'/script),run_name='__main__')
    except Exception as exc:
        checker.check('declared_exact_obligations',False,str(exc))
    else:
        checker.check('declared_exact_obligations',True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
