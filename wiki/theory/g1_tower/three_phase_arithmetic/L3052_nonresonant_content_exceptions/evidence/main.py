"""Exact finite evidence for L3052 and the initial arithmetic-surplus tests.

From the repository root: uv run --no-sync python <this path>.
Full: rational polynomial contents at n=7,14,21,35,49; two auxiliary local
upper certificates; formal-X first-confluent ranks at 29 and 71; both signs
and multipliers 3,5 at n=7,14,21. Quick keeps only n=7 rational controls
and omits the n=35,49 rational content calculations; local and confluent
certificates still run. All inputs are literal, deterministic exact data.
Dependencies: Python-FLINT, gmpy2, SymPy, shared Checker. Expected full
runtime: a few minutes. No all-order or independent verification is claimed.
"""

import json
import sys
from pathlib import Path

from gmpy2 import mpz
from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'evidence' / 'util'))
from common import CHECKER, ck, cyclotomic_exponent, determinant_order, odd_content, order, rational_pencil, root_lift, vp
from jets import bareiss_rank, first_jet_matrix
from phase import phase_rank


def main():
    args = evidence_parser(__doc__).parse_args()
    first = {
        7: (3**19, 3**19, 3),
        14: (3**132*5**4, 3**132*5**3, 3**4*5),
        21: (3**417*5**18*19**4, 3**417*5**12*19**4, 3**4*5**6),
    }
    for a in (3, 5):
        for n in ((7,) if args.quick else (7,14,21)):
            plus = rational_pencil(n, a, 1)
            minus = rational_pencil(n, a, -1)
            ck(list(minus) == [(-1)**(n+k)*c for k, c in enumerate(plus)], 'both-sign polynomial identity')
            cx, cm = odd_content(plus), odd_content(plus, -a)
            ck(cx == odd_content(minus) and cm == odd_content(minus, -a), 'sign-invariant contents in bank coordinate')
            if a == 3:
                expected_x, generic, surplus = first[n]
                ck(cx == expected_x, 'initial full odd X-content')
                ck(cm == generic*surplus, 'initial full odd M-content surplus')
                ck(cm//cx == (3 if n == 7 else 3**4), 'bank-only substitution contribution')
            if (a,n) == (5,21):
                ck(cx == 3**65*5**417*7**12*13**4 and cm == cx*5**4, 'multiplier-5 exact content control')
            print(json.dumps({'a':a, 'n':n, 'bank_content_ratio':str(cm//cx)}), flush=True)
    if not args.quick:
        for n, primes in [(35, {211:7}), (49, {29:8,71:7})]:
            content = odd_content(rational_pencil(n))
            for p, expected in primes.items():
                ck(vp(content,p) == expected, f'full coefficient content n={n}, p={p}')
                m = order(3,p)
                ck(pow(2,3*m,p) != (-1)**(m+1) % p, 'nonresonant exception')
            print(json.dumps({'n':n, 'exact_content_orders':primes}), flush=True)
    for n,m,ell in [(35,5,1000081),(49,7,1000133)]:
        precision = 40
        modulus = mpz(ell)**precision
        omega = root_lift(m,ell,precision)
        q = (omega+ell) % modulus
        ck(vp((pow(q,m,modulus)-1) % modulus,ell) == 1, 'simple cyclotomic local parameter')
        value, pivots = determinant_order(n,ell,precision,q,7)
        ck(value == cyclotomic_exponent(n,m), 'generic multiplicity upper certificate matches lower bound')
        print(json.dumps({'n':n,'m':m,'ell':ell,'root_residue':int(omega % ell),'local_order':value,'max_pivot':max(pivots)}),flush=True)
    r211, r29 = phase_rank(3,211), phase_rank(3,29)
    ck((r211['hom_zero_modes'],r211['part_zero_modes']) == (0,2), '211 Fourier defect')
    ck(r211['part_zero_coefficients'] == [14,58,1], 'explicit missing-mode polynomial')
    ck((r29['hom_zero_modes'],r29['part_zero_modes']) == (0,0), '29 has no zero-order missing mode')
    for n,p,expected in [(48,29,48),(49,29,48),(50,29,50),(49,71,49)]:
        rows, record = first_jet_matrix(n,p)
        rank, _ = bareiss_rank(rows,p)
        ck(rank == expected, f'formal-X confluent rank n={n}, p={p}')
        record['rank'] = rank
        print(json.dumps(record),flush=True)
    roots = []
    for k in range(1,7):
        q = pow(16,k,29)
        rows, _ = first_jet_matrix(49,29,q_residue=q)
        rank, _ = bareiss_rank(rows,29)
        ck(rank == (48 if k == 1 else 49), 'selected residue-root defect')
        roots.append([q,rank])
    print(json.dumps({'p':29,'n':49,'root_ranks':roots}),flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
