"""Four-phase certificates for the clock-selected retained seed.

This is only reconstruction of an already selected and closed target; the
source-clock search, not Bezout, is the selection mechanism.
"""
import itertools
import json
from fractions import Fraction as F
from math import gcd

from quotient_recovery import cycle, require


def egcd(a, b):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, s, t = egcd(b, a % b)
    return g, t, s - (a // b) * t


def four_relation(ns, target):
    best = None
    for ids in itertools.combinations(range(len(ns)), 4):
        n0, n1, n2, n3 = [ns[i] for i in ids]
        a, b, d, rhs = n1 - n0, n2 - n0, n3 - n0, target - n0
        g, s, t = egcd(a, b)
        for c3 in range(-32, 33):
            if c3 == 0 or (rhs - c3 * d) % g:
                continue
            c1, c2 = s * ((rhs - c3 * d) // g), t * ((rhs - c3 * d) // g)
            da, db = b // g, -a // g
            guesses = {0}
            for v, step in [(c1, da), (c2, db), (1-c1-c2-c3, -da-db)]:
                if step:
                    center = -v // step
                    guesses.update(range(center - 3, center + 4))
            for z in guesses:
                aa, bb = c1 + z * da, c2 + z * db
                cc = 1 - aa - bb - c3
                cs = (cc, aa, bb, c3)
                if 0 in cs:
                    continue
                score = (max(map(abs, cs)), sum(map(abs, cs)))
                if best is None or score < best[0]:
                    best = (score, ids, cs)
    require(best is not None, 'four-support reconstruction exists')
    score, ids, cs = best
    require(sum(cs) == 1 and sum(c * ns[i] for c, i in zip(cs, ids)) == target,
            'exact mass-one four-source relation')
    return {'indices': ids, 'coefficients': cs, 'coefficient_max': score[0]}


def main():
    w = (1,) * 12 + (2, 3, 7)
    xs = cycle(w)
    q = xs[0].denominator
    ns = [int(x*q) for x in xs]
    target = F(131,13)
    r = four_relation(ns, int(target*q))
    r.update({'source_word': w, 'source_q': q, 'seed': str(target),
              'source_values': [str(xs[i]) for i in r['indices']]})
    print(json.dumps(r, indent=2))


if __name__ == '__main__':
    main()
