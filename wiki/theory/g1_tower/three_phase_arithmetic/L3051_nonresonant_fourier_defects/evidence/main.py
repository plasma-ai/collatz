"""Finite exact Fourier checks for L3051, not a substitute for its proof.

From the repository root: uv run --no-sync python <this path>.
Full: all 154 eligible (a,p) pairs, a=3 or 5, 5<=p<1000, d=1,2,3.
Quick: a=3 and p in {17,29,71,211,269}, at the same three depths.
Compares closed interval counts with polynomial gcds over F_p and checks
the necessary support polynomials at every observed defect. Uses SymPy and
Python-FLINT. Expected runtime: seconds to a minute. No runtime inputs.
"""

import json
import sys
from pathlib import Path

from sympy import primerange
from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'evidence' / 'util'))
from common import CHECKER, ck
from phase import phase_rank, predict


def main():
    args = evidence_parser(__doc__).parse_args()
    pairs = [(3, p) for p in (17, 29, 71, 211, 269)] if args.quick else [(a, p) for a in (3, 5) for p in primerange(5, 1000) if a % p]
    total = 0
    defects = {}
    for a, p in pairs:
        predicted = predict(p, a)
        if predicted is None:
            continue
        for d in (1, 2, 3):
            actual = phase_rank(a, p, d=d)
            ck(not actual.get('resonant'), 'nonresonant phase domain')
            ck(predicted['predicted_zeros'] == actual['part_zero_modes'], f'closed Fourier count a={a}, p={p}, d={d}')
        if predicted['predicted_zeros']:
            ck(0 in predicted['polynomial_residues'].values(), 'necessary arithmetic support')
            defects[(a, p)] = predicted['predicted_zeros']
            print(json.dumps(predicted), flush=True)
        total += 1
    ck(total == (5 if args.quick else 154), 'complete declared prime domain')
    ck(defects == {(3,17): 5, (3,211): 2, (3,269): 23}, 'resolved defective witnesses')
    print(json.dumps({'prime_multiplier_pairs': total, 'depths': [1,2,3]}), flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
