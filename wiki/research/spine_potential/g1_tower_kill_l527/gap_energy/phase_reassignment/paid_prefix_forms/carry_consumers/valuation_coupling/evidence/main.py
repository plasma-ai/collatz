"""Exact retained valuation and coupling evidence; see the owning page for scope.

Run from the repository root with uv run --no-sync python and this path.
Default full runtime is approximately four minutes. All outputs are regenerated;
--quick skips coupled boxes and their replay. No H1 theorem is checked.
"""
from pathlib import Path
import subprocess
import sys
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
ROOT=next(p for p in HERE.parents if (p/'pyproject.toml').is_file())

def main():
    args=evidence_parser(__doc__).parse_args()
    jobs=[('ledger_checks.py',[s]) for s in ('paths','signed','repairs')]
    if not args.quick:
        jobs += [('coupled_checks.py',a) for a in ([],['repair'],['window'])]
        jobs += [('replay_checks.py',[])]
    else:
        print('Reduced coverage: coupled search boxes and replay omitted.')
    checker=Checker()
    for name,argv in jobs:
        result=subprocess.run([sys.executable,'-O',str(HERE/'util'/name),*argv],cwd=ROOT,text=True,capture_output=True)
        checker.check(name+' '+str(argv),result.returncode==0,(result.stdout+result.stderr)[-5000:])
        if result.returncode:
            break
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
