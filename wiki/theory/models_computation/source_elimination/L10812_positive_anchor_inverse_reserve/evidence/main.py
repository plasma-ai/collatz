"""Regenerate the exact required source-selected core; author evidence only."""
from pathlib import Path
import subprocess
import sys
from tools import Checker, evidence_parser

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    root = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
    target = root/'wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_selected/main.py'
    flags = ['-O'] if sys.flags.optimize else []
    result = subprocess.run([sys.executable, *flags, str(target), '--only', 'core'])
    checker.check('complete source-selected core', result.returncode == 0)
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
