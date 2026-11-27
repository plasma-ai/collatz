from support import require

"""Two saturated polynomial resultants, valid also when gcd(A,K)>1.

Remove polynomial common factors but retain their evaluation at the closing
multiplier. Every remaining nonnative coefficient cost is exact.
"""
from depth_audit import OUT, sp, z, words, primitive, S, depths, poly
from support import DATA, bits_to_word, label_numerators
from math import gcd
from fractions import Fraction as F
import json

def strip_native(n, mu):
    n = abs(int(n))
    require(n, 'failed obligation: n')
    for p in (2, mu):
        while n % p == 0:
            n //= p
    return n

def field_data(P, R, value, mu, c):
    H = sp.gcd(P, R)
    P0 = sp.div(P, H, z)[0]
    R0 = sp.div(R, H, z)[0]
    require(sp.gcd(P0, R0) == 1, 'failed obligation: sp.gcd(P0, R0) == 1')
    d = int(sp.degree(P0, z))
    N = int(sp.resultant(P0, sp.rem(R0, P0, z), z)) if d else 1
    require(N, 'failed obligation: N')
    h = int(H.subs(z, value))
    B = abs(h) * strip_native(c ** d * N, mu)
    return (B, {'factor': str(H), 'factor_value': h, 'remaining_degree': d, 'remaining_resultant': N, 'retained_bound_integer': B})

def test(w, mu=3, c=1):
    K, A = (len(w), sum(w))
    D = 2 ** A - mu ** K
    b = 0
    R2 = Rmu = 0
    for j, a in enumerate(w):
        R2 += 2 ** b * z ** (K - 1 - j)
        Rmu += mu ** (K - 1 - j) * z ** b
        b += a
    B2, r2 = field_data(z ** K - 2 ** A, R2, mu, mu, c)
    Bmu, rm = field_data(z ** A - mu ** K, Rmu, 2, mu, c)
    G = gcd(B2, Bmu)
    ordinary = c * S(w, mu) % D == 0
    if ordinary:
        require(G % abs(D) == 0, 'failed obligation: G % abs(D) == 0')
    return {'word': w, 'A': A, 'K': K, 'mu': mu, 'c': c, 'D': D, 'S': S(w, mu), 'G': G, 'ordinary': ordinary, 'two_algebra': r2, 'mu_algebra': rm}

def main():
    out = {'mandatory': [], 'controls': [], 'noncoprime_first_test': {}, 'coprime_reduction_checks': []}
    for w in ((1, 1, 3), (1, 3), (3, 1, 3, 3, 1, 1), (2, 3, 3, 2, 1, 2, 1, 1)):
        out['mandatory'].append(test(w))
    checks = 0
    failures = []
    maxratio = F(0)
    maximum = None
    for K in range(2, 9):
        for A in range(K + 1, 2 * K + 1):
            if gcd(A, K) == 1 or 2 ** A <= 3 ** K:
                continue
            for w in words(A, K):
                if not primitive(w) or w != min((w[j:] + w[:j] for j in range(K))):
                    continue
                rec = test(w)
                checks += 1
                if rec['G'] >= rec['D'] and len(failures) < 10:
                    failures.append(rec)
                if F(rec['G'], rec['D']) > maxratio:
                    maxratio = F(rec['G'], rec['D'])
                    maximum = rec
    out['noncoprime_first_test'] = {'tested': checks, 'failures': failures, 'maximum_ratio': str(maxratio), 'maximizer': maximum}
    data = json.loads(DATA.read_text())
    controls = [(n, w, mu, c) for n, w, mu, c in data['sources'] if len(w) <= 10]
    controls += [('interleaving ' + str(i + 1), bits_to_word(list(map(int, b))), 3, 1) for i, b in enumerate(data['controls']['short_interleaved_words'])]
    h = data['controls']['high_control']
    controls += [('offset 5077565', bits_to_word(list(map(int, h['word']))), 3, h['c'])]
    for n, w, mu, c0 in controls:
        D, ns = label_numerators(w, mu, c0)
        q = D // gcd(D, ns[0])
        c = c0 * q
        rec = test(w, mu, c)
        rec['name'] = n
        out['controls'].append(rec)
    for w in ((1, 1, 3), (1, 1, 1, 4), (1, 1, 2, 3), (2, 3, 3, 2, 1, 2, 1, 1)):
        wr, es = depths(w)
        A, K = (sum(w), len(w))
        r = test(wr)
        n2 = abs(int(sp.resultant(z ** K - 2, poly(es, K, 2), z)))
        n3 = abs(int(sp.resultant(z ** A - 3, poly(es, A, 3), z)))
        require(r['G'] == gcd(n2, n3), "failed obligation: r['G'] == gcd(n2, n3)")
        out['coprime_reduction_checks'].append([wr, r['G']])
    (OUT / 'full_resultants.json').write_text(json.dumps(out, indent=2) + '\n')
    print('MANDATORY', [(r['word'], r['D'], r['G'], r['two_algebra']['factor'], r['mu_algebra']['factor']) for r in out['mandatory']])
    print('NONCOPRIME', checks, 'failures', len(failures), 'largest ratio', str(maxratio))
    if failures:
        print(json.dumps(failures, indent=2))
    print('CONTROLS', len(out['controls']), 'ordinary preserved', sum((r['ordinary'] for r in out['controls'])))
if __name__ == '__main__':
    main()
