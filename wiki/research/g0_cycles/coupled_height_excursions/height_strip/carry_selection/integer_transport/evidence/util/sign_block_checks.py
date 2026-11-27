"""All boundary signings and minimum-envelope operations on fixed controls."""

import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
from .model import profile, numerator
from .carry_envelope import envelope, corridor_words


def need(ok, label):
    if not ok:
        raise ValueError(label)


def boundary_paths(p, twisted=False):
    """For twisted paths, require both complementary source edges."""
    t, H, aa = p['t'], p['H'][:p['t']], p['alpha']

    def edge(i, q, nq):
        if aa[i] + nq - q < 1:
            return False
        if twisted and aa[i] + H[(i + 1) % t] - nq - H[i] + q < 1:
            return False
        return True

    def visit(q):
        i = len(q)
        if i == t:
            end = H[0] - q[0] if twisted else q[0]
            if edge(t - 1, q[-1], end):
                yield tuple(q)
            return
        for nq in sorted({0, H[i]}):
            if not i or edge(i - 1, q[-1], nq):
                yield from visit(q + [nq])

    yield from visit([])

def minimum_envelope(p):
    t, aa = p['t'], p['alpha']
    minimum = [(s - abs(u)) / 2 for s, u in zip(p['S'], p['U'])]
    L = [2**aa[i] * minimum[(i + 1) % t] - 3 * minimum[i] for i in range(t)]
    need(all(x > 0 for x in L), 'minimum forcing positivity')
    cross = [i for i in range(t) if p['U'][i] * p['U'][i + 1] < 0]
    for i in cross:
        need(L[i] == 3 * abs(p['U'][i]) + 1, 'crossing effective forcing')
    powers = [x.denominator == 1 and x.numerator & (x.numerator - 1) == 0 for x in L]
    result = dict(crossings=cross, effective_forcing=list(map(str, L)), all_powers=all(powers))
    if all(powers):
        q = [x.numerator.bit_length() - 1 for x in L]
        v = [aa[i] + q[(i + 1) % t] - q[i] for i in range(t)]
        need(p['D'] * minimum[0] == numerator(p['c'], q), 'formal envelope numerator')
        result.update(q=q, formal_v=v, nonpositive=[i for i, z in enumerate(v) if z <= 0],
                      min_start=str(minimum[0]), numerator=numerator(p['c'], q),
                      exact_decode=decode(p, numerator(p['c'], q)))
    return result

def decode(p, n):
    """The unique legal candidate with prescribed numerator; no search."""
    q, B = [], n
    t = p['t']
    for i in range(t):
        if B <= 0 or B.denominator != 1:
            return dict(accepted=False, reason='nonpositive or fractional residual', phase=i, residual=str(B), q=q)
        b = int(B)
        qi = (b & -b).bit_length() - 1
        q.append(qi)
        if qi > p['H'][i]:
            return dict(accepted=False, reason='height overflow', phase=i, q=q, height=p['H'][i])
        if i and p['alpha'][i - 1] + qi - q[i - 1] < 1:
            return dict(accepted=False, reason='nonpositive edge', phase=i - 1, q=q)
        B = Fraction(B - 3**(t - i - 1) * 2**qi, 2**p['alpha'][i])
    if B or p['alpha'][-1] + q[0] - q[-1] < 1:
        return dict(accepted=False, reason='residual or seam', residual=str(B), q=q)
    need(numerator(p['c'], q) == n, 'exact decode equality')
    return dict(accepted=True, q=q)

def run_row(name, row):
    p = profile(row['word'])
    t, D, M = p['t'], p['D'], p['M']
    H = p['H'][:t]
    source_q = p['rr'][:t]
    F = numerator(p['c'], [0] * t) + numerator(p['c'], H)
    g0 = 2 * numerator(p['c'], source_q) - F
    need(F == D * p['S'][0] and g0 == M * p['U'][0], 'source conductors')
    A = [0]
    for a in p['alpha']:
        A.append(A[-1] + a)
    V = [3**(t - i) * 2**A[i] * p['U'][i] for i in range(t + 1)]
    w = [p['c'][i] * (2**H[i] - 1) * (1 if p['h'][i] >= 0 else -1) for i in range(t)]
    for j in range(t):
        for k in range(j + 1, t + 1):
            need(sum(w[j:k]) == V[j] - V[k], 'exact block endpoint law')

    hist = {}
    examples = {}
    for q in boundary_paths(p):
        n = numerator(p['c'], q)
        g = 2 * n - F
        distance = sum(qi != si for qi, si in zip(q, source_q))
        flipped = sum(w[i] for i in range(t) if q[i] != source_q[i])
        need(g == g0 - 2 * flipped, 'signed flip law')
        st = hist.setdefault(distance, Counter())
        st['paths'] += 1
        st['target_unit'] += n % D == 0
        st['target_actual'] += row['forcing'] * n % D == 0
        st['g_D_zero'] += g % D == 0
        st['g_M_zero'] += g % M == 0
        st['sum_target_distance'] += min((2 * n) % D, (-2 * n) % D)
        if g % D == 0 or g % M == 0:
            key = 'g_D_zero' if g % D == 0 else 'g_M_zero'
            examples.setdefault(key, dict(q=q, g=g, N=n, g_mod_D=g % D, N_mod_D=n % D))

    source_signs = Counter()
    ordinary_sources = []
    for q in boundary_paths(p, twisted=True):
        g = 2 * numerator(p['c'], q) - F
        distance = sum(qi != si for qi, si in zip(q, source_q))
        source_signs[distance] += 1
        if g % M == 0:
            ordinary_sources.append(dict(q=q, U=g // M, distance=distance))

    out = dict(name=name, t=t, a=p['a'], D=D, M=M, alpha=p['alpha'], H=H,
               source_q=source_q, F=F, g0=g0, S=str(p['S'][0]), U=str(p['U'][0]),
               source_periodic_legal=all(p['alpha'][i] + source_q[(i + 1) % t] - source_q[i] >= 1 for i in range(t)),
               target_g_residue=(-F) % D, periodic_by_hamming=hist,
               twisted_by_hamming=dict(source_signs), U_integral_twisted=ordinary_sources,
               examples=examples, envelope=minimum_envelope(p))
    return out


def check_sign_blocks(sources, checker):
    global need
    need = checker
    rows = dict(sources)
    rows.update({
        'C209': dict(word=[1,1,1,1,1,1,5,3], forcing=209),
        'C6283': dict(word=[1,1,1,1,1,1,1,5,1,2,3,2,2,2], forcing=6283),
        'C14753': dict(word=[1,1,1,1,1,1,1,1,1,2,4,1,2,2,3,3], forcing=14753),
        'C191': dict(word=[2,3,2,1,1,2,1,1,2,2,2,1,1,2,3,1,2,2,1,2,2,5,1,4], forcing=191),
    })
    results = [run_row(name, row) for name, row in rows.items()]
    expected = dict(den11=Fraction(1222,11), den24917=Fraction(2418424957,24917),
                    den1753=Fraction(12267280,1753), W1016=Fraction(433480),
                    W2337=Fraction(1429572180842))
    for name, row in rows.items():
        p = profile(row['word'])
        for maximum in (False, True):
            e = envelope(p, maximum=maximum)
            n = p['D']*e['B'][0]
            need((n.denominator == 1) == all(u.denominator == 1 for u in p['U']), 'full-U envelope entry gate')
            need((n.denominator == 1 and n % p['D'] == 0) == all(x.denominator == 1 for x in p['x']), 'joint ordinary envelope entry gate')
            if name in expected and not maximum:
                need(n == expected[name], 'exact near-source envelope numerator')
            # Both cyclic projections are tested on the retained legal-word controls.
            for q in corridor_words(p['alpha'], e['down'], e['up']):
                need(all(0 <= qi <= h for qi, h in zip(q, p['H'])), 'legalization corridor stays in strip')
    f5063 = next(z for z in results if z['name']=='forcing5063')
    need(sum(z['paths'] for z in f5063['periodic_by_hamming'].values()) == 32, 'complete boundary-word count')
    need(sum(z['target_actual'] for z in f5063['periodic_by_hamming'].values()) == 0, 'occupied strip has no boundary target')
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    (output / 'sign_blocks.json').write_text(json.dumps(results, indent=2) + '\n')
