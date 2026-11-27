"""Finite coefficientwise checks for L3050; the all-order theorem is analytic.

From the repository root: uv run --no-sync python <this path>.
Full tests use p^300 precision at (a,p,r_max)=(3,5,160),(3,23,80),(5,41,80).
Full also retains the two n=126 evaluations used to test, not prove, MS5.
Quick truncates every r_max to 40 and omits those evaluations.
Both affine coefficients are retained in the finite-difference tests.
Integer/rational arithmetic only; no external files or generated inputs.
Expected runtime: seconds to a minute, depending on the host.
"""

import json
import sys
from pathlib import Path

from tools import evidence_parser
from gmpy2 import mpz

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'evidence' / 'util'))
from common import CHECKER, ck, determinant_order
from differences import test


def main():
    args = evidence_parser(__doc__).parse_args()
    for a, p, maximum in [(3, 5, 160), (3, 23, 80), (5, 41, 80)]:
        maximum = min(maximum, 40) if args.quick else maximum
        result = test(a, p, maximum)
        if p == 5:
            ck(result['exact_guess_tight_count'] == maximum+1, 'finite p=5 factorial minima')
        print(json.dumps(result), flush=True)
    for n, expected in [(14, 4), (21, 18)]:
        odd = sum((i//6) % 2 for i in range(n))
        bound = 2*sum(i//12 for i in range(n)) + max(0, 2*odd-n)
        ck(bound == expected, 'initial resonant lower divisor')
    if not args.quick:
        modulus = mpz(5)**300
        q = 3*pow(mpz(2), -1, modulus) % modulus
        values = [determinant_order(126,5,300,q,X)[0] for X in (7,8)]
        ck(values == [1344,1346], 'finite evaluation upper bounds for MS5')
        def R(n,H):
            odd = sum((i//H)%2 for i in range(n))
            return 2*sum(i//(2*H) for i in range(n))+max(0,2*odd-n)
        rhs = sum(R(126,6*5**j) for j in range(4))
        ck(rhs == 1344, 'finite nested-period candidate')
        print(json.dumps({'n':126,'MS5_candidate':rhs,'evaluation_upper_bounds':values}),flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
