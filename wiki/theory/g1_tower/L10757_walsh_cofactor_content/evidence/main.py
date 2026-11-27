"""Exact author evidence for L10757; normally several seconds.

Reconstructs fields, complete Smith forms, canonical cofactor vectors,
full coefficient gcds and one-symbol controls. All-order statements
rest on the displayed proof; no infinite orbit is inferred from data.
"""
from pathlib import Path
import sys
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT))
from tools import evidence_parser
from util.guard import CHECKER
from util.checks import test

def main():
    evidence_parser('Exact Walsh cofactor content checks',quick=False).parse_args()
    for r,mod in ((3,0b1011),(4,0b10011),(5,0b100101),(6,0b1000011),(8,0b100011101),(10,0b10000001001)):
        test(r,mod)
    return CHECKER.finish()

if __name__=='__main__':
    sys.exit(main())
