"""Reconstruct both nonintegral weighted inverse witnesses; about two minutes.

Run from the repository root with uv run --no-sync python and this path.
--quick reconstructs only (128,129), using the shrinking-modulus algorithm.
The full run also checks (192,257) and an independent elimination schedule
for (128,129). It compares every reconstructed Smith valuation with the
retained exact witness and establishes nonzero determinants and inverse loss.
"""
import json
import sys
from pathlib import Path
from tools import evidence_parser

HERE=Path(__file__).resolve().parent
ROOT=next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(HERE/'util'))
from proof_checks import checker,require
sys.path.insert(0,str(ROOT/'wiki/theory/g1_tower/L3991_four_mode_coefficient_replacement/evidence/util'))
from inverse_modular import run,matrix,smith_values_unscaled


def main():
    args=evidence_parser(__doc__).parse_args()
    spec=json.loads((HERE/'assets/witnesses.json').read_text())
    rows=[]
    for witness in spec[:1] if args.quick else spec:
        d,b=witness['d'],witness['b']
        row=run(d,b,witness['precision']-witness['L'])
        require(row['complete'],'nonzero determinant and determined invariants')
        require(row['pivots']==witness['pivots'],'entire exact Smith witness')
        require(row['defect']==witness['defect']==4,'inverse integrality counterexample')
        require(10*b-3-row['defect']>0,'weaker replacement predicate survives')
        if not args.quick and d==128:
            values,complete=smith_values_unscaled(matrix(d,b,row['precision']),row['precision'])
            require(complete and values==row['pivots'],'unscaled elimination replay')
        rows.append(row)
    output=HERE/'output';output.mkdir(exist_ok=True)
    (output/'result.json').write_text(json.dumps(rows,indent=2)+'\n')
    return checker.finish()


if __name__=='__main__':raise SystemExit(main())
