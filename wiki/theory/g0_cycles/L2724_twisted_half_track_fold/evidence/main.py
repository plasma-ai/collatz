"""Author finite seam check for L2724; universal proof is in _proof.md.

From repository root run uv run --no-sync python -O followed by this path.
Reads assets/word.json and the retained research model, uses exact Fractions,
Checker/parser, checks all 16 rotations, writes nothing. Under 1s/128 MiB.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]/'research/g0_cycles/full_u_weighted_selection/evidence/util'))
from model import profile, wrapped_word

CHECKER = Checker(quiet=True)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ValueError(message)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    w = tuple(json.loads((HERE/'assets/word.json').read_text()))
    need(w == (1,1,1,2,1,1,1,2,3,2,1,3,3,2,2,2), 'exact finite input')
    for rotation in range(len(w)):
        p = profile(w[rotation:]+w[:rotation])
        e, t, alpha = p['w'], p['t'], p['alpha']
        ell, rr, h = p['ell'], p['rr'], p['h']
        need(min(alpha) >= 1 and alpha[:t] == alpha[t:] and sum(alpha[:t]) == p['a'], 'folded clock')
        need(ell[t:] == rr[:t] and rr[t:] == ell[:t], 'tracks exchange')
        le, re = wrapped_word(alpha,ell[:t]), wrapped_word(alpha,rr[:t])
        need(le == e[:t-1]+(e[t-1]-h[0],), 'ell seam formula')
        need(re == e[t:-1]+(e[-1]+h[0],), 'r seam formula')
        need(min(le) >= 1 or min(re) >= 1, 'at least one legal wrap')
        need(min(wrapped_word(alpha,[0]*t)) >= 1 and
             min(wrapped_word(alpha,[abs(z) for z in h[:t]])) >= 1, 'folded endpoints legal')
        Nl = sum(c*2**q for c,q in zip(p['c'],ell))
        Nr = sum(c*2**q for c,q in zip(p['c'],rr))
        need(Nl+Nr == p['D']*p['S'][0] and Nr-Nl == p['M']*p['U'][0], 'same-source identities')
        need(all(u.denominator == 1 for u in p['U']), 'full U')
        need(all(s.denominator == 893 for s in p['S']), 'missing ordinary S')
        if rotation == 0:
            need(h[0] == -4 and re == (3,2,1,3,3,2,2,-2), 'explicit illegal wrap')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
