"""Run exact author evidence for the recovery lattice and finite renewal tests.

From the repository root: uv run --no-sync python -O wiki/theory/g2_divergence/L12996_recovery_lattice_closure/evidence/main.py.
Python standard library and tools.Checker; the retained L12992 exact bank helpers.
Default and --quick both run the whole declared domain, about ten seconds.
Generated output is ignored. No finite check proves a cofinal supplier.
"""
from contextlib import redirect_stdout
from pathlib import Path
import runpy
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent

def main():
    evidence_parser(__doc__).parse_args()
    checker=Checker()
    out=HERE/'output'
    out.mkdir(exist_ok=True)
    for name in ['algebra', 'recoveries']:
        try:
            with (out/(name+'.log')).open('w') as log, redirect_stdout(log):
                runpy.run_path(str(HERE/'util'/(name+'.py')),run_name='__main__')
        except Exception as exc:
            checker.check(name,False,str(exc))
        else:
            checker.check(name,True)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
