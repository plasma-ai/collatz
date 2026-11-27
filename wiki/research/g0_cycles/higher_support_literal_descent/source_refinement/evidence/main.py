"""Replay transfer, order, native refinement, minimum cuts and window bounds.

Run: uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_refinement/evidence/main.py
Exact Python integers, Fraction and SymPy; seconds to one minute; no output files.
Declared inputs are embedded in util and the existing spacing-control asset.
No finite check asserts ordinary-selector existence or an independent tier.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent/'util'))
from tools import Checker,evidence_parser
import transfer_checks
import refinement_checks
import window_checks


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker=Checker()
    transfer=transfer_checks.main()
    checker.check('transfer certificate, order criterion, full spacing and prime powers',
                  transfer['target_coefficients']==[133,229,373,589,913,1399])
    refinement=refinement_checks.main()
    checker.check('finite graph and early-return first tests',
                  refinement['status']=='passed' and refinement['early_closed_cases']==210)
    windows=window_checks.check()
    checker.check('six positive-window certificates and exact all-label box bound',
                  windows['status']=='passed' and len(windows['records'])==6)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
