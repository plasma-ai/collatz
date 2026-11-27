"""Rebuild the literal heads and all relevant primes through 200000 for N=4,6,10,18; normally seconds. --quick checks the exact mod-five counterexample only.

Run from the repository root:
uv run --no-sync python wiki/theory/g1_tower/L3985_full_coefficient_content_test/evidence/main.py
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
import local_content as lc

def main():
    args = evidence_parser(__doc__).parse_args()
    output = HERE/'output'
    output.mkdir(exist_ok=True)
    spec=json.loads((HERE/'assets/parameters.json').read_text())
    if args.quick:
        records=[lc.test(18,1,5,1)]
    else:
        records=[]
        for p in lc.primes_up_to(spec['prime_bound']):
            lam=pow(3,32,p)*pow(pow(2,40,p),-1,p)%p
            order=next((e for e in range(1,18) if pow(lam,e,p)==1),None)
            if order is not None:
                for N in spec['orders']:
                    if order<N:
                        records.append(lc.test(N,1,p,order))
        for N,count,full in spec['counts']:
            rows=[r for r in records if r['N']==N]
            require(len(rows)==count, 'exact prime sample coverage')
            require(sum(r['top_rank']==N for r in rows)==full, 'top rank coverage')
            require(all(r['nonzero_at'] is not None for r in rows), 'every sampled prime excluded by a value')
    witness=next(r for r in records if r['N']==18 and r['prime']==5)
    require(witness['top_rank']==17 and witness['nonzero_at']==(0,2), 'actual deficient-rank counterexample')
    (output/'result.json').write_text(json.dumps(records,indent=2)+'\n')
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
