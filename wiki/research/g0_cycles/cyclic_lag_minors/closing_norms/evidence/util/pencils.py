from support import require

"""Exact first tests of root-preserving resultant pencils.

Author checks only. No word census, no inferred uniform height bound.
"""
from pathlib import Path
import sys
sys.set_int_max_str_digits(0)
from depth_audit import sp, z, S
from full_resultants import test as old_test
from matched_components import matched
from support import DATA, bits_to_word, label_numerators, OUTPUT
from math import gcd, factorial
from functools import reduce
import json
OUT = OUTPUT
lam = sp.symbols('lam')

def polynomials(w, mu=3, c=1):
    K, A = (len(w), sum(w))
    B = 0
    R2 = Rm = 0
    for j, a in enumerate(w):
        R2 += c * 2 ** B * z ** (K - 1 - j)
        Rm += c * mu ** (K - 1 - j) * z ** B
        B += a
    return [(z ** K - 2 ** A, R2, mu), (z ** A - mu ** K, Rm, 2)]

def leading_test(P, R, v):
    n = int(sp.degree(P, z))
    D = int(P.subs(z, v))
    s = int(R.subs(z, v))
    Q, rem = sp.div(R - s, z - v, z)
    require(rem == 0, 'failed obligation: rem == 0')
    trace_Q = n * int(Q.subs(z, 0))
    leading = (-1) ** n * D
    next_coeff = (-1) ** n * (D * trace_Q - s * int(sp.diff(P, z).subs(z, v)))
    require(next_coeff % n == 0, 'failed obligation: next_coeff % n == 0')
    normalized = next_coeff // n
    return {'rank': n, 'closing_value': D, 'S_c': s, 'leading': leading, 'next': next_coeff, 'normalized_trace': normalized, 'gcd_D_next': gcd(D, next_coeff), 'gcd_D_normalized': gcd(D, normalized)}

def pencil(P, R, v):
    rec = leading_test(P, R, v)
    n = rec['rank']
    F = sp.Poly(sp.resultant(P, R + lam * (z - v), z), lam)
    co = [int(F.nth(j)) for j in range(n + 1)]
    require(co[-1] == rec['leading'] and co[-2] == rec['next'], "failed obligation: co[-1] == rec['leading'] and co[-2] == rec['next']")
    C = reduce(gcd, co)
    vals = [int(F.eval(j)) for j in range(n + 1)]
    value_gcd = reduce(gcd, vals)
    require(value_gcd % C == 0, 'failed obligation: value_gcd % C == 0')
    require(factorial(n) * C % value_gcd == 0, 'failed obligation: factorial(n) * C % value_gcd == 0')
    d = abs(rec['closing_value'])
    h = gcd(d, rec['S_c'])
    require(C % h == 0 and d % C == 0, 'failed obligation: C % h == 0 and d % C == 0')
    require(sp.prod(sp.factorint(C)) == sp.prod(sp.factorint(h)), 'failed obligation: sp.prod(sp.factorint(C)) == sp.prod(sp.factorint(h))')
    rec.update(coefficients_low_to_high=co, content=C, values_zero_to_rank=vals, value_gcd=value_gcd, gcd_D_value_gcd=gcd(d, value_gcd))
    return rec

def run_word(w, mu=3, c=1, full=True):
    K, A = (len(w), sum(w))
    D = 2 ** A - mu ** K
    s = c * S(w, mu)
    rs = [(pencil if full else leading_test)(P, R, v) for P, R, v in polynomials(w, mu, c)]
    top_gcd = gcd(abs(D), gcd(rs[0]['next'], rs[1]['next']))
    require(top_gcd == gcd(D, gcd(A, K) * s), 'failed obligation: top_gcd == gcd(D, gcd(A, K) * s)')
    normalized_gcd = gcd(abs(D), gcd(rs[0]['normalized_trace'], rs[1]['normalized_trace']))
    require(normalized_gcd == gcd(D, s), 'failed obligation: normalized_gcd == gcd(D, s)')
    out = {'word': w, 'mu': mu, 'c': c, 'A': A, 'K': K, 'D': D, 'S_c': s, 'closure_gcd': gcd(D, s), 'joint_top_gcd': top_gcd, 'joint_normalized_gcd': normalized_gcd, 'pencils': rs}
    if full:
        C = gcd(rs[0]['content'], rs[1]['content'])
        require(C % gcd(D, s) == 0 and top_gcd % C == 0, 'failed obligation: C % gcd(D, s) == 0 and top_gcd % C == 0')
        if gcd(D, gcd(A, K)) == 1:
            require(C == gcd(D, s), 'failed obligation: C == gcd(D, s)')
        out['joint_content'] = C
    return out

def main():
    out = {'tests': [], 'controls': [], 'ramification': []}
    tests = [(1, 1, 3), (1, 3), (2, 3, 3, 2, 1, 2, 1, 1), (1, 1, 1, 6, 1, 2), (1, 1, 1, 1, 4, 4), (3, 1, 3, 3, 1, 1)]
    for w in tests:
        rec = run_word(w)
        rec['old_G'] = old_test(w)['G']
        out['tests'].append(rec)
        print('PENCIL', w, 'D', rec['D'], 'S gcd', rec['closure_gcd'], 'old G', rec['old_G'], 'content', rec['joint_content'], flush=True)
    for w in ((3, 3, 3, 3, 3), (2, 4, 3, 3, 3), (1, 5, 3, 3, 3), (4, 2, 3, 3, 3), (1, 1, 1, 1, 11), (1, 2, 3, 4, 5)):
        rec = run_word(w)
        if w == (3, 3, 3, 3, 3):
            rec['matched_components'] = matched(w)
        out['ramification'].append(rec)
        print('RAMIFIED', w, 'gcd', rec['closure_gcd'], 'top', rec['joint_top_gcd'], 'content', rec['joint_content'], flush=True)
    data = json.loads(DATA.read_text())
    controls = [(n, w, mu, c) for n, w, mu, c in data['sources'] if len(w) <= 10]
    controls += [('interleaving ' + str(i + 1), bits_to_word(list(map(int, b))), 3, 1) for i, b in enumerate(data['controls']['short_interleaved_words'])]
    h = data['controls']['high_control']
    controls += [('offset 5077565', bits_to_word(list(map(int, h['word']))), 3, h['c'])]
    for name, w, mu, c0 in controls:
        D, ns = label_numerators(w, mu, c0)
        q = D // gcd(D, ns[0])
        c = c0 * q
        rec = run_word(w, mu, c, full=False)
        rec['name'] = name
        require(rec['closure_gcd'] == abs(rec['D']), "failed obligation: rec['closure_gcd'] == abs(rec['D'])")
        require(all((r['normalized_trace'] % rec['D'] == 0 for r in rec['pencils'])), "failed obligation: all((r['normalized_trace'] % rec['D'] == 0 for r in rec['pencils']))")
        out['controls'].append(rec)
    print('CONTROLS', len(out['controls']), 'preserved', flush=True)
    (OUT / 'pencils.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()
