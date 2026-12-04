"""Twin signed sums and exact counterexamples to three restricted selectors."""

import json
from fractions import Fraction as F
from itertools import islice
from math import gcd
from pathlib import Path

from .model import legal_heights, numerator, profile


def check_twin_selection(need):
    ev = Path(__file__).resolve().parents[1]
    native = json.loads((ev/'assets/modular_transport.json').read_text())['sources']
    pins = {'forcing47': (7,0,0,0,None), 'forcing103427': (6,None,0,0,0),
            'forcing2617': (16,None,0,0,None), 'forcing5063': (1,0,0,0,None),
            'corridor233': (12,0,0,0,0), 'projection233': (26,0,None,None,None),
            'sparse62167915': (27,None,None,None,0)}
    counted = 0
    rows = []
    for source in native:
        p = profile(source['word'])
        t, c, D, M = (p[k] for k in ('t','c','D','M'))
        H, h = p['H'][:t], p['h'][:t]
        sigma = [(v > 0)-(v < 0) for v in h]
        weights = [c[i]*(2**H[i]-1) for i in range(t)]
        need(D*p['S'][0] == 2*sum(c)+sum(weights), 'twin S signed-sum identity')
        need(M*p['U'][0] == sum(s*w for s,w in zip(sigma,weights,strict=True)), 'twin U signed-sum identity')
        need((sum(s*w for s,w in zip(sigma,weights,strict=True)) % M == 0)
             == all(u.denominator == 1 for u in p['U']), 'source sign vector uses entire M')
        for q in islice(legal_heights(p['alpha'], H), 100):
            need(2*numerator(c,q) == D*p['S'][0]+sum(c[i]*(2**(q[i]+1)-1-2**H[i]) for i in range(t)),
                 'twin target signed-sum identity')
        if source['name'] not in pins:
            continue
        G = D//gcd(source['f'], D)
        targets = [q for q in legal_heights(p['alpha'],H) if numerator(c,q) % G == 0]
        P, Q = 2**p['ell'][0]*p['x'][0], 2**p['rr'][0]*p['x'][t]
        counts = [len(targets),0,0,0,0]
        for q in targets:
            counts[1] += all(q[i] in (0,H[i]) for i in range(t))
            agrees = [(2**(q[i]+1)-1-2**H[i] > 0) == (sigma[i] > 0) for i in range(t) if H[i]]
            counts[2] += all(agrees)
            counts[3] += not any(agrees)
            counts[4] += min(P,Q) < F(numerator(c,q),D) < max(P,Q)
        need(all(wanted is None or got == wanted for got,wanted in zip(counts,pins[source['name']],strict=True)),
             'complete selector counterexample target sets')
        rows.append(dict(name=source['name'], gate=G, targets=counts[0], corners=counts[1],
                         sigma=counts[2], antisigma=counts[3], between=counts[4]))
        counted += 1
    need(counted == len(pins), 'all named restricted-selector controls checked')
    out = ev/'output'
    out.mkdir(exist_ok=True)
    (out/'twin_selection.json').write_text(json.dumps(rows,indent=2)+'\n')
