"""Finite ordered-word comparisons; full contact costs are witness costs."""
from pathlib import Path
import sys
from tools import evidence_parser
sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from common import CHECKER
import comparisons

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    comparisons.run()
    return CHECKER.finish()

if __name__ == '__main__':
    raise SystemExit(main())
