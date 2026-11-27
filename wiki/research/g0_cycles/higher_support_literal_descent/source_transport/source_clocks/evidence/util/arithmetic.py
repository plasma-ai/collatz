"""Targeted replay of algebraic corrections and the affine seed lattice.

All checks survive Python -O. This is author evidence only.
"""
import itertools
import json
from fractions import Fraction
from functools import reduce
from math import gcd

from band_seeds import band
from quotient_recovery import carry, comps, cycle, require, rots


def forcing(w, v, m, b):
    require(len(w) == len(v) and sum(w) == sum(v), 'fixed counts')
    h = [0]
    for i in range(len(w) - 1):
        h.append(h[-1] + v[i] - w[i])
    h = [t - min(h) for t in h]
    x, y = cycle(w, m, b), cycle(v, m, b)
    z = [(1 << h[i]) * y[i] - x[i] for i in range(len(w))]
    for i in range(len(w)):
        require((1 << w[i]) * z[(i + 1) % len(w)] - m * z[i]
                == b * ((1 << h[i]) - 1), 'forcing equation')
    require(all(t.denominator == 1 for t in z)
            == all(t.denominator == 1 for t in y), 'integrality equivalence')
    return h, z


def egcd(a, b):
    if b == 0:
        return abs(a), 1 if a >= 0 else -1, 0
    g, s, t = egcd(b, a % b)
    return g, t, s - (a // b) * t


def difference_bezout(ns):
    g, cs = 0, [0] * len(ns)
    for j in range(1, len(ns)):
        ng, a, b = egcd(g, ns[j] - ns[0])
        cs = [a * c for c in cs]
        cs[j] += b
        cs[0] -= b
        g = ng
    require(sum(cs) == 0 and sum(c * n for c, n in zip(cs, ns)) == g,
            'difference Bezout certificate')
    return g, cs


def affine_lattice(w, m, b):
    xs = cycle(w, m, b)
    q = xs[0].denominator
    ns = [int(t * q) for t in xs]
    g, ds = difference_bezout(ns)
    records = {'word': w, 'm': m, 'b': b, 'q': q, 'numerators': ns, 'gap_gcd': g}
    if m == 3 and set(w) == {1, 2}:
        require(gcd(g, q) == 1 and (2 * abs(b)) % g == 0,
                'binary affine lattice divisibility')
        if b == 1:
            require(g == 2, 'unit binary lattice equals every odd numerator')
            coeffs = []
            for seed in (1, 3, 27):
                t = (seed * q - ns[0]) // 2
                cs = [t * c for c in ds]
                cs[0] += 1
                require(sum(cs) == 1 and sum(c * x for c, x in zip(cs, xs)) == seed,
                        'actual-source seed certificate')
                coeffs.append({'seed': seed, 'coefficients': cs})
            records['integer_seed_certificates'] = coeffs
        i, j = w.index(1), w.index(2)
        constants = []
        for r in (0, 1, 2, 13):
            cs = [0] * len(w)
            cs[j] -= 3 * (r + 1)
            cs[(j + 1) % len(w)] += 4 * (r + 1)
            cs[i] -= 3 * r
            cs[(i + 1) % len(w)] += 2 * r
            value = sum(c * x for c, x in zip(cs, xs))
            require(sum(cs) == 1 and value == (2 * r + 1) * b,
                    'four-phase constant reconstruction')
            constants.append({'r': r, 'value': str(value), 'coefficients': cs})
        records['four_phase_constants'] = constants
    return records


def main():
    out = {}
    controls = [(3, -1, (1, 2)), (3, -1, (1, 1, 1, 2, 1, 1, 4)),
                (5, 1, (1, 1, 5)), (5, 1, (1, 3, 3)), (5, 1, (1, 4)),
                (3, 59, (1, 2, 1, 2, 1, 3)), (3, 281, (5, 1, 2, 3))]
    nforce = 0
    for m, b, w in controls:
        require(all(x.denominator == 1 for x in cycle(w, m, b)), 'ordinary control')
        for v in comps(sum(w), len(w)):
            forcing(w, v, m, b)
            nforce += 1
    out['forcing_word_checks'] = nforce

    # Existing fresh-prime counterexample: both full returns are checked.
    w = (1, 3, 2, 1, 1, 2, 5, 1, 1, 4, 7)
    v = (1, 1, 1, 1, 1, 5)
    x, y = cycle(w, b=59), cycle(v, b=59)
    dw, dv = (1 << sum(w)) - 3 ** len(w), (1 << sum(v)) - 3 ** len(v)
    require(x[0] == 1 and all(t.denominator == 1 for t in x + y), 'L2561 input')
    require(dw % 5 != 0 and dv % 5 == 0 and len(v) < len(w), 'fresh target prime')
    out['fresh_prime_replay'] = {'source_D': dw, 'target_D': dv,
                                  'target_values': list(map(str, y)),
                                  'source_rank': [len(w), str(max(x))],
                                  'target_rank': [len(v), str(max(y))]}

    # Exact actual-arc criterion does not assume the arc determinant divides D.
    arc_checks, admitted = 0, []
    for m, b, w in controls + [(3, 1, (1,) * 12 + (2, 3, 7))]:
        for shift, wr in enumerate(rots(w)):
            xs = cycle(wr, m, b)
            q = xs[0].denominator
            for k in range(1, len(wr)):
                u = wr[:k]
                a = sum(u)
                du = (1 << a) - m ** k
                root = Fraction(b * carry(u, m), du)
                gap = xs[k] - xs[0]
                require(root == xs[0] + (1 << a) * gap / du, 'actual arc identity')
                require(((q * gap) % abs(du) == 0) == (q % root.denominator == 0),
                        'arc conductor containment')
                arc_checks += 1
                if root.denominator == 1 and root > 0 and len(set(u)) > 1:
                    admitted.append({'source': w, 'm': m, 'b': b, 'shift': shift,
                                     'prefix': u, 'root': str(root), 'gap': str(gap), 'D_u': du})
    out['arc_checks'] = arc_checks
    out['arc_admitted_nonconstant_words'] = admitted

    # Determinant/repetition factor identity, including ramification.
    d, rep = 5, 5
    E = ((1 << 25) - 3 ** 15) // d
    require(E == 3841105 and gcd(d, E) == 5 and E % 25 != 0, 'ramified example')
    out['ramified_example'] = {'sub': [3, 5], 'rep': rep, 'small_D': d,
                                'E': E, 'whole_D': d * E, 'gcd': gcd(d, E)}

    lattices = []
    for m, b, start in [(3, 1, (1,) * 12 + (2, 3, 7))] + controls:
        w = start
        seen = {w}
        for _ in range(4):
            w, _ = band(w, m, b)
            if w in seen:
                break
            seen.add(w)
            lattices.append(affine_lattice(w, m, b))
    out['affine_lattices'] = lattices
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
