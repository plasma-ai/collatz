"""Exact proof ingredients for the subcritical side-clock distribution.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/evidence/main.py

Both modes check exponent certificates, binomial bounds through length 80,
the full actual integer parity bijection through length 13, and the
multiplier-five failure at length 40. Standard library and tools only;
integer/rational arithmetic, normally below one second, no stored outputs.
The infinite distribution and moment theorem requires the written proof.
"""

from fractions import Fraction
from math import comb
import sys

from tools import Checker, evidence_parser


def main():
    evidence_parser('Exact subcritical exponents; both modes are complete.').parse_args()
    check = Checker()
    alpha = Fraction(999, 1000)
    p = Fraction(1999, 2000)
    check.check('integer certificates for rare heads, compression, and short clocks',
                5**40 < 2**55 * 3**24 and 3**24 < 2**39 and 3**5 < 2**8)
    check.check('both counting exponents are strictly subcritical',
                1 - Fraction(1, 25 * 40) == alpha
                and Fraction(128, 125) * Fraction(39, 40)
                == Fraction(624, 625) < alpha)
    check.check('exact moment constants including the linear total mass',
                32*p/(p-alpha) == 63968 < 2**16
                and 32/(1-alpha) == 32000)
    counts = {}
    for k in range(1, 81):
        counts[k] = sum(comb(k, a) for a in range(k+1) if 3**a >= 2**k)
    check.check('all endpoint-expanding word counts through length 80',
                all(count**40 <= 2**(39*k) for k, count in counts.items()))
    bijections, integer_counts = True, True
    for k in range(1, 14):
        words = set()
        expanding = 0
        for y in range(1, 2**k+1):
            x, count, bits = y, 0, []
            for _ in range(k):
                bit = x & 1
                bits.append(bit)
                count += bit
                x = (3*x+1)//2 if bit else x//2
            words.add(tuple(bits))
            expanding += 3**count >= 2**k
        bijections &= len(words) == 2**k
        integer_counts &= expanding == counts[k]
    check.check('actual positive residues give every binary word through length 13',
                bijections and integer_counts)
    five = sum(comb(40, a) for a in range(41) if 5**a >= 2**40)
    check.check('the corresponding five-map rare-prefix premise is false',
                five > 2**39)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
