"""Exact author evidence for L12434, using full literal trajectory witnesses.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/evidence/main.py

Runtime below one second. Integer and rational arithmetic only; reads the
relative assets/trajectories.json. Replays source 719 and every power exit
1<=F<=26, verifies their charges and the ordinary merger, and replays all
four control cycles. The proof supplies the all-clock exponent reduction;
no untested convergence assertion, external theorem or search cache is used.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def replay(row):
    x = row['start']
    odd = 0
    for ch in row['word']:
        if x == 1 or ch not in 'OE' or (x & 1) != (ch == 'O'):
            return False
        odd += ch == 'O'
        x = (3*x+1)//2 if ch == 'O' else x//2
    return x == 1 and row['clock'] == len(row['word']) and row['odd'] == odd


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    data = json.loads((Path(__file__).resolve().parent/'assets/trajectories.json').read_text())
    source = data['source']
    checker.check('source_literal_word', replay(source) and source['start'] == 719
                  and source['clock'] == 35 and source['odd'] == 16)
    checker.check('source_charge', 2*6-source['clock']+2*source['odd'] == 9)
    rows = data['power_exits']
    checker.check('complete_exponent_domain', [r['F'] for r in rows] == list(range(1, 27)))
    checker.check('all_power_exit_words', all(r['start'] == 3**r['F']-1 and replay(r) for r in rows))
    expected = [1, 1, 2, 2, 16, 16, 6, 6, 8, 8, 23, 23, 23, 23,
                18, 18, 33, 33, 25, 25, 45, 45, 72, 72, 67, 67]
    charges = [2*r['F']-r['clock']+2*r['odd'] for r in rows]
    checker.check('complete_charge_exclusion', charges == expected and 9 not in charges)
    checker.check('finite_bound_inequality', Fraction(4, 3)**27 > 2**9)
    checker.check('canonical_price_and_source_prefix', 320 % 2 == 2 % 2 == 0
                  and 320 % 3 != 0 and 2 % 3 != 0 and 2 < 320
                  and (3*319+1)//2 == 479 and (3*479+1)//2 == 719)
    checker.check('donor_literal_word', (3*1+1)//2 == 2 and 2//2 == 1)
    lead = 2*3**22-3*2**35
    constant = 2*(2**35-3**22)+2**35
    checker.check('nonzero_numeric_cancellation', lead != 0 and constant != 0 and lead+constant == 0)
    x, numerator, odd = 719, -9, 0
    first = None
    for i in range(36):
        if numerator >= 0 and first is None:
            first = (i, numerator, odd)
        if x & 1:
            x = (3*x+1)//2
            numerator *= 3
            odd += 1
        else:
            x //= 2
            numerator += 1 << i
    checker.check('positive_carry_not_eventual_admissible_membership', first == (21, 883261, 11))
    # The adjacent-exponent shooting quantity is not monotone.
    counts = []
    endpoints = []
    for f in (14, 15):
        x, odd = 3**f-1, 0
        for _ in range(6):
            odd += x & 1
            x = (3*x+1)//2 if x & 1 else x//2
        counts.append(odd)
        endpoints.append(x)
    checker.check('adjacent_shooting_reversal', counts == [3, 1]
                  and endpoints == [2017817, 672605]
                  and 14+counts[0] > 15+counts[1])
    for m, kappa, seed, length in ((3, -1, 5, 3), (3, -1, 17, 11),
                                   (5, 1, 13, 7), (5, 1, 17, 7)):
        x, seen, good = seed, [], True
        for _ in range(length):
            seen.append(x)
            h = x+1
            y = (m*x+kappa)//2 if x & 1 else x//2
            shifted = Fraction(m*h+kappa+2-m, 2) if x & 1 else Fraction(h+1, 2)
            good = good and shifted == y+1
            x = y
        checker.check(f'control_{m}_{kappa}_{seed}', good and x == seed
                      and len(set(seen)) == length and 1 not in seen)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
