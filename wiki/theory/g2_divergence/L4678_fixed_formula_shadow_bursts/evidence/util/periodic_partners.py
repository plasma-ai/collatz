"""Same-density periodic-shadow first tests, with exact lattice guards.

The only excluded objects are stated finite-period shadow partners. These
tests are not integer-divergence tests or an arbitrary-continuation theorem.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from math import gcd
import sys, json
from common import ASSETS, OUTPUT, require
from core import E, depthword, A
from families import inverse_word, orbit_cycle
P = depthword([(d, 1) for d in (4, 2, 3, 2, 4)])

def cycle(w):
    return F(E(w), 2 ** len(w) - 3 ** sum(w)) - 1

def modpow3(M):
    seen = {}
    v = 1
    while v not in seen:
        seen[v] = len(seen)
        v = 3 * v % M
    require(v == 1, 'periodic_partners.py: obligation 25')
    return seen

def examine(w, max_mult):
    L, O = (len(w), sum(w))
    M = 3 ** O - 2 ** L
    Ew = E(w)
    pows = modpow3(M)
    rr = cycle(w)
    nstar = inverse_word(rr, P)
    base = A * (nstar + 1) - F(9, 4)
    input_scaled = M * nstar
    input_residue = input_scaled.numerator * pow(input_scaled.denominator, -1, M) % M
    output_scaled = M * base
    output_residue = output_scaled.numerator * pow(output_scaled.denominator, -1, M) % M
    require(gcd(input_residue, M) == 1, 'periodic_partners.py: obligation 37')
    require(output_residue == 43 * pow(64, -1, M) * input_residue % M, 'periodic_partners.py: obligation 38')
    out = []
    for k in range(1, max_mult + 1):
        Mbig = 3 ** (O * k) - 2 ** (L * k)
        Q = Mbig // M
        tested = den_survive = 0
        partners = []
        for zeros in combinations(range(L * k), (L - O) * k):
            v = [1] * (L * k)
            for j in zeros:
                v[j] = 0
            Ev = E(v)
            tested += 1
            if Ev % Q:
                continue
            den_survive += 1
            ee = Ev // Q
            valid = [de for power, de in pows.items() if (43 * Ew * power - 64 * ee) % M == 0]
            if valid:
                de = valid[0]
                if de > len(pows) // 2:
                    de -= len(pows)
                bb = (A * F(3) ** de * Ew - ee) / M
                require((64 * 3 ** max(0, -de) * bb).denominator == 1, 'periodic_partners.py: obligation 55')
                partners.append(dict(word=''.join(map(str, v)), delta=de, b=str(bb), q_y=str(-F(ee, M) - 1)))
        out.append(dict(mult=k, tested=tested, den_survive=den_survive, partners=partners))
        print('period', L, O, k, tested, den_survive, 'partners', len(partners), partners[:2], flush=True)
    require(2 in pows and 43 not in pows, 'periodic_partners.py: obligation 59')
    common = dict(order3=len(pows), two_is_power3=pows[2], forty_three_is_power3=None, input_residue=input_residue, output_residue=output_residue)
    return dict(L=L, O=O, M=M, order3=len(pows), input_shadow=str(rr), nstar=str(nstar), base=str(base), rows=out, modular_common_future_obstruction=common)

def main():
    ans = dict(tail224=examine(depthword([(2, 1), (2, 1), (4, 1)]), 2), fast8=examine([1] * 8 + [0], 4))
    require(all(not r['partners'] for item in ans.values() for r in item['rows']),
            'no partners on the full declared finite domains')
    require(ans['tail224']['rows'][1]['den_survive'] == 165
            and all(r['den_survive'] == 9 for r in ans['fast8']['rows']),
            'denominator survival counts')
    require([(item['order3'], item['modular_common_future_obstruction']['two_is_power3'])
             for item in ans.values()] == [(376, 240), (1441, 161)], 'exact modular group data')
    (OUTPUT / 'periodic_partners.json').write_text(json.dumps(ans, indent=2) + '\n')
if __name__ == '__main__':
    main()
