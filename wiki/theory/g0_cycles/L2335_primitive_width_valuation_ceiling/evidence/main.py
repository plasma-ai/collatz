"""Replay the primitive width counterexample and literal cycle controls.

Python integers; exact stored word and every signed state are checked, as are
the affine endpoint and failure of height divisibility. Eight control cycles
retain their primitive length and exponent sum. Default and --quick run the
same complete check; normally less than a second. Run from repository root:
uv run --no-sync python -O <this path>.
"""
import json
from math import gcd
from pathlib import Path
import sys
from tools import Checker, evidence_parser

def val(x: int) -> int:
    if not x:
        raise RuntimeError('zero valuation')
    return (abs(x) & -abs(x)).bit_length() - 1

def main() -> int:
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    here = Path(__file__).resolve().parent
    row = json.loads((here / 'assets/width_witness.json').read_text())
    d, H, seed = row['d'], row['H'], row['seed']
    z, total, R, states = seed, 0, 0, [seed]
    for a in row['alpha']:
        q = 3*z-d
        if val(q) != a:
            raise RuntimeError('incorrect literal witness exponent')
        R = 3*R+(1<<total)
        total += a
        z = q//(1<<a)
        states.append(z)
    m, s = len(row['alpha']), -z
    checker.check('witness metadata agrees with replay',
                  (m,total,row['alpha'][-1],s)==(row['length'],row['total'],row['terminal_valuation'],row['output']))
    checker.check('exact witness and primitive states', states == row['signed_path'] and all(gcd(abs(x),3*d)==1 for x in states))
    checker.check('width-only counterexample', (d,H,seed,s,m,total,row['alpha'][-1]) == (26777,15,695,42215,101,166,16) and 0<3*seed<d<1<<H and 3*s>=d)
    checker.check('full affine identity', d*R == 3**m*seed+(1<<total)*s)
    checker.check('not an actual height divisor', ((1<<H)-1)%d != 0)
    controls = json.loads((here / 'assets/control_cycles.json').read_text())
    expected = {(3,-1,5),(3,-1,17),(5,1,1),(5,1,13),(5,1,17),(3,1,-1),(3,1,-5),(3,1,-17)}
    checker.check('complete literal control domain', {(r['multiplier'],r['forcing'],r['root']) for r in controls} == expected and len(controls)==8)
    for r in controls:
        x=r['root']; xs=[]; es=[]
        while x not in xs:
            if len(xs)>=100:
                raise RuntimeError('control did not close')
            xs.append(x); q=r['multiplier']*x+r['forcing']; a=val(q)
            es.append(a); x=q//(1<<a)
        checker.check(f"literal cycle {r['multiplier']},{r['forcing']},{r['root']}",
                      x==r['root'] and xs==r['values'] and es==r['alpha'] and (len(xs),sum(es))==(r['K'],r['A']) and gcd(len(xs),sum(es))==1)
    return checker.finish()

if __name__ == '__main__':
    sys.exit(main())
