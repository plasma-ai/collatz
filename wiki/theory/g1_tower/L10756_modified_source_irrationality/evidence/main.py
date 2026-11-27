"""Exact author evidence for L10756, normally a few seconds.

The infinite rank statement is proved in prose. This driver checks its
Pascal reduction and kernel, the general band on a genuinely singular
control, and complete original-bank forms at k=2,3,4 with both controls.
"""
from pathlib import Path
import sys
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT))
from tools import evidence_parser
from util.guard import CHECKER
from util.checks import pascal,original,singular_control

def main():
    evidence_parser('Exact Pascal rank and modified source checks',quick=False).parse_args()
    for r in range(2,10):
        pascal(r)
    for k in (2,3,4):
        original(k)
    original(3,3,-1)
    original(3,5,1)
    singular_control()
    return CHECKER.finish()

if __name__=='__main__':
    sys.exit(main())
