"""Check finite first-crossing families and both signed validity unions.

Command: uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6080_inverse_first_crossing/evidence/main.py
Exact integers/Fraction; standard library and tools. Runtime a few seconds,
under 2 GiB. Full and quick coincide. The proof supplies the infinite bound.
"""
import sys
from pathlib import Path
from tools import Checker, evidence_parser
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from crossing import finite_screen

def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker=Checker()
    rows=finite_screen()
    checker.check('all ten finite threshold cases',len(rows)==10)
    checker.check('exact three-map K=2 union',rows[0]['hits']==104 and rows[0]['modulus']==729)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
