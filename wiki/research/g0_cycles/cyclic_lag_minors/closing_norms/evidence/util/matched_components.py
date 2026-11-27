from support import require

"""Repair cross-component norm pollution by paired homogeneous cyclotomics."""
from full_resultants import field_data, test
from depth_audit import OUT, sp, z, S
from support import DATA, bits_to_word, label_numerators
from math import gcd
import json

def hom_cyclo(d, x, y):
    coeff = sp.Poly(sp.cyclotomic_poly(d, z), z)
    deg = coeff.degree()
    return sp.expand(sum((coeff.nth(i) * x ** i * y ** (deg - i) for i in range(deg + 1))))

def matched(w, mu=3, c=1):
    K, A = (len(w), sum(w))
    g = gcd(A, K)
    a, k = (A // g, K // g)
    B = 0
    R2 = Rm = 0
    for j, e in enumerate(w):
        R2 += 2 ** B * z ** (K - 1 - j)
        Rm += mu ** (K - 1 - j) * z ** B
        B += e
    blocks = []
    ordinary = c * S(w, mu) % (2 ** A - mu ** K) == 0
    for d in sp.divisors(g):
        P2 = hom_cyclo(d, z ** k, 2 ** a)
        Pm = hom_cyclo(d, z ** a, mu ** k)
        D = abs(int(P2.subs(z, mu)))
        require(D == abs(int(Pm.subs(z, 2))), 'failed obligation: D == abs(int(Pm.subs(z, 2)))')
        b2, r2 = field_data(P2, R2, mu, mu, c)
        bm, rm = field_data(Pm, Rm, 2, mu, c)
        G = gcd(b2, bm)
        if ordinary:
            require(G % D == 0, 'failed obligation: G % D == 0')
        blocks.append({'d': int(d), 'D_d': D, 'G_d': G, 'strict': G < D, 'P2': str(P2), 'Pmu': str(Pm), 'two_algebra': r2, 'mu_algebra': rm})
    return {'word': w, 'mu': mu, 'c': c, 'ordinary': ordinary, 'blocks': blocks, 'excluded': any((b['strict'] for b in blocks)), 'excluded_by_divisibility': any((b['G_d'] % b['D_d'] for b in blocks))}

def main():
    failures = [(1, 1, 1, 1, 1, 7), (1, 1, 1, 1, 4, 4), (1, 1, 1, 6, 1, 2), (1, 1, 1, 1, 1, 1, 4, 4), (1, 1, 1, 1, 1, 1, 1, 9), (1, 1, 1, 1, 1, 7, 1, 3), (1, 1, 1, 2, 1, 2, 1, 7), (1, 1, 2, 1, 5, 3, 1, 2)]
    out = {'repairs': [matched(w) for w in failures], 'mandatory': [matched(w) for w in ((1, 3), (3, 1, 3, 3, 1, 1))], 'controls': []}
    data = json.loads(DATA.read_text())
    controls = [(n, w, mu, c) for n, w, mu, c in data['sources'] if len(w) <= 10]
    controls += [('interleaving ' + str(i + 1), bits_to_word(list(map(int, b))), 3, 1) for i, b in enumerate(data['controls']['short_interleaved_words'])]
    h = data['controls']['high_control']
    controls += [('offset 5077565', bits_to_word(list(map(int, h['word']))), 3, h['c'])]
    for n, w, mu, c0 in controls:
        D, ns = label_numerators(w, mu, c0)
        q = D // gcd(D, ns[0])
        c = c0 * q
        rec = matched(w, mu, c)
        rec['name'] = n
        out['controls'].append(rec)
    require(all((r['excluded_by_divisibility'] for r in out['repairs'])), "failed obligation: all((r['excluded_by_divisibility'] for r in out['repairs']))")
    require(not any((r['excluded_by_divisibility'] for r in out['controls'])), "failed obligation: not any((r['excluded_by_divisibility'] for r in out['controls']))")
    (OUT / 'matched_components.json').write_text(json.dumps(out, indent=2) + '\n')
    print('REPAIRS', [(r['word'], [(b['d'], b['D_d'], b['G_d']) for b in r['blocks']], r['excluded']) for r in out['repairs']])
    print('MANDATORY', [(r['word'], [(b['d'], b['D_d'], b['G_d']) for b in r['blocks']], r['excluded']) for r in out['mandatory']])
    print('CONTROLS', len(out['controls']), sum((r['excluded'] for r in out['controls'])))
if __name__ == '__main__':
    main()
