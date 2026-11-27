"""Rebuild complete shifted pencils for N=2,3,4,6,10 and a=1,2,5, testing both terminal degrees and the positive exception; normally seconds. --quick uses N=2,3,4.

Run from the repository root:
uv run --no-sync python wiki/theory/g1_tower/L3988_terminal_derivative_price_bounds/evidence/main.py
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
import terminal_derivatives as td

def main():
    args = evidence_parser(__doc__).parse_args()
    output = HERE/'output'
    output.mkdir(exist_ok=True)
    spec=json.loads((HERE/'assets/parameters.json').read_text())
    old_source,old_evalmod=td.gd.sh.source,td.gd.sh.evalmod
    for bits in (64,257,1024,8192):
        rho=td.source(bits)
        require(rho==old_source(bits,'tm'), 'fast versus complete-block source')
        if bits<=1024:
            require(rho==td.literal(bits), 'independent literal-letter source')
        poly=td.gd.sh.Poly([-31,0,27,-(2**(bits+13)+11),3])
        require(td.evalmod(poly,rho,2**bits)==old_evalmod(poly,rho,2**bits), 'exact power-of-two modular reduction')
    td.gd.sh.source=td.source
    td.gd.sh.evalmod=td.evalmod
    records=[td.check(N,a) for N in spec['orders'] if not args.quick or N<=4 for a in spec['starts']]
    (output/'result.json').write_text(json.dumps(records,indent=2)+'\n')
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
