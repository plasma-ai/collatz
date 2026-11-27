"""Uniform finite-prefix bounds and the first test of source-bit credit.

The residue test uses actual positive integers beyond their last binary digit.
It refutes an instantaneous new-bit payment, not a stored source-dependent
amortized budget or a cofinal theorem.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from body_arithmetic import need, orbit
from departure_debt import v2, native_content, word_affine, finish


def symbolic_bounds():
    K, P, q = 64, 16, 16
    rho0 = F(8, 9)**K
    C0 = 4*(1-rho0)
    word = 'EEECEEC'
    offsets = [136, 204, 306, 459, 172, 258, 387]
    box = [(a, b) for a in range(1, P+1) for b in range(-P, P+1)
           if gcd(a, b) == 1]
    early, later = [], []
    for s in range(2, 14):
        pref = (word*2)[:s]
        a, E, two = word_affine(pref)
        rho = rho0*F(two, a)
        largest, best, old = F(0), None, []
        for al, be in box:
            D2 = 115*be-offsets[s % 7]*al
            D3 = two*be+al*(E-4*a)
            need(D2 != 0 and abs(D2) < 2**(7*4-s), 'four new blocks suffice for exact v2')
            if D3 == 0:
                old.append([al, be])
                continue
            need(abs(D3) < 3**(2*K+pref.count('E')), 'old prefix supplies exact v3')
            native, _ = native_content(D3, 3, 2*K+pref.count('E'))
            denominator = (1+C0)*al-rho*abs(be)
            need(denominator > 0, 'full original denominator lower bound')
            bound = rho*2**v2(D2)*native/denominator
            if bound > largest:
                largest, best = bound, [al, be]
        need(q*largest < 1 and len(old) <= 1, 'all early alternative rows excluded even at q16')
        early.append({'s': s, 'old_ray': old, 'max_alternative_Q_upper': str(largest),
                      'maximizer': best})
    # j>=2 only makes the following price bound smaller; j<=J-3 supplies
    # enough future binary precision at every phase.
    for s in range(7):
        a, E, two = word_affine(word[:s])
        rho = rho0*F(128, 243)**2*F(two, a)
        Dmax = (115+offsets[s])*P
        need(Dmax < 3**(10+word[:s].count('E')), 'exact native valuation at j>=2')
        need(Dmax < 2**(21-s), 'exact binary valuation through j<=J-3')
        lower = 1+C0-rho*P
        bound = rho*(115*P+offsets[s])/lower
        need(lower > 0 and q*bound < 1, 'every nonperiod ray excluded at every interior phase')
        need(115 > P, 'period ray itself is outside the stated box')
        later.append({'phase': s, 'native_Q_upper': str(bound)})
    return {'K': K, 'P': P, 'q': q, 'early_phases': early, 'interior_phases': later,
            'scope': 'J>=5; at departure s=2 at most old ray; no box ray from s=3 through 7J-15'}


def bit_tests():
    path = Path(__file__).resolve().parent.parent/'output'/'departure_debt.json'
    inputs = json.loads(path.read_text())
    reports = []
    for rec in inputs:
        z, t0, t1 = rec['source_z'], rec['source_bits'], rec['first_pair_any_cut']
        need(t1 > t0, 'actual interval beyond final source digit')
        ys, aa, ee, ks = orbit(z, 3, t1)
        full, _, cycle = finish(z)
        need(cycle in ([2, 3], [3, 2]), 'exact tail for full pd')
        suffix, pd = -10**10, [False]*len(full)
        for t in range(len(full)-1, -1, -1):
            value = 3*v2(full[t])-2*t
            suffix = max(suffix, value)
            pd[t] = value == suffix
        need(min(ys[t0:t1]) >= z, 'unchanged source floor on the entire interval')
        zero_added_bits, pairs_checked, cuts, max_count = 0, 0, [], 0
        for t in range(t0, t1):
            two = 2**t
            residue = (-ee[t]*pow(aa[t], -1, two)) % two
            nxt = (-ee[t+1]*pow(aa[t+1], -1, 2*two)) % (2*two)
            need(residue == nxt == z and (nxt-residue)//two == 0,
                 'no new binary source digit pays this step')
            zero_added_bits += 1
            count = 0
            for al in range(1, 17):
                for be in range(-16, 17):
                    if gcd(al, be) != 1:
                        continue
                    A0, B0 = aa[t]*al, ee[t]*al+two*be
                    G = gcd(A0, B0)
                    A, B = A0//G, B0//G
                    V = A*z+B
                    Q = F(2**v2(V), A+abs(B))
                    if A % 2 and v2(V) >= v2(z) and Q >= F(1, 2):
                        count += 1
                    pairs_checked += 1
            need(count < 2, 'direct complete body check independent of the local valuation formula')
            max_count = max(max_count, count)
            if pd[t] and 1 <= v2(ys[t]) <= 3:
                cuts.append(t)
        reports.append({'J': rec['J'], 'z': z, 'source_bits': t0,
                        'first_any_pair': t1, 'zero_new_bits_without_a_pair': zero_added_bits,
                        'bounded_depth_full_pd_cuts_without_pair': cuts,
                        'max_number_good_rays': max_count, 'direct_pairs_checked': pairs_checked,
                        'first_source_floor_loss': rec['first_floor_loss']})
    return reports


if __name__ == '__main__':
    print(json.dumps({'uniform_bounds': symbolic_bounds(), 'source_bits': bit_tests()}, indent=2))
