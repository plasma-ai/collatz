"""Finite author evidence for L11055's conditional block exclusion.

From repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L11055_bounded_spread_block_exclusion/evidence/main.py

Reads L2729's literal anticycle by its corpus path. Checks all U edges,
both physical prefix coefficient lists, both S maps, the complete positive
one- and three-block base, and exact proof constants. Exact integers and
Fractions; under a minute, 256 MiB, no writes. The infinite context proof
and the author minimum premises are not verified by this finite driver.
"""

import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ValueError(message)


def block(states, alpha, padding):
    ss = [states[0]] * padding + states
    aa = [1] * padding + alpha
    p, q, r = 1, 0, 1
    cx, cy = F(1, 2), F(1, 32)
    coefficients = [cx, cy]
    for (h, u), (hh, uu), a in zip(ss, ss[1:], aa):
        e = a + max(-hh, 0) - max(-h, 0)
        ee = a + max(hh, 0) - max(h, 0)
        need(e >= 1 and ee >= 1, 'positive physical exponents')
        need(2**a * uu == 3*u + 2**max(-h, 0) - 2**max(h, 0),
             'same-source integer U edge')
        cx, cy = 3*cx/2**e, 3*cy/2**ee
        coefficients.extend([cx, cy])
        p, q, r = 3*p, 3*q + (1 + 2**abs(h))*r, 2**a*r
    return (p, q, r), min(coefficients)


def closed_numerator(order, blocks):
    p, q, r = 1, 0, 1
    for bit in order:
        pp, qq, rr = blocks[bit]
        p, q, r = pp*p, pp*q + qq*r, rr*r
    return q, r-p


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    source = HERE.parents[1] / 'L2729_one_exception_s_conductor/evidence/assets/anticycle.json'
    raw = json.loads(source.read_text())
    states, alpha = [tuple(s) for s in raw['states']], raw['alpha']
    need(len(states) == 17 and len(alpha) == 16 and sum(alpha) == 32,
         'complete literal anticycle input')
    need(states[0] == (4, 15) and states[-1] == (-4, -15),
         'exact paired boundary states')
    A, low_A = block(states, alpha, 11)
    B, low_B = block(states, alpha, 12)
    p, q, r = A
    P, Q, R = B
    need(A == (3**27, 265188496472939, 2**43), 'literal A map')
    need(B == (3**28, 660012150190657, 2**44), 'literal B map')
    need(low_A == F(3**27, 2**48) and low_B == F(1, 32),
         'least coefficients across every prefix and both strands')
    need(low_A > F(1, 64) and low_B > F(1, 64), 'uniform physical prefix bound')
    positive = []
    for J in (1, 3):
        for order in product((0, 1), repeat=J):
            numerator, denominator = closed_numerator(order, (A, B))
            if denominator <= 0:
                continue
            need(numerator % denominator != 0, 'finite-base S closure is nonordinary')
            positive.append(order)
    need(positive == [(0,), (0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0)],
         'complete positive one- and three-block finite base')
    need(226*(r-p) < q < 227*(r-p), 'nonintegral A fixed point')
    need(2*r**3 > 3*p**3 and 2*r**2 < 3*p**2, 'mechanical slope sector')
    need(q*R < Q*r and 4*Q*r < 5*q*R, 'mechanical spread constants')
    need(3**27 > 2**42, 'two-sided divisor exponent')
    need(81 > 61 and 221*32765 > 55465, 'finite and infinite exponent comparisons')
    print('L11055 finite block data, prefix bounds and complete small base passed.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
