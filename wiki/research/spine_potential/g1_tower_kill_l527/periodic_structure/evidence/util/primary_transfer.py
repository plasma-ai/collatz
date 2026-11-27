"""Replay primary-only exponent doubling from actual integral control cycles.

Each new clock is recomputed. Full preservation of the old exact primary
square is imposed in addition to the precision required by that new clock.
The new bank, size endpoint and decoder are separate filters.
"""
from checks import check
import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path
from parity_repunit import clocks, wcap, vp
from repunit_factors import decode
controls = json.loads((Path(__file__).resolve().parents[1] / 'output' / 'dual_selector.json').read_text())['systems']
rows = []
for name, q, s in [('negative', 3, -1), ('five', 5, 1)]:
    for old in controls[name]['admissions']:
        if old['eta'] != 0:
            continue
        d, e, u, c, eps = (old[k] for k in ('d', 'e', 'u', 'w', 'eps'))
        x = 1 << e
        F = c * x * x - s * x + s * eps
        a = vp(F, q)
        for dp in sorted({d, d + 1, 2 * d}):
            ep, epsp, eta = (2 * e, -1, 0)
            xp = x * x
            Q, A, B = (q ** dp, 2, q ** dp - 2)
            I = clocks(Q, A, 2 * ep, s)
            item = {'system': name, 'old': {'d': d, 'e': e, 'u': u, 'c': c, 'eps': eps, 'F': F, 'valuation': a}, 'new': {'d': dp, 'e': ep, 'eps': epsp, 'eta': eta}, 'clocks': list(I)}
            admitted = []
            for up in range(I[0], I[1] + 1):
                kp = vp(xp + epsp, q)
                nclock = dp * up - kp
                if nclock <= 0:
                    continue
                n = max(2 * a, nclock)
                M = q ** n
                vnew = s * (xp - epsp) * pow(2 * xp * xp, -1, M) % M or M
                cnew = 2 * vnew
                Fn = cnew * xp * xp - s * xp + s * epsp
                J = F * F // gcd(F * F, Fn)
                G = J * Fn // (F * F)
                check(J % q != 0 and J * Fn == G * F * F, 'J % q != 0 and J * Fn == G * F * F')
                check(vp(Fn, q) >= n, 'vp(Fn, q) >= n')
                cap = wcap(Q, A, ep, 0, s, epsp, up)
                value = cnew * (xp + epsp) - s
                check(value > 0 and vp(value, 2) == 0, 'value > 0 and vp(value, 2) == 0')
                record = {'u': up, 'k': kp, 'clock_precision': nclock, 'preserved_precision': 2 * a, 'required': n, 'cnew': cnew, 'D_reduced': J, 'G_reduced': G, 'valuation_new': vp(Fn, q), 'W': str(cap), 'small': cnew <= cap, 'bank': value % B == 0}
                if record['small'] and record['bank']:
                    z = (xp + epsp) * Fn // Q ** up
                    check((xp + epsp) * Fn % Q ** up == 0, '(xp + epsp) * Fn % Q ** up == 0')
                    record['n'] = value // B
                    record['m'] = (A ** up * z - s) // B
                    verdict, cycle = decode(Q, s, 1, up, 2 * ep, z)
                    record['decoder'] = verdict
                    if cycle:
                        record['cycle'] = cycle
                admitted.append(record)
            item['candidates'] = admitted
            rows.append(item)
(Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(rows, indent=2) + '\n')
print(json.dumps(rows), flush=True)
