"""Replay bounded signed bridges and their exact changed-forcing targets."""

import json
from collections import Counter
from pathlib import Path

from .cut_spacing import (check_residue_gap, context_cut, find_cut,
                          signed_coordinates, source_values, valuation)


def check_signed_bridges(need):
    ev = Path(__file__).resolve().parents[1]
    data = json.loads((ev/'assets/signed_bridges.json').read_text())
    gates, selected, max_context, rows = Counter(), 0, 0, []
    need([len(g['sources']) for g in data['groups']] == [150, 75, 75], 'declared signed-bridge finite sets')
    words = [tuple(s['word']) for g in data['groups'] for s in g['sources']]
    need(len(set(words)) == 299, '300 input records contain 299 distinct rooted words')
    for group in data['groups']:
        for source in group['sources']:
            word = tuple(source['word'])
            f, xs = source_values(word, need)
            p = signed_coordinates(word, f, xs, need)
            t, a, D, U, h, alpha = (p[k] for k in ('t','a','D','U','h','alpha'))
            need(D % f == 0 and f > 1, 'graph source has full U and missing ordinary S')
            need(min(xs) > f and a < 2*t and len(set(p['H'])) > 1, 'graph source size and changing-height domain')
            need([h[0], U[0]] == group['initial'], 'prescribed signed start')
            need(max(map(abs, h)) <= group['height_bound'], 'entire path height bound')
            need(all(u.denominator == 1 and group['min_u'] <= abs(u) <= group['abs_u_bound'] for u in U),
                 'entire integer U path with declared bounds')
            for i in range(t):
                ell, rr = max(-h[i],0), max(h[i],0)
                ell1, rr1 = max(-h[i+1],0), max(h[i+1],0)
                need(2**alpha[i]*U[i+1] == 3*U[i]+2**ell-2**rr, 'signed graph edge recurrence')
                need((U[i] % 2 == 1) == (h[i] != 0), 'signed graph vertex parity')
                need((alpha[i]+ell1-ell, alpha[i]+rr1-rr) == (word[i],word[i+t]),
                     'both literal exponents reconstructed from graph edge')
            G = D//f
            gates[G] += 1
            q = [0]*t if source['q'] == 'all zero' else source['q']
            need(len(q) == t, 'retained target has exact half length')
            N, prefix = 0, 0
            for i in range(t):
                N += 3**(t-1-i)*2**(prefix+q[i])
                prefix += alpha[i]
            need(N % G == 0, 'actual-forcing target conductor')
            R = R0 = N//G
            physical = []
            for i in range(t):
                need(0 < R < f*p['S'][i] and 0 <= q[i] <= p['H'][i], 'literal target lies in source strip')
                need(valuation(R, 2) == q[i], 'every exact target height')
                physical.append(R >> q[i])
                exponent = alpha[i]+q[(i+1) % t]-q[i]
                need(exponent >= 1, 'positive physical target exponent')
                value = 3*R+f*2**q[i]
                need(value % 2**alpha[i] == 0, 'ordinary literal target edge')
                R = value >> alpha[i]
                need(valuation(3*physical[-1]+f, 2) == exponent, 'target physical valuation')
            need(R == R0 and len(set(physical)) > 1, 'exact nonfixed unedited half seam')
            cut = context_cut(word, f, xs, need)
            need(cut is not None, 'graph source context certificate')
            max_context = max(max_context, cut['length'])
            if source['selected_cut_test']:
                need(find_cut(word, f, xs, need) is not None, 'selected graph dyadic cut')
                need(find_cut(word, f, xs, need, remove_three=True) is not None, 'selected graph mixed cut')
                check_residue_gap(xs, f, need)
                selected += 1
            rows.append(dict(t=t, a=a, gate=G, cut=cut, min_abs_u=int(min(map(abs,U)))))
    need(sum(gates.values()) == 300 and gates[1] == 277 and set(gates) == {1,7,19,29,17021},
         'all declared gate qualifications')
    need(selected == 12 and max_context == 9, 'selected graph subset and longest tested context')
    out = ev/'output'
    out.mkdir(exist_ok=True)
    (out/'signed_bridges.json').write_text(json.dumps(dict(gates=dict(gates), sources=rows), indent=2)+'\n')
