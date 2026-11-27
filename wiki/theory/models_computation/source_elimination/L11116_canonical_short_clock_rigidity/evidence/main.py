"""Replay the stated exact late-donor panel; author evidence only."""
from pathlib import Path
import subprocess
import sys
from tools import Checker, evidence_parser

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker=Checker()
    root=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
    target=root/'wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_donors/main.py'
    flags=['-O'] if sys.flags.optimize else []
    result=subprocess.run([sys.executable,*flags,str(target),'--part','rigidity'])
    checker.check('complete required rigidity panel',result.returncode==0)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
