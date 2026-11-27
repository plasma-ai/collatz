"""Exact first tests for double-root cancellation and four-exit transport.

Only finite ordinary histories are tested. No global-pd or DIV assertion is
inferred. Required inputs are the displayed seeds and the retained arithmetic.
"""
from collections import Counter
from fractions import Fraction
from functools import reduce
from itertools import combinations
import json
from math import gcd
from pathlib import Path
import sys

UTIL = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
sys.path.insert(0, str(UTIL))
import arithmetic as ar
import kernels as ker


def need(b, message):
    if not b:
        raise AssertionError(message)


def serialize(obj):
    if isinstance(obj, Fraction):
        return [obj.numerator, obj.denominator]
    raise TypeError(type(obj))


def det2(a, b):
    return a[0] * b[1] - a[1] * b[0]


def main():
    stats = Counter()
    samples, zeros, singleton_by_parity, height_examples = [], [], [], []
    previous_Q = None
    for z in list(range(2, 351)) + [704, 77032, 63728128, 13816528]:
        H = ker.generalized_history(z, 650, stop=False)
        # Exclude all exits at or after the first repeated value.
        seen = set()
        first_repeat = len(H)
        for t, row in enumerate(H):
            if row[0] in seen:
                first_repeat = t
                break
            seen.add(row[0])
        E = [e for e in ker.generalized_exits(z, H) if e['T'] < first_repeat]
        triples = set()
        for i in range(len(E) - 2):
            for offsets in ((1, 2), (1, 3), (2, 3), (2, 4), (3, 7)):
                js = (i, i + offsets[0], i + offsets[1])
                if js[-1] < len(E):
                    triples.add(js)
        for js in sorted(triples):
            bank = [E[i] for i in js]
            ks = [e['u'] - e['T'] for e in bank]
            k = min(ks)
            if bank[-1]['T'] + k + 1 >= len(H):
                continue
            w, A, h = ker.double_kernel(z, bank)
            row = ker.mix(w, ker.rows(z, bank, H, k))
            e = ker.val(row, z)
            I = tuple(i for i in range(3) if ks[i] == k)
            stats[str(I)] += 1
            c = gcd(*row)
            need(ar.v2(c) == ar.v2(z), 'exact dyadic full content')
            us = [e['u'] for e in bank]
            if I in ((0, 1), (0, 2)):
                need(e != 0 and ar.v2(e // c) == us[2], 'mixed tied-minimum precision')
                singleton_by_parity.append([z, [ee['T'] for ee in bank], list(I)])
            if e == 0:
                zeros.append(dict(z=z, times=[ee['T'] for ee in bank],
                                  ys=[ee['y'] for ee in bank], ks=ks, w=w, row=row))
            else:
                Q = ar.Qfrac(row, z)
                need(Q <= z, 'integer consumer')
                if len(samples) < 12 and len(I) > 1:
                    samples.append(dict(z=z, times=[ee['T'] for ee in bank], ks=ks,
                                        affected=I, w=w, row=row, content=c,
                                        precision=ar.v2(e // c), Q=Q,
                                        price=ker.price(w, z, bank)))
            if len(I) == 3:
                ns = [ee['a'] * z + ee['b'] for ee in bank]
                rs = [Fraction(ee['a'], nn) for ee, nn in zip(bank, ns)]
                gs = [Fraction(ker.coeff(ee, z)[1], nn) *
                      (2 + Fraction(1, ee['q'])) for ee, nn in zip(bank, ns)]
                delta = ((rs[1] - rs[2]) * gs[0] +
                         (rs[2] - rs[0]) * gs[1] +
                         (rs[0] - rs[1]) * gs[2])
                need(Fraction(e) == Fraction((ns[0] * ns[1] * ns[2]) ** 2, h) * delta,
                     'exact collinearity condition')
                need(rs[0] > rs[1] > rs[2] > 0,
                     'strictly decreasing reciprocal exit coordinate')
                stats['collinearity_identity'] += 1
        for i in range(len(E) - 3):
            bank = E[i:i + 4]
            ns = [ee['a'] * z + ee['b'] for ee in bank]
            aa = [ee['a'] for ee in bank]
            D = lambda j, k: ns[j] * ns[k] * (ns[j] * aa[k] - aa[j] * ns[k])
            # Signed maximal minors for the two moment constraints (n^2, a*n).
            P = {}
            for js in combinations(range(4), 3):
                i0, i1, i2 = js
                v = [0] * 4
                v[i0], v[i1], v[i2] = D(i1, i2), -D(i0, i2), D(i0, i1)
                P[js] = v
            U, V, W = P[0, 1, 2], P[1, 2, 3], P[0, 1, 3]
            # Sliding-bank exchange, before any common or numerical division.
            lhs = [D(1, 3) * x for x in U]
            rhs = [D(1, 2) * x - D(0, 1) * y for x, y in zip(W, V)]
            need(lhs == rhs, 'four-exit Pluecker exchange')
            hs = [reduce(gcd, v) for v in (U, V, W)]
            need(all(hh > 0 for hh in hs), 'nondegenerate moments')
            price = [sum(map(abs, ker.coeff(ee, z))) for ee in bank]
            for shift in range(5):
                RR = ker.rows(z, bank, H, shift)
                rows = [ker.mix(v, RR) for v in (U, V, W)]
                need(tuple(D(1, 3) * x for x in rows[0]) ==
                     tuple(D(1, 2) * x - D(0, 1) * y for x, y in zip(rows[2], rows[1])),
                     'both original-source coordinates transport')
                stats['transport_shifts'] += 1
            # Both earliest failures are priced independently at exactly the
            # same original source; there is no family-free coordinate claim.
            records = []
            for part in (bank[:3], bank[1:]):
                ww, _, _ = ker.double_kernel(z, part)
                k = min(ee['u'] - ee['T'] for ee in part)
                rr = ker.mix(ww, ker.rows(z, part, H, k))
                ev = ker.val(rr, z)
                records.append(None if ev == 0 else dict(
                    times=[ee['T'] for ee in part], k=k, row=rr,
                    content=gcd(*rr), Q=ar.Qfrac(rr, z),
                    price=ker.price(ww, z, part)))
            if all(records) and records[0]['Q'] != records[1]['Q']:
                sign = 'up' if records[1]['Q'] > records[0]['Q'] else 'down'
                stats['Q_' + sign] += 1
                if not any(e['sign'] == sign for e in height_examples):
                    height_examples.append(dict(z=z, sign=sign, banks=records))
            stats['transport_banks'] += 1
    controls = []
    for z, alpha, beta in ((2, 3, 1), (4, 3, -1), (22, 5, 1)):
        H = ker.generalized_history(z, 200, alpha, beta, False)
        E = ker.generalized_exits(z, H, beta)
        for js in combinations(range(min(len(E), 9)), 3):
            bank = [E[i] for i in js]
            ks = [ee['u'] - ee['T'] for ee in bank]
            if len(set(ks)) != 1:
                continue
            w, A, h = ker.double_kernel(z, bank)
            j = ks[0]
            rr = ker.mix(w, ker.rows(z, bank, H, j, beta))
            value = ker.val(rr, z)
            if alpha == 3 and z in (2, 4):
                need(value == 0, 'retained genuine zero cycle')
                period = 2 if z == 2 else 3
                need(all((ee['T'] - bank[0]['T']) % period == 0 for ee in bank),
                     'cycle exits have one phase')
                for h0 in (0, 1):
                    need(sum(wi * ker.coeff(ee, z, beta)[h0] * (1 << ee['T'])
                             for wi, ee in zip(w, bank)) == 0,
                         'exact phase coefficient proves permanent cycle zero')
                for shift in range(10):
                    need(ker.val(ker.mix(w, ker.rows(z, bank, H, shift, beta)), z) == 0,
                         'cycle evaluations vanish at every checked shift')
            if beta == 1:
                ns = [ee['a'] * z + ee['b'] for ee in bank]
                rs = [Fraction(ee['a'], nn) for ee, nn in zip(bank, ns)]
                gs = [Fraction(ker.coeff(ee, z)[1], nn) *
                      (alpha - 1 + Fraction(alpha - 2, ee['q']))
                      for ee, nn in zip(bank, ns)]
                delta = ((rs[1] - rs[2]) * gs[0] +
                         (rs[2] - rs[0]) * gs[1] +
                         (rs[0] - rs[1]) * gs[2])
                need(Fraction(value) == Fraction((ns[0] * ns[1] * ns[2]) ** 2, h) * delta,
                     'map-specific collinearity control')
            controls.append(dict(z=z, alpha=alpha, beta=beta,
                                 times=[ee['T'] for ee in bank], initial_A=A,
                                 value=value))
    return dict(stats=stats, tied_samples=samples, zeros=zeros, controls=controls,
                mixed_tied_minimum_count=len(singleton_by_parity),
                transport_height_examples=height_examples)



def run():
    return main()
