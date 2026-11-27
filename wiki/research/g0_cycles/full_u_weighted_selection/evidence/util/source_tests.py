"""Exact source-conditioning controls and further all-root repairs.

Pure input reconstruction; no cached output or private paths. Called by
the owning evidence/main.py with its active Checker callback.
"""

import json
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd
from pathlib import Path

import gmpy2 as g

from affine_forms import certify
from model import norm, primitive, profile, rho, wrapped_word

HERE = Path(__file__).resolve().parent.parent
THEORY = HERE.parents[3]/'theory/g0_cycles'


def compositions(n, total):
    for cuts in combinations(range(1, total), n-1):
        ends = (0, *cuts, total)
        yield tuple(ends[i+1]-ends[i] for i in range(n))


def necklaces(t, a):
    """Primitive positive necklaces by fixed-weight prenecklace recursion."""
    n, total = 2*t, 2*a
    w = [1]*(n+1)

    def rec(pos, period, used):
        if pos == n+1:
            if period == n and used == total:
                yield tuple(w[1:])
            return
        high, low = total-used-(n-pos), w[pos-period]
        if low > high:
            return
        w[pos] = low
        yield from rec(pos+1, period, used+low)
        for value in range(low+1, high+1):
            w[pos] = value
            yield from rec(pos+1, pos, used+value)

    yield from rec(1, 1, 0)


def half_data(w):
    n, t, a = len(w), len(w)//2, sum(w)//2
    h = [sum(w[:t])-a]
    for i in range(n-1):
        h.append(h[-1]+w[(i+t) % n]-w[i])
    H = list(map(abs, h[:t]))
    if len(set(H)) == 1:
        return None
    ell = [max(-v, 0) for v in h]
    alpha = [w[i]+ell[i]-ell[(i+1) % n] for i in range(t)]
    return alpha, H


def profiles(alpha, H):
    return [q for q in product(*(range(h+1) for h in H))
            if min(wrapped_word(alpha, q)) >= 1]


def numerator(alpha, q):
    return sum(3**(len(alpha)-1-i)*2**(sum(alpha[:i])+q[i]) for i in range(len(alpha)))


def chain(alpha, H):
    q, out = [0]*len(H), [tuple([0]*len(H))]
    while q != H:
        v = wrapped_word(alpha, q)
        candidates = [i for i in range(len(H)) if q[i] < H[i] and v[i] >= 2]
        if not candidates:
            raise ValueError('legal chain has no increment')
        q[candidates[0]] += 1
        if min(wrapped_word(alpha, q)) < 1:
            raise ValueError('chain left the legal box')
        out.append(tuple(q))
    return out


def conditioning(need):
    brute = {w for w in compositions(6, 10) if primitive(w)
             and w == min(w[i:]+w[:i] for i in range(len(w)))}
    need(set(necklaces(3, 5)) == brute, 'necklace recursion matches literal small-cell enumeration')
    counts, joint, endpoint = Counter(), Counter(), 0
    small, small_hits = Counter(), Counter()
    all_structure = True
    for w in necklaces(6, 10):
        datum = half_data(w)
        if datum is None:
            continue
        alpha, H = datum
        Nf, N0, NH = rho(w), rho(alpha), numerator(alpha, H)
        counts['all'] += 1
        full_u = Nf % 1753 == 0
        counts['U'] += full_u
        for divisor in (5, 59):
            admitted_s = Nf % divisor == 0
            counts[divisor] += admitted_s
            joint[divisor] += admitted_s and full_u
        structure = alpha[:3] == alpha[3:] and H[:3] == H[3:]
        is_endpoint = Nf % 59 == 0 and N0 % 59 == 0
        all_structure &= is_endpoint == structure
        endpoint += is_endpoint
        if sum(H) <= 2:
            qs = profiles(alpha, H)
            need(len(chain(alpha, H)) == 1+sum(H) <= len(qs), 'monotone legal chain size')
            need(len(qs) <= (1+min(H))*comb(sum(alpha)-1, len(alpha)-1), 'legal-box injection bound')
            if len(qs) <= 3:
                admitted_s = (N0+NH) % 5 == 0
                small[admitted_s] += 1
                small_hits[admitted_s] += any(numerator(alpha, q) % 5 == 0 for q in qs)
                need(not full_u, 'small legal box omits full U')
    need(counts == {'all': 6184, 'U': 2, 5: 1288, 59: 103} and not any(joint.values()),
         'exact failure of source-conductor independence in the complete (6,10) cell')
    need(all_structure and endpoint == 18, 'all 18 endpoint hits have the exact shorter-period structure')
    need(small == {True: 25, False: 87} and small_hits == {True: 11, False: 51},
         'complete size-at-most-three box classification in (6,10)')
    for t, a, modulus, period, count in ((6, 10, 59, 3, 6), (8, 14, 209, 4, 20), (9, 15, 2617, 3, 6)):
        words = list(compositions(t, a))
        good = [w for w in words if rho(w) % modulus == 0]
        repeated = [w for w in words if all(w[i] == w[i % period] for i in range(t))]
        need(good == repeated and len(good) == count, 'complete half-cell period collapse')
    need(10**16 < 2**28*3**16, 'minimum-three product exclusion of the (8,14) and (8,15) cells')
    p = profile((1, 1, 2, 2, 1, 1, 3, 3))
    alpha, H = p['alpha'][:4], list(map(abs, p['h'][:4]))
    qs = profiles(alpha, H)
    values = [numerator(alpha, q) for q in qs]
    need(alpha == [1, 1, 3, 2] and H == [1, 1, 1, 0] and p['S'][0] == 5 and p['D'] == 47,
         'ordinary-S missing-U chain control')
    need(qs == [(0, 0, 0, 0), (0, 0, 1, 0), (0, 1, 1, 0), (1, 1, 1, 0)]
         and values == [89, 101, 119, 146], 'complete legal profile chain skips both bracketed integers')
    need(all(0 < b-a < 47 for a, b in zip(values, values[1:])) and all(v % 47 for v in values),
         'subunit jumps do not give ordinary admission')
    print('Source-conductor, legal-chain and exact endpoint-period controls passed.')


def valuation_total(R, prime):
    modulus, total = prime, 0
    while True:
        counts = Counter(int(r % modulus) for r in R)
        residues = sorted(counts)
        pairs = Counter()
        for i, a in enumerate(residues):
            for b in residues[i:]:
                ca, cb = counts[a], counts[b]
                pairs[(a+b) % modulus] += ca*cb if b > a else ca*(ca+1)//2
        count = sum(c*pairs[(-2*a) % modulus] for a, c in counts.items())
        total += count
        if not count:
            return total
        modulus *= prime


def aggregate_controls(need):
    owners = (('L2722_full_u_physical_pair_obstruction', 236143335, 35183119),
              ('L2723_full_u_expanded_cut_obstruction', 235408194, 35455722),
              ('L2725_full_u_without_fixed_edges', 233123079, 38942245),
              ('L2726_full_u_all_weighted_pair_obstruction', 237389321, 35069613))
    for owner, v2, v3 in owners:
        word = json.loads((THEORY/owner/'evidence/assets/word.json').read_text())
        p = profile(word)
        need(all((x*p['D']).denominator == 1 for x in p['x']), 'common D conductor for aggregate forms')
        R = [g.mpz(x*p['D']) for x in p['x']]
        need(gcd(*map(int, R)) == 1, 'unit recurrence gives Bezout numerator gcd one')
        N = len(R)**2*(len(R)+1)//2
        need(N == 114797736 and (valuation_total(R, 2), valuation_total(R, 3)) == (v2, v3),
             'exact aggregate positive-triple valuations')
        need(v2 < 3*N and v3 < N and 4*min(p['x']) > 24,
             'unweighted aggregate norm product is strictly above one')
    print('Four exact aggregate valuation obstructions passed.')


def binary_triple_absent(R, D):
    """Complete binary-only decision for all-odd source exponents."""
    minimum, maximum, modulus, tested = min(R), max(R), 2, 0
    while modulus*D <= 4*minimum:
        modulus *= 2
    while modulus*D <= 8*maximum:
        least = {}
        for r in R:
            residue = int(r % modulus)
            least[residue] = min(r, least.get(residue, r))
        items, pairs = sorted(least.items()), {}
        for i, (a, x) in enumerate(items):
            for b, y in items[i:]:
                residue, z = (a+b) % modulus, x+y
                pairs[residue] = min(z, pairs.get(residue, z))
        if any(2*x+pairs.get((-2*a) % modulus, 8*maximum) < D*modulus for a, x in items):
            return False, tested
        tested += 1
        modulus *= 2
    return True, tested


def further_repairs(need):
    word = json.loads((HERE/'assets/odd_793.json').read_text())
    p = profile(word)
    D = p['D']
    need((p['t'], p['a']) == (793, 1257) and primitive(word) and all(e % 2 for e in word),
         'large all-odd primitive source')
    need(all(u.denominator == 1 for u in p['U']) and all(s.denominator > 1 for s in p['S'])
         and min(p['x']) > 280, 'large source has full U and omits ordinary S')
    need(all((x*D).denominator == 1 for x in p['x']), 'large source D conductor')
    R = [g.mpz(x*D) for x in p['x']]
    need(len({int(r % 3) for r in R}) == 1 and R[0] % 3, 'large-source triples have no ternary divisor')
    need(binary_triple_absent(R, D) == (True, 14), 'complete large-source positive-triple exclusion')
    form = {48: F(9, 2**17), 0: F(-1, 2**17), 793: F(-16, 2**17)}
    need(p['S'][0] == p['x'][0]+16*p['x'][793], 'large repair is mixed physical/S')
    rows = certify(word, [form], g.mpq(29, 1000), 59, need)
    mass = sum(abs(c)*p['x'][i] for i, c in form.items())
    factor = max([F(1)]+[F(u)/p['x'][r] for r, u, _ in rows])
    need(F(223, 1000) < mass < F(224, 1000) and factor*mass < F(1, 4),
         'absolute-mass majorant repairs all roots')
    need(all(F(bound) <= factor*mass for _, _, bound in rows), 'paired bounds obey absolute-mass lemma')
    for row in json.loads((HERE/'assets/quotient_repairs.json').read_text()):
        p = profile(row['word'])
        need(primitive(row['word']) and min(p['x']) >= 3 and len(set(map(abs, p['h']))) > 1,
             'quotient repair source scope')
        need(all(u.denominator == 1 for u in p['U']) and any(s.denominator > 1 for s in p['S']),
             'quotient repair has full U but lacks ordinary S')
        forms = [{int(i): F(c) for i, c in form.items()} for form in row['forms']]
        certify(row['word'], forms, g.mpq(row['bound']), row['surviving_roots'], need)
        need(min(range(p['n']), key=p['x'].__getitem__) == row['actual_root'], 'quotient source actual minimum')
    print('Large odd-word exclusion, absolute-mass repair and two quotient all-root repairs passed.')
