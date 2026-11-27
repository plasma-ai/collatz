"""Literal common-phase pencils, full triangle phases and surviving repairs."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd

from .exact import (CONTROLS, annular, coefficients, control_word, cycle,
                    floor_log2, flog, load, need, norm, strip)


def placements(xs, boundary):
    hs = [floor_log2(x/boundary) for x in xs]
    H = max(hs)
    ls = [1 << (H-h) for h in hs]
    return ls, [l*x for l, x in zip(ls, xs)]


def intervals(xs, low, high):
    cuts = {low, high}
    for x in xs:
        event = x/F(2)**floor_log2(x/low)
        if low < event < high:
            cuts.add(event)
    ordered = sorted(cuts)
    return [(a+b)/2 for a, b in zip(ordered, ordered[1:])]


def pencil_absence(w, q=3, epsilon=1):
    eps, D, d, ns, xs = cycle(w, q, epsilon)
    count = phases = zeros = 0
    least = gap = None
    for i, a in enumerate(w):
        if a != 1:
            continue
        j = (i+1) % len(w)
        low, high = max(F(ns[i]), F(ns[j], 2)), min(F(2*ns[i]), F(ns[j]))
        if low >= high:
            continue
        # Numerator coordinates avoid fractions in the exhaustive inner loop.
        for cut in intervals(list(map(F, ns)), low, high):
            hs = [flog(n*cut.denominator, cut.numerator) for n in ns]
            H = max(hs)
            ls = [1 << (H-h) for h in hs]
            need(ls[i] == 2*ls[j], 'one common phase has the literal anchor weights')
            un = [n*l for n, l in zip(ns, ls)]
            values, legal = set(), True
            for k in range(len(w)):
                if k in (i, j):
                    continue
                cs = [ls[j]-ls[k], ls[k]-ls[i], ls[i]-ls[j]]
                g = gcd(*cs)
                legal = legal and g > 0 and g & (g-1) == 0
                cs = [c//g for c in cs]
                v = sum(c*un[t] for c, t in zip(cs, (i, j, k)))
                legal = legal and sum(cs) == sum(c*ls[t] for c, t in zip(cs, (i, j, k))) == 0
                legal = legal and gcd(*cs) == 1
                count += 1
                if v == 0:
                    zeros += 1
                else:
                    values.add(strip(v))
            need(legal, 'every pencil member uses its actual primitive coefficients')
            need(all(v >= d for v in values), 'every nonzero pencil member is nonstrict')
            ordered = sorted(values)
            if ordered:
                least = ordered[0] if least is None else min(least, ordered[0])
            gaps = [b-a for a, b in zip(ordered, ordered[1:])]
            need(all(z >= 2*d for z in gaps), 'every distinct norm gap in this common pencil is at least two')
            if gaps:
                gap = min(gaps) if gap is None else min(gap, min(gaps))
            phases += 1
    return {'phases': phases, 'members': count, 'zeros': zeros,
            'least_norm': str(F(least, d)) if least else None,
            'least_gap': str(F(gap, d)) if gap else None}


def triangle_absence(w, q=3, epsilon=1):
    eps, D, d, ns, xs = cycle(w, q, epsilon)
    ls, us = annular(xs)
    order = sorted(range(len(w)), key=us.__getitem__)
    pairs = [strip(ns[i]-ns[j]) for i, j in combinations(range(len(w)), 2)]
    need(all(v >= d for v in pairs), 'every ordinary pair is nonzero and nonstrict')
    least = None
    count = zeros = 0
    legal = passing = True
    for i, j, k in combinations(order, 3):
        for phase in range(3):
            ids = (i, j, k) if phase == 0 else ((j, k, i) if phase == 1 else (k, i, j))
            weights = {i: ls[i] << (phase > 0), j: ls[j] << (phase > 1), k: ls[k]}
            a, b, c = (weights[t] for t in ids)
            cs = [b-c, c-a, a-b]
            g = gcd(*cs)
            cs = [v//g for v in cs] if g else [1, -2, 1]
            v = sum(c*weights[t]*ns[t] for c, t in zip(cs, ids))
            legal = legal and sum(cs) == sum(c*weights[t] for c, t in zip(cs, ids)) == 0
            legal = legal and gcd(*cs) == 1
            count += 1
            if v == 0:
                zeros += 1
            else:
                z = strip(v)
                passing = passing and z >= d
                least = z if least is None else min(least, z)
    need(legal and passing, 'all three realizable phases per triple use legal primitive nonstrict values')
    return {'pairs': len(pairs), 'triangle_presentations': count, 'zeros': zeros,
            'minimum_norm': str(F(min(pairs+[least] if least else pairs), d))}


def repairs():
    w = load('C')
    eps, D, d, ns, xs = cycle(w)
    need(norm(xs[11]-xs[20]) < F(387, 1000), 'C has a strict ordinary pair: the pair alternative is not refuted')
    ls, us = annular(xs)
    ids, cs = coefficients((5, 0, 7), ls, us)
    need(ids == (5, 0, 7) and cs == [3, -1, -2] and ls[0] == ls[2], 'C bounded repair uses an original legal triangle and pair')
    c = {0: 3, 2: -2, 5: -3, 7: 2}
    need(gcd(*c.values()) == 1 and sum(c.values()) == sum(a*ls[i] for i, a in c.items()) == 0,
         'C bounded repair is primitive and satisfies both annular equations')
    value = sum(a*us[i] for i, a in c.items())
    need(0 < norm(value) < F(498, 1000), 'C bounded pair-plus-triangle certificate')
    records = {'C_pair': str(norm(xs[11]-xs[20])), 'C_bounded': str(norm(value))}
    eps, D, d, ns, xs = cycle(load('F'))
    need(all(strip(ns[i]-ns[j]) >= d for i, j in combinations(range(len(xs)), 2)), 'F survives the complete ordinary-pair filter')
    # These four powers admit a common boundary; its midpoint reconstructs
    # every other label as well, not four independent congruence edges.
    fixed = {8: 1 << 34, 9: 1 << 33, 14: 1 << 31, 27: 1 << 27}
    low = max(fixed[i]*xs[i]/2 for i in fixed)
    high = min(fixed[i]*xs[i] for i in fixed)
    need(low < high, 'F witnesses share a nonempty common annulus phase')
    boundary = (low+high)/2
    # Integer weights are already fixed at this scale; the remaining weights
    # are powers of two relative to it, possibly rational until common clearing.
    weights = [F(2)**(-floor_log2(x/boundary)) for x in xs]
    need(all(weights[i] == v for i, v in fixed.items()), 'F actual common boundary realizes the stated weights')
    c = {8: 51, 9: -99, 14: -16, 27: 64}
    need(sum(c.values()) == sum(a*weights[i] for i, a in c.items()) == 0 and gcd(*c.values()) == 1,
         'F gap repair retains the actual four-label primitive vector')
    value = sum(a*weights[i]*xs[i] for i, a in c.items())
    need(0 < norm(value) < F(151, 1000), 'F pair-filtered phase repair is strict')
    raw = []
    actual = []
    for k in (27, 14):
        r = weights[k]/weights[9]
        t = -xs[8]-1+r*(xs[k]+(1-xs[8])/2)
        raw.append(t)
        ids = (8, 9, k)
        cs = [int(weights[9]-weights[k]), int(weights[k]-weights[8]), int(weights[8]-weights[9])]
        common = gcd(*cs)
        vector = {j: a//common for j, a in zip(ids, cs)}
        numerator = sum(a*int(weights[j])*ns[j] for j, a in vector.items())
        need(numerator != 0 and norm(F(numerator, d)) == norm(t), 'F literal primitive pencil member agrees with its formula')
        actual.append((numerator, vector))
    need(all(raw) and 0 < abs(norm(raw[0])-norm(raw[1])) < 2, 'F two actual same-phase pencil norms have a strict distinct gap')
    (v, left), (z, right) = actual
    p = (1 if v > 0 else -1)*(abs(z)//strip(z))
    q = -(1 if z > 0 else -1)*(abs(v)//strip(v))
    combined = {j: p*left.get(j, 0)+q*right.get(j, 0) for j in fixed}
    common = gcd(*combined.values())
    combined = {j: a//common for j, a in combined.items()}
    need(combined == c or combined == {j: -a for j, a in c.items()}, 'F stated certificate is exactly the primitive signed unit difference')
    records['F_gap'] = str(abs(norm(raw[0])-norm(raw[1])))
    records['F_certificate'] = str(norm(value))
    return records


def pencil_refutation():
    w = load('C')
    eps, D, d, ns, xs = cycle(w)
    need(eps == 1 and min(xs) > 1 and len(w) == 306 and sum(w) == 485 and d.bit_length() == 476,
         'C is the stated primitive proper positive literal source')
    r = pencil_absence(w)
    need((r['phases'], r['members'], r['zeros']) == (41528, 12624512, 0), 'C complete phase and member counts')
    need(F(4956, 1000) < F(r['least_norm']) < F(4957, 1000), 'C least pencil norm lies in (4.956,4.957)')
    need(F(2106, 1000) < F(r['least_gap']) < F(2107, 1000), 'C least within-pencil norm gap lies in (2.106,2.107)')
    return {'refutation': r, 'repairs': repairs()}


def triangle_refutation():
    out = {}
    for name, lower in (('W2', 1561), ('W4', 2873), ('P', 1519)):
        w = load(name)
        eps, D, d, ns, xs = cycle(w)
        need(eps == 1 and min(xs) > 1 and len(w) == 306 and sum(w) == 485 and d.bit_length() == 476,
             'moving-annulus refutation uses an actual proper positive source')
        r = triangle_absence(w)
        need(r['pairs'] == 46665 and r['triangle_presentations'] == 14186160 and r['zeros'] == 0,
             'complete three phases for every triple, plus all ordinary pairs')
        need(F(lower, 1000) < F(r['minimum_norm']) < F(lower+1, 1000), 'exact minimum has its stated rational bracket')
        out[name] = r
    return out


def identities_and_controls():
    out = []
    for q, eps, states in CONTROLS:
        w = control_word(q, eps, states)
        _, _, _, _, xs = cycle(w, q, eps)
        need(xs == states, 'literal positive integer control preserved')
        out.append({'q': q, 'epsilon': eps, 'states': states,
                    'pencils': pencil_absence(w, q, eps),
                    'triangles': triangle_absence(w, q, eps)})
    same = 0
    for name in ('W1', 'W2', 'W3', 'W4', 'P', 'C', 'negative17'):
        w = [1, 1, 1, 2, 1, 1, 4] if name == 'negative17' else load(name)
        eps, D, d, ns, xs = cycle(w)
        for i, a in enumerate(w):
            if a != 1:
                continue
            j = (i+1) % len(w)
            A, B = -xs[i]-eps, (eps-xs[i])/2
            cut = (xs[i]+xs[j])/2
            ls, us = placements(xs, cut)
            vals = [A+F(l, ls[j])*(x+B) for l, x in zip(ls, xs)]
            for k in range(len(w)):
                ell = (k+1) % len(w)
                e = floor_log2(xs[ell]/cut)-floor_log2(xs[k]/cut)
                factor = F(2)**(w[k]+e)
                alpha = 3/factor
                expect = alpha*vals[k]+(1-alpha)*A+F(ls[k], ls[j])*(eps+(2**w[k]-3)*B)/factor
                need(vals[ell] == expect, 'exact temporal pencil forcing with the closing row')
                r = F(ls[k], ls[j])
                need(A+2*r*(xs[k]+B) == 2*vals[k]-A, 'exact phase switch formula')
                if k not in (i, j):
                    ids, cs = coefficients((i, j, k), ls, us)
                    v = sum(c*us[t] for c, t in zip(cs, ids))
                    need((v == 0) == (vals[k] == 0), 'pencil zero agrees with literal primitive triangle')
                    if v:
                        need(norm(v) == norm(vals[k]), 'pencil and primitive triangle have exactly the same norm')
            base = norm(xs[i]+eps)
            need(base == norm(xs[j]-xs[i]), 'one-run base is the actual adjacent pair norm')
            ratios = set()
            t = 2
            while t < len(w) and w[(i+t-1) % len(w)] == 1:
                k = (i+t) % len(w)
                need(xs[k]+eps == F(3, 2)**t*(xs[i]+eps), 'literal shifted one-run progression')
                for boundary in intervals([xs[k]], xs[i], xs[j]):
                    r = F(2)**(floor_log2(xs[j]/boundary)-floor_log2(xs[k]/boundary))
                    v = A+r*(xs[k]+B)
                    need(v == (xs[i]+eps)*(r*(F(3, 2)**t-F(1, 2))-1), 'same-run scalar factorization')
                    if v:
                        m = norm(v)/base
                        need(m.denominator == 1 and int(m) % 2 and int(m) % 3, 'same-run nonzero norms are integer prime-to-six multiples')
                        ratios.add(int(m))
                    same += 1
                t += 1
            ordered = sorted(ratios)
            need(all(b-a >= 2 for a, b in zip(ordered, ordered[1:])), 'distinct same-run multiples have gaps at least two')
    need(same == 15161, 'complete stated same-run fixture presentations')
    return {'integer_controls': out, 'same_run_presentations': same}
