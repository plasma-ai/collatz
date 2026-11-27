"""Exact finite evidence for type refinements and complete source quotients.

Runs the declared local-word and split fixtures, complete finite quotient
searches, radial LP duals, native guarded lifts and repetition norm checks.
Inputs are retained source fixtures or exact formulas in the tree.  Every
output is rebuilt in ignored output/.  No finite computation certifies an
eventual native source bound.  Run from the repository root with
uv run --no-sync python -O and this path.  Allow several minutes under 4 GiB.
"""
from pathlib import Path
import sys
from tools import Checker,evidence_parser

BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE/'util'))
from common import details
import finite_checks
import certificates
import witnesses

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checks=Checker()
    for name,run in [('local types, integral refinement and full native prices',finite_checks.main),
                     ('complete quotients, radial duals, guards and repeat norms',certificates.main),
                     ('retained exact integer rows and unchanged sources',witnesses.run)]:
        print('Checking',name,flush=True)
        try:
            run()
        except Exception as error:
            checks.check(name,False,repr(error))
            raise
        checks.check(name,True)
    checks.check('all explicit arithmetic obligations',details.passed)
    return checks.finish()

if __name__=='__main__':
    raise SystemExit(main())
