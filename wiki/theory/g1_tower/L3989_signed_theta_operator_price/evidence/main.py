"""Check operator products, six literal primitive heads, exact functional identities, 21 ordinary-shift and six half-shift nonrelation boxes; normally under a minute. --quick keeps the heads through k=4 and the first half-shift box.

Run from the repository root:
uv run --no-sync python wiki/theory/g1_tower/L3989_signed_theta_operator_price/evidence/main.py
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
import operator_product as op
import functional_replay as fr
import polynomial_tools as pc

def main():
    args = evidence_parser(__doc__).parse_args()
    output = HERE/'output'
    output.mkdir(exist_ok=True)
    spec=json.loads((HERE/'assets/parameters.json').read_text())
    for b in spec['product_lengths']:
        op.shifted_product(b)
    require(op.Q**3 != op.Q, 'scalar-product counterexample at degree three')
    heads=[op.original_head(k) for k in spec['heads'] if not args.quick or k<=4]
    require(all(r['positive_gain'] if r['k']<=2 else r['negative_gain'] for r in heads), 'finite exceptions and negative signs')
    identities=fr.identities()
    boxes=[fr.algebraic_box(*s) for s in (spec['half_shift_boxes'][:1] if args.quick else spec['half_shift_boxes'])]
    ordinary=[]
    require(pc.control(spec['field_residue'])==2, 'correctly scaled clean-theta positive control')
    if not args.quick:
        q=1024*pow(6561,-1,pc.P)%pc.P
        for label,R in [('fixed_field_residue',spec['field_residue']),('q',q),('q^4',pow(q,4,pc.P))]:
            for S,D,K in spec['ordinary_boxes']:
                row=pc.test(R,S,D,K)
                require(row['nullity']==0, 'full-rank ordinary-shift relation box')
                row['nome']=label
                ordinary.append(row)
    (output/'result.json').write_text(json.dumps(dict(heads=heads,identities=identities,half_shift_boxes=boxes,ordinary_boxes=ordinary),indent=2)+'\n')
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
