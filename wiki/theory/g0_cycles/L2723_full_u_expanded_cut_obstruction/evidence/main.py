"""Exact author evidence for L2723.

From repository root: uv run --no-sync python -O followed by this path.
Reads assets/word.json; direct closed sums, all four pair families, repairs,
both same-source closures and native integer controls. Standard library,
tools.Checker, and the retained full_u_weighted_selection model. Under one
minute and 512 MiB, no writes, no uniform or weighted-tail coverage.
"""

import json
import sys
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]/'research/g0_cycles/full_u_weighted_selection/evidence/util'))
from model import closed_word, minimum_pair, norm, primitive, profile

CHECKER = Checker(quiet=True)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ValueError(message)


def witness():
    w = tuple(json.loads((HERE/'assets/word.json').read_text()))
    need(all(isinstance(e, int) and e >= 1 for e in w), 'positive exponents')
    need((len(w), sum(w)) == (612, 970) and primitive(w), 'primitive exact cell')
    p = profile(w)
    x, P, S, U = p['x'], p['P'], p['S'], p['U']
    n, t, a, D, M = p['n'], p['t'], p['a'], p['D'], p['M']
    need(3**t < 2**a < 4**t and gcd(D, 6*M) == 1, 'slope band and coprime conductors')
    need(len(set(x)) == n and 4394 < min(x) < 4395, 'distinct phases and strict minimum')
    need(min(range(n), key=x.__getitem__) == 520, 'minimum root')
    need(all(z.denominator == D for z in x+S) and D > 1, 'exact missing ordinary conductor')
    need(all(z.numerator % 2 and z.denominator % 2 for z in x), 'literal oddness')
    need(all(2**w[i]*x[(i+1) % n] == 3*x[i]+1 for i in range(n)), 'every physical recurrence')
    need((min(map(abs,p['h'])), max(map(abs,p['h']))) == (0,9), 'changing absolute height')
    need(all(u.denominator == 1 for u in U) and max(map(abs,U)) == 1451, 'full U and its maximum')
    need(S[:t] == S[t:] and U[t:] == [-u for u in U[:t]], 'periodic S and antiperiodic U')
    alpha = p['alpha']
    need(min(alpha) >= 1 and alpha[:t] == alpha[t:] and sum(alpha[:t]) == a, 'folded clock')
    Nl = sum(c*2**q for c,q in zip(p['c'],p['ell']))
    Nr = sum(c*2**q for c,q in zip(p['c'],p['rr']))
    need(Nl+Nr == D*S[0] and Nr-Nl == M*U[0], 'both same-source closure identities')
    need(all(2**alpha[i]*U[(i+1) % n] == 3*U[i]+2**p['ell'][i]-2**p['rr'][i]
             for i in range(n)), 'every U equation')
    xp, xc = minimum_pair(x)
    pp, pc = minimum_pair(P)
    sp, sc = minimum_pair(S[:t])
    plus, plusc = minimum_pair(x, plus=True)
    need(xc == comb(n,2) and xp[0] == 1, 'all physical differences')
    need(pc > 0 and pp[0] == 1, 'all nonzero P differences')
    need(sc > 0 and sp[0] > 7, 'all nonzero S differences')
    need(plusc == n*(n+1)//2 and plus[0] > 1, 'all positive pairs including diagonals')
    need(x[53]-x[359] == -2 and norm(P[4]-P[310]) == 1, 'named norm-one pairs')
    need(sp[1:] == (50,136) and plus[1:] == (92,506), 'named larger minima')
    c1, c2 = x[372]-2*x[225], S[61]-3*S[219]
    c3 = 2*x[520]+x[512]+x[355]
    need(0 < norm(c1) < F(1,3), 'weighted physical repair')
    need(c2 == F(128,243)*c1 and norm(c2) == norm(c1), 'smooth-equivalent S repair')
    need(0 < norm(c3) < F(1,2), 'positive three-point repair')
    print('Complete expanded-family obstruction and strict repairs passed.')


def controls():
    for multiplier, forcing, start, w in (
        (3, -1, 5, (1,2)), (3, -1, 17, (1,1,1,2,1,1,4)),
        (5, 1, 13, (1,1,5)), (5, 1, 17, (1,3,3)),
    ):
        x = closed_word(w, multiplier, forcing)
        need(x[0] == start and all(z > 0 and z.denominator == 1 for z in x), 'native integer cycle')
        need(all(2**w[i]*x[(i+1) % len(w)] == multiplier*x[i]+forcing
                 for i in range(len(w))), 'native exact recurrence')
        for u in x:
            for v in x:
                for weight in (1,2,3,4,32):
                    for sign in (-1,1):
                        z = u+sign*weight*v
                        if z:
                            need(norm(z,(2,multiplier)) >= 1, 'integer cut preserved')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    witness()
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
