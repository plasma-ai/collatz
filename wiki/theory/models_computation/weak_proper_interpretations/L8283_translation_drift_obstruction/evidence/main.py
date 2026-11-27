"""Exact finite replay; infinite claims also require the written proof."""
from pathlib import Path
import subprocess
import sys
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
LEGS=['tail_checks.py']

def main():
    parser=evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, default=HERE/'output')
    args=parser.parse_args()
    checker=Checker(quiet=True)
    try:
        args.outdir.mkdir(parents=True,exist_ok=True)
        for leg in LEGS:
            argv=[sys.executable]+([] if __debug__ else ['-O'])+[str(HERE/'util'/leg), str(args.outdir)]
            result=subprocess.run(argv,capture_output=True,text=True,check=False)
            checker.check(leg,result.returncode==0,result.stdout+result.stderr if result.returncode else '')
            if result.returncode:
                print(result.stdout+result.stderr,file=sys.stderr)
            else:
                print(leg+': exact checks passed',flush=True)
    except (OSError, ValueError, RuntimeError) as err:
        checker.check('execution',False,str(err))
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
