"""Rebuild N=4,6,10,18, every Hasse derivative, full gcds, two literal cutoffs, discriminants, and Newton minors; about one minute. --quick uses N=4,6 and Newton orders through four.

Run from the repository root:
uv run --no-sync python wiki/theory/g1_tower/L3987_gaussian_derivative_divisors/evidence/main.py
The default is full coverage; --quick reduces only the documented ranges.
Exact integer/rational/modular arithmetic; logs are diagnostic displays.
All required inputs are retained or reconstructed; output is disposable.
Written proofs, not finite extrapolation, establish infinite statements.
"""
import json
import sys
from pathlib import Path
from tools import evidence_parser
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from proof_checks import require, checker
import derivative_price as dp
import derivative_divisors as dd

def main():
    args = evidence_parser(__doc__).parse_args()
    output = HERE/'output'
    output.mkdir(exist_ok=True)
    spec=json.loads((HERE/'assets/parameters.json').read_text())
    orders=[4,6] if args.quick else spec['orders']
    diagonals=[dd.diagonalization(N) for N in range(2,5 if args.quick else 8)]
    records=[]
    for N in orders:
        dp.run(N)
        row=dd.prices(N)
        records.append(row)
        require(int(row['derivatives'][-2]['residual_content']) == spec['penultimate_residuals'][str(N)], 'exact remaining-degree-two residual')
    require(int(records[1]['derivatives'][4]['residual_content']) == 113, 'residual prime beyond N')
    (output/'result.json').write_text(json.dumps(dict(diagonalizations=diagonals,prices=records),indent=2)+'\n')
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
