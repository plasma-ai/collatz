"""Author checks for quotient tours and the exact S-conductor swap formula.

From the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2727_quotient_tours_and_s_conductor/evidence/main.py

Reads two small complete words and L2726's word by its corpus path. Checks
every adjacent closed-block swap of the latter, full lifted recurrences,
the exact numerator difference and named conductor losses. General tour and
commutator assertions are proved in prose. Standard library, tools.Checker,
and retained closed-word helpers; expect under two minutes and 512 MiB.
No files written, no independent review or ordinary-source supplier.
"""

import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
sys.path.insert(0, str(HERE.parents[3]/'research/g0_cycles/full_u_weighted_selection/evidence/util'))
from model import primitive, profile, rho
from tours import canonical, edges, lift, numerator, word

CHECKER = Checker(quiet=True)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ValueError(message)


def setup(w):
    p = profile(w)
    need(all(u.denominator == 1 and u for u in p['U']), 'full nonzero U input')
    t = p['t']
    states = list(zip(p['h'][:t+1], map(int, p['U'][:t+1])))
    alpha = p['alpha'][:t]
    need(word(states, alpha) == w, 'physical word reconstructed')
    need(numerator(states, alpha) == p['D']*p['S'][0], 'S numerator reconstructed')
    return p, states, alpha


def swap(w, p, states, alpha, visits):
    i, j, k = visits
    es = edges(states, alpha)
    changed = es[:i]+es[j:k]+es[i:j]+es[k:]
    ss, aa = lift(changed, states[0], need)
    nw = word(ss, aa)
    t, D = p['t'], p['D']
    need(Counter(changed) == Counter(es), 'exact edge multiset retained')
    need(len(nw) == len(w) and sum(nw) == sum(w) and min(nw) > 0, 'physical totals and legality')
    need(sorted(abs(h) for h, _ in ss[:-1]) == sorted(abs(h) for h, _ in states[:-1]),
         'absolute height multiset retained')
    for q, a in enumerate(aa):
        h, u = ss[q]
        need(2**a*ss[q+1][1] == 3*u+2**max(-h, 0)-2**max(h, 0), 'full lifted U equation')
    na, nb = numerator(states, alpha, i, j), numerator(states, alpha, j, k)
    da, db = 2**sum(alpha[i:j])-3**(j-i), 2**sum(alpha[j:k])-3**(k-j)
    C = db*na-da*nb
    old, new = numerator(states, alpha), numerator(ss, aa)
    need(new-old == 3**(t-k)*2**sum(alpha[:i])*C, 'exact commutator formula')
    need((nw == w) == (C == 0), 'zero commutator gives the identical word')
    # An independent full-word numerator fixes x0; U and S then reconstruct it.
    x0 = F(rho(nw), (2**sum(aa)-3**t)*(2**sum(aa)+3**t))
    need(x0 == (F(new, D)+ss[0][1])/2**(max(-ss[0][0], 0)+1), 'direct closed source reconstruction')
    return C, gcd(old, D), gcd(new, D), nw


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    small = json.loads((HERE/'assets/small_swaps.json').read_text())
    need(len(small) == 2, 'both small controls present')
    for row in small:
        w = tuple(row['word'])
        p, states, alpha = setup(w)
        C, old, new, nw = swap(w, p, states, alpha, row['visits'])
        expected = (-4464, 419, 1) if len(w) == 34 else (62256, 32435, 1)
        need((C, old, new) == expected, 'named small conductor loss')
        need(primitive(w) and primitive(nw), 'small input and output primitive')
    path = HERE.parents[1]/'L2726_full_u_all_weighted_pair_obstruction/evidence/assets/word.json'
    w = tuple(json.loads(path.read_text()))
    p, states, alpha = setup(w)
    places = defaultdict(list)
    for i, st in enumerate(states):
        places[canonical(st)[0]].append(i)
    total = zero = below = 0
    for visits in places.values():
        for ijk in combinations(visits, 3):
            C, old, new, nw = swap(w, p, states, alpha, ijk)
            total += 1
            zero += C == 0
            below += 0 < abs(C) < p['D']
            if ijk == (98, 107, 235):
                need(old == 1 and new == 929, 'large-word conductor gain, reversible loss')
                need(C == -1458046378193361087507385155342420140340502852497556163114355389529960,
                     'displayed large commutator')
                after = profile(nw)
                need(primitive(nw) and min(after['x']) > 3 and min(p['x']) > 3,
                     'both large words primitive with minimum above three')
                need(all(u.denominator == 1 for u in after['U']), 'direct full-U replay after swap')
    need((total, zero, below) == (242, 55, 187), 'complete adjacent-return swap coverage')
    print('Exact S commutators and conductor-changing full-U controls passed.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
