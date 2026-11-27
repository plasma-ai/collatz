"""Exact, small first tests for the full-M transfer and proposed repairs.

Checks the retained positive rational words, two cofactor counterexamples,
twisted seams, four complete parity cells and odd-period conjugations.
No external cycle bound, probability model or cached success is used.
"""

import json
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, prod
from pathlib import Path

from tools import Checker

HERE = Path(__file__).resolve().parent.parent
CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def rho(w, forcing=None, multiplier=3):
    forcing = [1] * len(w) if forcing is None else forcing
    value = total = 0
    for e, d in zip(w, forcing, strict=True):
        value = multiplier * value + d * 2**total
        total += e
    return value


def comps(length, total):
    for cuts in combinations(range(1, total), length - 1):
        b = (0, *cuts, total)
        yield tuple(b[i + 1] - b[i] for i in range(length))


def profile(w, d=1):
    w = tuple(w)
    k, t, a = len(w), len(w) // 2, sum(w) // 2
    need(k == 2*t and sum(w) == 2*a, 'even-even totals')
    D, M = 2**a - 3**t, 2**a + 3**t
    need(D > 0 and gcd(D, M) == 1, 'positive coprime conductors')
    x = [F(d * rho(w[i:] + w[:i]), D*M) for i in range(k)]
    h = [sum((w+w)[i:i+t]) - a for i in range(k)]
    H = list(map(abs, h))
    ell = [max(-z, 0) for z in h]
    rr = [max(z, 0) for z in h]
    alpha = [w[i] - ell[(i+1) % k] + ell[i] for i in range(k)]
    S = [2**ell[i]*x[i] + 2**rr[i]*x[(i+t) % k] for i in range(k)]
    U = [2**ell[i]*x[i] - 2**rr[i]*x[(i+t) % k] for i in range(k)]
    signs = [1 if z >= 0 else -1 for z in h[:t]]
    signs += [-s for s in signs]
    c = [3**(t-1-j)*2**sum(alpha[:j]) for j in range(t)]
    Fnum = sum(c[j]*(1 + 2**H[j]) for j in range(t))
    g = sum(c[j]*signs[j]*(2**H[j] - 1) for j in range(t))
    need(alpha[:t] == alpha[t:] and sum(alpha[:t]) == a, 'alpha closure')
    need(min(alpha) > 0, 'alpha positive')
    need(D*S[0] == d*Fnum and M*U[0] == d*g, 'exact conductor equations')
    for i in range(k):
        j = (i+1) % k
        need(2**w[i]*x[j] == 3*x[i]+d, 'literal source equation')
        need(2**alpha[i]*S[j] == 3*S[i]+d*(1+2**H[i]), 'S recurrence')
        need(2**alpha[i]*U[j] == 3*U[i]-d*signs[i]*(2**H[i]-1), 'U recurrence')
        need(S[i] > abs(U[i]), 'positive inverse values')
    need(S[t:] == S[:t] and U[t:] == [-u for u in U[:t]], 'S/U boundaries')
    need(ell[t] == rr[0] and rr[t] == ell[0], 'swapped source heights')
    need([alpha[i]+ell[i+1]-ell[i] for i in range(t)] == list(w[:t]), 'first source half')
    need([alpha[i]+rr[i+1]-rr[i] for i in range(t)] == list(w[t:]), 'second source half')
    need(prod(1 + F(d, 3)/z for z in x) == F(2**(2*a), 3**(2*t)), 'telescoping product')
    return dict(w=w, t=t, a=a, D=D, M=M, x=x, h=h, H=H,
                ell=ell, rr=rr, alpha=alpha, S=S, U=U, signs=signs,
                c=c, F=Fnum, g=g)


def half_check(t, a, d=1):
    D = 2**a - 3**t
    words = list(comps(t, a))
    hits = [w for w in words if d*rho(w) % D == 0]
    return dict(words=len(words), hits=hits)


def source_summary(p):
    t = p['t']
    return dict(word=p['w'], t=t, a=p['a'], D=p['D'], M=p['M'],
                value_denominator=p['x'][0].denominator,
                minimum=str(min(p['x'])), S=list(map(str, p['S'][:t])),
                U=list(map(str, p['U'][:t])), h=p['h'][:t],
                alpha=p['alpha'][:t], F=p['F'], g=p['g'],
                min_abs_U=str(min(map(abs, p['U']))),
                ratio_at_zero=str(abs(p['U'][0])/p['S'][0]),
                max_ratio=str(max(abs(u)/s for u, s in zip(p['U'], p['S']))),
                product_defect='0')


def run_checks():
    out = {}
    examples = json.loads((HERE/'assets/full_m_words.json').read_text())
    need(len(examples) == len({tuple(w) for w in examples}) == 16,
         'sixteen distinct retained words')
    arch = {}
    for w in examples:
        p = profile(w)
        need(all(s.denominator == 1 for s in p['S']), 'ordinary S')
        need(min(p['x']) > 1, 'retained size premise')
        arch[tuple(w)] = source_summary(p)
    out['archimedean_tests'] = list(arch.values())

    # The missing prime can be the sole obstruction even with a nontrivial cofactor.
    out['size_cofactor_counterexamples'] = []
    witnesses = [([1,1,2,2,1,1,3,3], 11),
                 ([1,1,1,1,1,1,1,3,5,1,1,1,1,1,2,3,1,1,3,2], 24917)]
    for w, missing_prime in witnesses:
        p = profile(w)
        need(all(missing_prime % j for j in range(2, isqrt(missing_prime)+1)), 'missing prime')
        need(1 < missing_prime < p['M'] and p['M'] % missing_prime == 0,
             'proper prime divisor of M')
        need(all(z.denominator == 1 for z in p['S']), 'ordinary sum at every phase')
        need(all(z.denominator == missing_prime for z in p['U']), 'nonordinary difference')
        need(min(p['x']) > 1 and 2**p['a'] < 4**p['t'], 'size and slope')
        need(rho(w) % (p['D']*(p['M']//missing_prime)) == 0, 'D and cofactor M')
        need(p['x'][0].denominator == missing_prime, 'exact missing prime')
        need(len(set(p['H'])) > 1, 'changing height')
        need(all(tuple(w) != tuple(w[i:]+w[:i]) for i in range(1, len(w))), 'primitive source')
        half = half_check(p['t'], p['a'])
        need(half['words'] == comb(p['a']-1, p['t']-1), 'complete composition count')
        need(not half['hits'], 'empty complete half cell')
        row = source_summary(p)
        row.update(missing_prime=missing_prime, half=half)
        out['size_cofactor_counterexamples'].append(row)
    need(F(out['size_cofactor_counterexamples'][1]['minimum']) > 9, 'strong ordinary-size relaxation')
    small, large = out['size_cofactor_counterexamples']
    need((small['minimum'], small['F'], small['g'], small['half']['words'])
         == ('13/11', 235, -57, 20), 'small witness values')
    need((large['minimum'], large['F'], large['g'], large['half']['words'])
         == ('240235/24917', 194610, 9440, 5005), 'large witness values')
    need(large['S'] == list(map(str, (30,46,70,106,160,241,363,549,207,39))),
         'large witness sums')
    need([24917*F(u) for u in large['U']]
         == [1888,2832,4248,6372,9558,14337,9047,-73639,-49417,-10823],
         'large witness differences')
    need((small['ratio_at_zero'], small['max_ratio']) == ('3/55', '2/33'),
         'small size ratios')
    need((large['ratio_at_zero'], large['max_ratio'])
         == ('944/373755', '10823/971763'), 'large size ratios')
    p = profile([1,1,1,1,1,1,1,4,1,3,1,4])
    need(min(map(abs, p['U'])) > 1, 'integer-sized nonordinary difference control')

    # Explicit twisted seam: source heights are not closed strip targets.
    w = witnesses[0][0]
    p = profile(w[4:] + w[:4])
    need(p['h'][0] == 1 and p['ell'][0] == 0 and p['ell'][4] == 1, 'nonclosed half')
    out['boundary_seam'] = dict(h=p['h'][:5], q_minus=p['ell'][:5],
                               q_plus=p['rr'][:5], first_half=p['w'][:4],
                               first_half_total=sum(p['w'][:4]), a=p['a'])
    # Periodic boundary choices obey the displayed numerator identity, but
    # only after their own positive-exponent legality test.
    legal = []
    for sigma in product((-1, 1), repeat=4):
        q = [p['H'][i]*(sigma[i] < 0) for i in range(4)]
        v = [p['alpha'][i] + q[(i+1)%4] - q[i] for i in range(4)]
        if min(v) < 1:
            continue
        N = sum(p['c'][i]*2**q[i] for i in range(4))
        g = sum(p['c'][i]*sigma[i]*(2**p['H'][i]-1) for i in range(4))
        need(2*N == p['F']-g, 'periodic boundary identity')
        need(sum(v) == 7 and 2**q[0]*rho(v) == N, 'periodic target total')
        legal.append(dict(q=q, v=v, N=N))
    out['boundary_seam']['legal_periodic_choices'] = legal

    # Involution parity is an identity; a source contributes a pair.
    parity = []
    for t, a, d in [(3,5,1), (3,5,59), (4,7,1), (4,7,11)]:
        delta = 2**(2*a) - 3**(2*t)
        full = {w for w in comps(2*t, 2*a) if d*rho(w) % delta == 0}
        need(all(w[t:]+w[:t] in full for w in full), 'swap invariance')
        fixed = {w for w in full if w[:t] == w[t:]}
        half = half_check(t, a, d)
        need(len(fixed) == len(half['hits']), 'fixed points are half words')
        need((len(full)-len(fixed)) % 2 == 0, 'parity identity')
        parity.append(dict(t=t,a=a,d=d,rooted_full=len(full),swap_fixed=len(fixed),half_hits=len(half['hits'])))
    need(parity[1]['rooted_full'] > 0 and parity[1]['half_hits'] == 0, 'forcing-59 parity control')
    need(parity[3]['rooted_full'] > 0 and parity[3]['half_hits'] == 0, 'forcing-11 parity control')
    out['swap_parity'] = parity

    # Odd t turns the antiperiodic U equation into a periodic -3 equation.
    # It changes neither the denominator nor the condition for integrality.
    twist = []
    for w, d in [([1,1,1,2,1,4],59),
                 ([1,1,1,1,3,1,1,1,4,2,3,3,3,2,1,1,1,4],2741)]:
        p = profile(w)
        t = p['t']
        need(t % 2 == 1, 'odd half period')
        need(len(set(p['H'])) > 1, 'changing-height conjugation control')
        for scale in (1,d):
            V = [scale*(-1)**i*p['U'][i] for i in range(t+1)]
            b = [scale*(-1)**i*p['signs'][i]*(2**p['H'][i]-1) for i in range(t)]
            need(V[t] == V[0], 'periodic conjugate')
            for i in range(t):
                need(2**p['alpha'][i]*V[i+1] == -3*V[i]+b[i], 'minus-three recurrence')
            need(rho(p['alpha'][:t],b,-3) == scale*p['g'] == p['M']*V[0], 'unchanged numerator and modulus')
            need(all(v.denominator == p['U'][i].denominator//gcd(scale,p['U'][i].denominator)
                     for i,v in enumerate(V)), 'unchanged integrality')
            if scale == d:
                need(all(v.denominator == 1 for v in V), 'ordinary scaled conjugate')
                need(min(V) < 0 < max(V) and len(set(b)) > 1,
                     'signed values and variable forcing')
            twist.append(dict(t=t,a=p['a'],scale=scale,V=list(map(str,V)),forcing=b,M=p['M']))
        half = half_check(t,p['a'],d)
        need(gcd(d, p['D']) == 1, 'scaling coprime to target conductor')
        need(not half['hits'], 'forcing-scaled odd-t empty half cell')
    out['minus_three_conjugation'] = twist
    need([row['rooted_full'] for row in parity] == [0,36,0,8], 'stated full-cell counts')
    need(all(row['swap_fixed'] == 0 for row in parity), 'stated fixed counts')
    print('PASS:', len(arch), 'retained archimedean fixtures; 2 size/cofactor counterexamples;')
    print('twisted seam and periodic boundary distinction; 4 exact parity cells; 4 minus-three conjugations.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(run_checks())
