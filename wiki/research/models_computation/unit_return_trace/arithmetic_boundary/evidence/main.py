"""Recompute arithmetic boundary constructions and check complete exact certificates.

Python integer/Fraction checks, NumPy integer enclosures, and SymPy ranks.
Default scope includes density depth 15, all four ordinary-height calibrations,
992 native profiles, all controls, and retained exact finite witnesses.
Floating drift tables are diagnostics only. No check establishes the open moment.
"""
from pathlib import Path
import os
import subprocess
import sys
from tools import Checker,evidence_parser

BASE=Path(__file__).resolve().parent
STAGES=('arithmetic_quotient','height_birth','midpoint','twists','certificates',
        'density_controls','density_boundary','density_bounds','critical_green','witnesses')

def main():
    parser=evidence_parser(__doc__,quick=False)
    parser.add_argument('--only',nargs='+',choices=STAGES)
    args=parser.parse_args()
    out=BASE/'output';out.mkdir(exist_ok=True)
    checker=Checker()
    env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONHASHSEED='0')
    for stage in args.only or STAGES:
        log=out/(stage+'.log')
        with log.open('w') as stream:
            result=subprocess.run([sys.executable,*(['-O'] if sys.flags.optimize else []),str(BASE/'util'/f'{stage}.py')],
                stdout=stream,stderr=subprocess.STDOUT,env=env,check=False)
        checker.check(stage,result.returncode==0,log.read_text()[-2000:])
    return checker.finish()

if __name__=='__main__':raise SystemExit(main())
