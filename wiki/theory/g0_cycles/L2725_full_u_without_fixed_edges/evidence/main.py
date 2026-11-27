"""Exact author evidence for L2725, with complete cyclic edge coverage.

From repository root: uv run --no-sync python -O followed by this path.
Reads assets/word.json; direct rational sums and exact state comparisons.
Uses standard library, Checker/parser and the retained research model.
Under one minute/512 MiB, writes nothing, no universal coverage claim.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]/'research/g0_cycles/full_u_weighted_selection/evidence/util'))
from model import minimum_pair, primitive, profile

CHECKER = Checker(quiet=True)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ValueError(message)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    w = tuple(json.loads((HERE/'assets/word.json').read_text()))
    need(all(isinstance(e,int) and e >= 1 for e in w), 'positive exponents')
    need((len(w),sum(w)) == (612,970) and primitive(w), 'primitive exact cell')
    p = profile(w)
    n,t,a,D = p['n'],p['t'],p['a'],p['D']
    x,U,S,h,alpha = p['x'],p['U'],p['S'],p['h'],p['alpha']
    need(3**t < 2**a < 4**t, 'positive slope band')
    need(5459 < min(x) < 5460 and len(set(x)) == n, 'minimum and distinct phases')
    need(all(z.denominator == D for z in x+S) and D > 1, 'missing ordinary conductor')
    need(all(u.denominator == 1 for u in U), 'full U')
    need(all(z.numerator % 2 and z.denominator % 2 for z in x), 'literal oddness')
    need(len(set(map(abs,h))) > 1, 'changing absolute height')
    need(S[:t] == S[t:] and U[t:] == [-u for u in U[:t]], 'both seam types')
    need(min(alpha) >= 1 and alpha[:t] == alpha[t:] and sum(alpha[:t]) == a, 'folded clock')
    for i,e in enumerate(w):
        j = (i+1) % n
        need(2**e*x[j] == 3*x[i]+1, 'physical recurrence')
        need(2**alpha[i]*U[j] == 3*U[i]+2**p['ell'][i]-2**p['rr'][i], 'U recurrence')
        need((h[i],U[i]) != (h[j],U[j]), 'no fixed edge')
    Nl = sum(c*2**q for c,q in zip(p['c'],p['ell']))
    Nr = sum(c*2**q for c,q in zip(p['c'],p['rr']))
    need(Nl+Nr == D*S[0] and Nr-Nl == p['M']*U[0], 'both same-source closure identities')
    best,count = minimum_pair(x)
    need(count == n*(n-1)//2 and 0 < best[0] < 1, 'a physical cut still exists')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
