"""Exact finite evidence for L10755.

Run from the repository root:
uv run --no-sync python wiki/theory/g1_tower/L10755_stage_pade_cofactor_bound/evidence/main.py

Integer/rational arithmetic with python-flint and tools.Checker. About several
seconds. Checks complete stages and both adjacent Padé orders at k=2,3,4,
the singular k=1 control, full original-bank forms and primitive content,
both offset signs, multiplier five, block/Schur identities, finite-field
spectral controls and actual cycle roots. The infinite cofactor bound is
proved in prose; cofinal normality and the all-H1 supplier remain open.
"""
from pathlib import Path
import sys
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT))
from util.guard import CHECKER
from util.checks import pair,roots,stage,decimation,binary_control
from tools import evidence_parser

def main():
    evidence_parser('Exact finite stage Pade and cofactor checks',quick=False).parse_args()
    for k in (2,3,4):
        pair(k)
    pair(3,a=3,eta=-1)
    pair(3,a=5,eta=1)
    for a,eta in ((3,1),(3,-1),(5,1)):
        for k in (1,2,3):
            stage(k,a,eta)
    for k in (1,2,3):
        decimation(k)
    for r,mod in ((2,0b111),(4,0b10011),(6,0b1000011)):
        binary_control(r,mod)
    roots()
    return CHECKER.finish()

if __name__=='__main__':
    sys.exit(main())
