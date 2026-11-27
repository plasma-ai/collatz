"""Check component congruences and word checks, equal-depth search validation and both actual full-H2 controls.
From repository root: uv run --no-sync python -O and this path.
Default and --quick have identical coverage; a few seconds, one thread.
Exact Python integers and Fraction. General claims use the written proof;
finite checks supply only their declared scope. No external data or saved
success output is read. Disposable products stay in ignored output/.
"""
from contextlib import redirect_stdout
from pathlib import Path
import runpy
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    checker=Checker();out=HERE/'output';out.mkdir(exist_ok=True)
    try:
        with (out/'checks.log').open('w') as log,redirect_stdout(log):
            runpy.run_path(str(HERE/'util/component_checks.py'),run_name='__main__')
    except Exception as exc:
        checker.check('declared_exact_obligations',False,str(exc))
    else:
        checker.check('declared_exact_obligations',True)
    return checker.finish()


if __name__=='__main__':raise SystemExit(main())
