"""Exact author evidence for the full-U all-smooth-weight pair obstruction.

From the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/evidence/main.py

Checks the retained word, both closures, all finite weight remainders and
exact logarithm reductions, plus all-root positive and mixed repairs.
Uses gmpy2, tools.Checker and the retained closed-word/affine helpers.
The two published logarithm theorems are premises, not verified source proofs.
Full coverage only; expect a few minutes and less than 2 GiB. No writes.
"""

import json
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path

import gmpy2 as g

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
sys.path.insert(0, str(HERE.parents[3]/'research/g0_cycles/full_u_weighted_selection/evidence/util'))
from affine_forms import certify
from intervals import CHECKER, require
from model import closed_word, norm, primitive, profile
from weights import check, core


def witness():
    w = tuple(json.loads((HERE/'assets/word.json').read_text()))
    require(all(isinstance(e, int) and e > 0 for e in w), 'positive exponents')
    require((len(w), sum(w)) == (612, 970) and primitive(w), 'primitive exact even-even cell')
    p = profile(w)
    x, S, U = p['x'], p['S'], p['U']
    n, t, a, D, M = p['n'], p['t'], p['a'], p['D'], p['M']
    require(3**t < 2**a < 4**t and gcd(D, 6*M) == 1, 'band and coprime conductors')
    require(1617 < min(x) < 1618 and min(range(n), key=x.__getitem__) == 458, 'minimum and root')
    require(all(v.denominator == D for v in x+S) and D > 1, 'ordinary S absent at every phase')
    require(all(u.denominator == 1 for u in U) and min(map(abs, U)) == 1 and
            max(map(abs, U)) == 1235, 'full nonzero integer U')
    require((min(map(abs, p['h'])), max(map(abs, p['h']))) == (0, 8), 'changing half-height')
    require(S[:t] == S[t:] and U[t:] == [-u for u in U[:t]], 'S periodic and U antiperiodic')
    require(min(p['alpha']) >= 1 and p['alpha'][:t] == p['alpha'][t:] and
            sum(p['alpha'][:t]) == a, 'positive folded clock')
    require(all(2**w[i]*x[(i+1) % n] == 3*x[i]+1 for i in range(n)), 'physical recurrences')
    require(all(v.numerator % 2 and v.denominator % 2 for v in x), 'literal oddness')
    Nl = sum(c*2**q for c, q in zip(p['c'], p['ell']))
    Nr = sum(c*2**q for c, q in zip(p['c'], p['rr']))
    require(Nl+Nr == D*S[0] and Nr-Nl == M*U[0], 'both same-source closures')
    require(all(2**p['alpha'][i]*U[(i+1) % n] ==
                3*U[i]+2**p['ell'][i]-2**p['rr'][i] for i in range(n)), 'all U recurrences')
    R = [g.mpz(v.numerator) for v in x]
    W = [g.mpz(v.numerator) for v in S[:t]]
    V = list(map(core, W))
    barS = [F(int(v), D) for v in V]
    require(x[37]-x[343] == -6 and barS[1]-2*barS[2] == -3, 'norm-one boundaries')
    check(R, D, 21, 70, 'physical')
    check(V, D, 27, 71, 'normalized S')
    q1, q2 = 2**3*3**9, 2**9*3**12
    positive = {156: F(2, q1), 144: F(1, q1), 455: F(1, q1)}
    mixed = {462: F(216, q2), 195: F(1, q2), 501: F(1, q2)}
    require(W[195]//V[195] == 216 and p['h'][195] == 0, 'mixed S conversion')
    require(0 < norm(2*x[156]+x[144]+x[455]) < F(113, 200), 'positive three-point repair')
    require(0 < norm(x[462]+barS[195]) < F(17, 500), 'mixed point-type repair')
    certify(w, [positive], g.mpq(283, 500), 4, require)
    certify(w, [mixed], g.mpq(17, 500), 4, require)
    print('Both repair families cover all four surviving minimum roots.', flush=True)


def controls():
    for multiplier, forcing, start, w in (
        (3, -1, 1, (1,)), (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 1, (1, 4)), (5, 1, 13, (1, 1, 5)), (5, 1, 17, (1, 3, 3)),
    ):
        x = closed_word(w, multiplier, forcing)
        require(x[0] == start and all(z > 0 and z.denominator == 1 for z in x), 'native integer cycle')
        for u in x:
            for v in x:
                for weight in (F(1, 6), F(2, 3), 1, 2, 3, 32):
                    if multiplier == 5:
                        weight = F(1, 10) if weight == F(1, 6) else 1
                    for sign in (1, -1):
                        z = u-sign*weight*v
                        if z:
                            require(norm(z, (2, multiplier)) >= 1, 'native integer norm lower bound')
    require(norm(F(37, 5)-F(29, 5)) < 1, 'positive rational detector control')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    witness()
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
