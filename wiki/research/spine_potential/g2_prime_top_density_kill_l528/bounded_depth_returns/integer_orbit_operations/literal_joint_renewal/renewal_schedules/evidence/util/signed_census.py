"""Apply a fixed two-native-generator output norm to paid renewal.

This is a use of the given geometric interface, not full-kernel optimization.
Output qualities are reconstructed, and input-quality prices are kept separate.
"""

from __future__ import annotations
import itertools
import json
from fractions import Fraction as F
from math import gcd

from renewal_support import ca

from renewal_support import canonical, lit


def signed_target(z, u, v, row):
    a, b = u['local']
    c, d = v['local']
    r, s = row['a'], row['b']
    det = a * d - b * c
    m0, l0 = d * r - c * s, -b * r + a * s
    h0 = gcd(m0, l0)
    ca.need(det and det % h0 == 0, 'complete signed local content')
    ca.need(
        m0 * a + l0 * c == det * r and m0 * b + l0 * d == det * s,
        'full signed combination',
    )
    Pu, Pv = max(a, abs(b)), max(c, abs(d))
    pi = F(Pu * abs(m0) + Pv * abs(l0), abs(det))
    piQ = (F(Pu, u['Q']) * abs(m0) + F(Pv, v['Q']) * abs(l0)) / abs(det)
    original = ca.original(z['n'], z['p'], z['t'], z['s'], z['C'], row)

    def pullg(x, y):
        return gcd(z['p'] ** z['s'] * x, z['C'] * x + 2 ** z['t'] * y)

    gu, gv, gw = pullg(a, b), pullg(c, d), pullg(r, s)
    Au, Bu = u['ray']
    Av, Bv = v['ray']
    Aw, Bw = original['A'], original['B']
    ca.need(
        m0 * gu * Au + l0 * gv * Av == det * gw * Aw
        and m0 * gu * Bu + l0 * gv * Bv == det * gw * Bw,
        'complete original signed pullback',
    )
    ca.need(pi >= row['P'], 'output norm pays intrinsic norm')
    return dict(
        **original,
        pi=pi,
        Npi=pi / original['Q'],
        piQ=piQ,
        m0=m0,
        l0=l0,
        h0=h0,
        det=det,
        original_gcds=(gu, gv, gw),
    )


def run():
    n = 109777992601182043
    hs, D = lit.complete_history(n)
    olddesc = [(57, 57, 66, 57, 1), (76, 53, 82, 62, 3)]
    old = [canonical(n, 3, d, hs[70]) for d in olddesc]
    R0 = F(old[0]['price'] * old[1]['price']) / (old[0]['Q'] * old[1]['Q'])
    odds = [t for t in range(n.bit_length() + 1, 91) if hs[t]['x'] % 2]
    result = []
    for i, j in itertools.pairwise(odds):
        t = j + 1
        if t <= 70 or j - i > 2 or D[t] != 3 * ca.v2(hs[t]['x'] + 1):
            continue
        descs = [(k, k, k + 1, k + 1, hs[k]['s']) for k in (i, j)]
        basis = [canonical(n, 3, d, hs[t]) for d in descs]
        ca.need(basis[0]['ray'] != basis[1]['ray'], 'native independent generators')
        rr = ca.census(hs[t]['x'])
        targets = []
        for r in rr:
            q = signed_target(hs[t], *basis, r)
            ca.need(q['pi'] <= 49 * q['P'], 'retained uniform output estimate')
            if q['Q'] >= F(1, 2):
                targets.append(q)
        targets.sort(key=lambda q: (q['Npi'], q['A'], q['B']))
        winners = targets[:2]
        ca.need(len(winners) == 2, 'finite useful output pair')
        exact = winners[1]['Npi'] < F(hs[t]['x'], 2 * n)
        R = winners[0]['Npi'] * winners[1]['Npi']
        J = (R / R0) ** 2 * F(hs[70]['x'], hs[t]['x'])
        item = dict(
            i=i,
            j=j,
            t=t,
            X=hs[t]['x'],
            basis=basis,
            winners=winners,
            R=R,
            J=J,
            complete_for_this_basis=exact,
            same_original=old[0]['ray'] in [(q['A'], q['B']) for q in winners]
            or old[1]['ray'] in [(q['A'], q['B']) for q in winners],
        )
        result.append(item)
        print(
            json.dumps(
                dict(
                    t=t,
                    J=float(J),
                    exact=exact,
                    same=item['same_original'],
                    outputs=[
                        dict(
                            row=(q['a'], q['b']),
                            Q=float(q['Q']),
                            distortion=float(q['pi'] / q['P']),
                            input_tax=float(q['piQ'] / q['Npi']),
                        )
                        for q in winners
                    ],
                )
            ),
            flush=True,
        )
    return dict(n=n, R0=R0, cases=result)
