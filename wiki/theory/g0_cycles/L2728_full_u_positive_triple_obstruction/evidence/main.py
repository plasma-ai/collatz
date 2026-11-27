"""Exact author evidence for the full-U positive-triple obstruction.

From repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2728_full_u_positive_triple_obstruction/evidence/main.py

Reads assets/word.json. Reconstructs all phases by independent cyclic sums,
checks the source scope and conductors, exhausts 2,218,920 presentations,
compares a separate complete residue decision, and checks three mixed forms
at every surviving minimum root. Native sign/multiplier controls remain
integral. Exact integers/Fractions, gmpy2 and retained corpus helpers;
under a minute and 512 MiB. No writes or independent-tier assertion.
"""

import json
import sys
from fractions import Fraction as F
from pathlib import Path

import gmpy2 as g
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]/'research/g0_cycles/full_u_weighted_selection/evidence/util'))
from model import closed_word, norm, primitive, profile
from affine_forms import certify
from continuations import triple_hit

CHECKER = Checker(quiet=True)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ValueError(message)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    w = tuple(json.loads((HERE/'assets/word.json').read_text()))
    p = profile(w)
    D = p['D']
    need((p['t'], p['a']) == (82, 130) and primitive(w), 'cell and primitivity')
    need(3**82 < 2**130 < 4**82 and min(w) > 0 and all(e % 2 for e in w), 'positive band and odd exponents')
    need(D == 30850002954640544008749537869623167415, 'half conductor')
    minimum = F(3578999951926363639402128982540163585609, D)
    need(min(p['x']) == minimum and 116 < minimum < 117, 'exact minimum')
    need(all(x.denominator == D for x in p['x']), 'full physical conductor')
    need(all(u.denominator == 1 for u in p['U']) and all(s.denominator > 1 for s in p['S']),
         'full U present and ordinary S absent')
    need(set(map(abs, p['h'])) == {2, 4, 6, 8, 10, 12}, 'changing height set')
    need(all(2**w[i]*p['x'][(i+1) % len(w)] == 3*p['x'][i]+1 for i in range(len(w))),
         'literal unit recurrence')
    R = [g.mpz(x*D) for x in p['x']]
    need(len({int(z % 3) for z in R}) == 1 and R[0] % 3, 'common nonzero ternary residue')
    best, count, divisible3 = None, 0, False
    for i, x in enumerate(R):
        for j, y in enumerate(R):
            for k in range(j, len(R)):
                z = 2*x+y+R[k]
                divisible3 |= z % 3 == 0
                v2 = int(g.bit_scan1(z))
                row = (int(z >> v2), i, j, k, v2)
                if best is None or row < best:
                    best = row
                count += 1
    need(not divisible3 and count == 2218920, 'complete positive-triple presentation coverage')
    need(best == (42777368376730355897641146245439327763, 109, 121, 129, 19)
         and best[0] > D, 'exact strict positive-family obstruction')
    need(triple_hit(R, D, need) is None, 'independent complete residue decision')
    forms = [{48: F(9, 2**17), 55: F(-1, 2**17), 137: F(-16, 2**17)},
             {48: F(9, 2**18), 54: F(-1, 2**18), 136: F(-16, 2**18)},
             {54: F(1, 2**18), 136: F(16, 2**18), 103: F(-9, 2**18)}]
    need(p['S'][55] == p['x'][55]+16*p['x'][137]
         and p['S'][54] == p['x'][54]+16*p['x'][136], 'mixed S identifications')
    rows = certify(w, forms, g.mpq(3, 1000), 6, need)
    need([r for r, _, _ in rows] == [27, 28, 45, 82, 136, 137], 'all surviving roots')
    for multiplier, forcing, word in ((3, -1, (1, 2)), (3, -1, (1, 1, 1, 2, 1, 1, 4)),
                                     (5, 1, (1, 4)), (5, 1, (1, 1, 5)), (5, 1, (1, 3, 3))):
        xs = closed_word(word, multiplier, forcing)
        need(all(x > 0 and x.denominator == 1 for x in xs), 'native ordinary positive cycle')
        need(all(norm(2*x+y+z, (2, multiplier)) >= 1 for x in xs for y in xs for z in xs),
             'native positive forms retain integer norm lower bound')
    print('Full-U positive-triple obstruction and all-root mixed repairs passed.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
