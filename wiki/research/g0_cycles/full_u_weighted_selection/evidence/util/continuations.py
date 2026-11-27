"""Exact all-root repairs and a complete positive (2,1,1) decision method."""

import json
from fractions import Fraction as F
from pathlib import Path

import gmpy2 as g

from affine_forms import certify
from model import core, norm, profile
from strand_flips import Nq, test as flip_test


def triple_hit(values, conductor, need):
    """Decide whether core(2*Ri+Rj+Rk)<conductor, allowing repeats.

    A full smooth factor above Z/conductor has a divisor in
    (Z/conductor, 3Z/conductor]. Enumerate that proven finite range.
    """
    values = list(map(g.mpz, values))
    need(conductor > 0 and min(values) > 0, 'positive triple decision domain')
    if 4*min(values) < conductor:
        i = values.index(min(values))
        return i, i, i, 1
    low, high = 4*min(values)//conductor, 12*max(values)//conductor
    smooth, p2 = [], g.mpz(1)
    while p2 <= high:
        q = p2
        while q <= high:
            if q > low:
                smooth.append(q)
            q *= 3
        p2 *= 2
    for q in sorted(smooth):
        table, residues = {}, [v % q for v in values]
        for j, u in enumerate(values):
            for k in range(j, len(values)):
                key, value = (residues[j]+residues[k]) % q, u+values[k]
                old = table.get(key)
                if old is None or value < old[0]:
                    table[key] = value, j, k
        for i, u in enumerate(values):
            row = table.get((-2*residues[i]) % q)
            if row is not None and 2*u+row[0] < conductor*q:
                value = 2*u+row[0]
                need(value % q == 0 and core(int(value)) < conductor, 'positive triple certificate')
                return i, row[1], row[2], int(q)
    return None


def all_root_repairs(need):
    theory = Path(__file__).resolve().parents[5]/'theory/g0_cycles'
    cases = (
        ('L2722_full_u_physical_pair_obstruction', 37, g.mpq(1, 100)),
        ('L2723_full_u_expanded_cut_obstruction', 32, g.mpq(4, 25)),
        ('L2725_full_u_without_fixed_edges', 19, g.mpq(27, 1000)),
    )
    for slug, count, bound in cases:
        w = tuple(json.loads((theory/slug/'evidence/assets/word.json').read_text()))
        if slug.startswith('L2722'):
            q = 2**8*3**9
            forms = [{177: F(1, q), 467: F(1, q)}]
        elif slug.startswith('L2723'):
            p = profile(w)
            q, q3 = 2**2*3**9, 2**12*3**3
            middle = {}
            for i, sign in ((154, 1), (210, -1)):
                numerator = int(p['D']*p['S'][i])
                factor = numerator//core(numerator)
                middle[i] = F(sign*2**p['ell'][i], q*factor)
                middle[i+p['t']] = F(sign*2**p['rr'][i], q*factor)
            forms = [{269: F(1, 3**7), 216: F(-8, 3**7)}, middle,
                     {514: F(2, q3), 203: F(1, q3), 513: F(1, q3)}]
        else:
            q, q2 = 2**22*3**3, 2**20*3**5
            forms = [{66: F(1, q), 76: F(1, q)}, {277: F(1, q2), 567: F(-1, q2)}]
        certify(w, forms, bound, count, need)
    # The old [4m,4X] modulus restriction has no smooth modulus here,
    # yet 2*(17/5)+19/5+19/5=72/5 has norm 1/5.
    need(norm(F(72, 5)) == F(1, 5), 'short positive-range counterexample')
    hit = triple_hit([17, 19], 5, need)
    need(hit is not None, 'correct range detects the missing small triple')
    w = tuple(json.loads((theory/'L2726_full_u_all_weighted_pair_obstruction/evidence/assets/word.json').read_text()))
    p = profile(w)
    hit = triple_hit([int(p['D']*x) for x in p['x']], p['D'], need)
    need(hit == (156, 144, 455, 157464), 'complete positive decision finds the retained repair')
    print('All-root repairs and the complete positive-triple decision passed.')


def strand_controls(need):
    theory = Path(__file__).resolve().parents[5]/'theory/g0_cycles'
    cases = (
        ('L2722_full_u_physical_pair_obstruction', 12516, 27620998),
        ('L2723_full_u_expanded_cut_obstruction', 15568, 38198273),
        ('L2725_full_u_without_fixed_edges', 8372, 10829517),
    )
    for slug, one, two in cases:
        w = tuple(json.loads((theory/slug/'evidence/assets/word.json').read_text()))
        result = flip_test(w, 1, need)
        rows = result['flip_tests']
        need(sum(r['legal_one_interval_presentations'] for r in rows) == one and
             sum(r['legal_two_interval_presentations'] for r in rows) == two,
             'complete fixed-root interval presentation counts')
        need(not any(r['admitted'] for r in rows), 'no admitted one/two-interval target on control')
        need(result['fullU'] and not result['ordinaryS'], 'missing-S scope of flip control')
    path = Path(__file__).resolve().parents[1]/'assets/signed_corrections.json'
    data = json.loads(path.read_text())
    w, f = tuple(data['source']['word']), data['source']['forcing']
    p = profile(w)
    result = flip_test(w, f, need)
    need(result['gate'] == 5, 'changed-forcing conductor is reduced correctly')
    found = set()
    for row in result['flip_tests']:
        base, alt = (p['rr'], p['ell']) if row['baseline'] == 'r' else (p['ell'], p['rr'])
        for intervals in row['admitted']:
            q = list(base[:p['t']])
            for lo, hi in intervals:
                q[lo:hi] = alt[lo:hi]
            found.add(tuple(q))
    exhaustive = set()
    for mask in range(2**p['t']):
        q = tuple(p['ell'][i] if (mask >> i) & 1 else p['rr'][i] for i in range(p['t']))
        if all(p['alpha'][i]+q[(i+1) % p['t']]-q[i] >= 1 for i in range(p['t'])) and Nq(p, q) % 5 == 0:
            exhaustive.add(q)
    need(found == exhaustive and len(found) == 2, 'occupied flip control matches independent binary enumeration')
    shifts = [F(row['R'][0])-f*p['P'][0] for row in data['targets']]
    need(all(s.denominator == 1 for s in shifts) and
         (sum(s > 0 for s in shifts), sum(s < 0 for s in shifts), sum(s == 0 for s in shifts)) == (15, 31, 0),
         'both signs of nonzero seam shift retained')
    print('Twisted-seam identities, fixed-root flips and occupied signed control passed.')
