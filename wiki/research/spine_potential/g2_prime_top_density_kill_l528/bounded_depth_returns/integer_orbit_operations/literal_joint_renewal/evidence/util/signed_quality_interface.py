"""Signed output geometry versus the literal input reciprocal-quality price."""

from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd
from support import output_path

from pc_coupled import quality, v
from reserve_replay import canonical, lit


def transfer():
    n = 1783422971
    i = 47
    j = 48
    t = j + 1
    hs = lit.history(n, 60)
    lit.need(
        hs[i]['x'] % 2 and hs[j]['x'] % 2 and j - i - 1 in (0, 1),
        'native short odd gap',
    )
    atoms = [canonical(n, 3, (k, k, k + 1, k + 1, hs[k]['s']), hs[t]) for k in (i, j)]
    target = canonical(n, 3, (49, 35, 52, 48, 1), hs[t])
    (a, b), (c, d) = [r['local'] for r in atoms]
    r, s = target['local']
    det = a * d - b * c
    m0, l0 = d * r - c * s, -b * r + a * s
    h = gcd(m0, l0)
    lit.need(h and det % h == 0, 'complete signed content divides determinant')
    lit.need(
        (m0 // h * a + l0 // h * c, m0 // h * b + l0 // h * d)
        == (det // h * r, det // h * s),
        'exact divided integer output',
    )
    pi = F(atoms[0]['price'] * abs(m0) + atoms[1]['price'] * abs(l0), abs(det))
    pi_Q = (
        F(atoms[0]['price'] * abs(m0)) / atoms[0]['Q']
        + F(atoms[1]['price'] * abs(l0)) / atoms[1]['Q']
    ) / abs(det)
    output_N = F(target['price']) / target['Q']
    lit.need(
        target['price'] <= pi <= 49 * target['price'], 'native normalized output norm'
    )
    lit.need(
        pi / target['Q'] <= 49 * output_N,
        'output-quality price has the same distortion',
    )
    lit.need(
        pi_Q > 49 * output_N,
        'input reciprocal qualities do not inherit that distortion',
    )
    return dict(
        n=n,
        cut=t,
        atoms=atoms,
        target=target,
        pi=pi,
        pi_Q=pi_Q,
        target_N=output_N,
        weighted_transfer_ratio=pi_Q / output_N,
    )


def allrow_tests():
    n = 27
    hs, D = lit.complete_history(n)
    out = []
    for t, B in [(19, 4), (20, 7), (20, 8), (39, 28), (45, 70), (45, 71)]:
        z = hs[t]
        good = []
        lit.need(all(w['x'] >= n for w in hs[: t + 1]), 'entire original floor')
        if t in (19, 20):
            lit.need(D[t] == 3 * v(z['x'] + 1, 2), 'full pd anchors')
        else:
            lit.need(z['x'] % 2 == 0, 'projected even endpoint')
        for a in range(1, B + 1):
            for b in range(-B, B + 1):
                if gcd(a, b) != 1 or a * z['x'] + b == 0:
                    continue
                Q, ray = quality(n, t, z['x'], z['s'], z['C'], a, b)
                if Q >= F(1, 2):
                    good.append(dict(local=(a, b), Q=Q, ray=ray))
        counts = {
            (19, 4): 2,
            (20, 7): 1,
            (20, 8): 2,
            (39, 28): 3,
            (45, 70): 1,
            (45, 71): 2,
        }
        lit.need(
            len(good) == counts[t, B],
            'complete square has the declared number of useful rays',
        )
        out.append(dict(t=t, X=z['x'], B=B, count=len(good), rows=good[:5]))
    return out


if __name__ == '__main__':
    out = dict(transfer=transfer(), allrow=allrow_tests())
    output_path('signed_quality_interface.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
    print(
        json.dumps(
            dict(
                transfer_ratio=out['transfer']['weighted_transfer_ratio'],
                input_Q=[x['Q'] for x in out['transfer']['atoms']],
                output_Q=out['transfer']['target']['Q'],
                allrow=[
                    {k: r[k] for k in ('t', 'X', 'B', 'count')} for r in out['allrow']
                ],
            ),
            default=str,
        )
    )
