"""Proper-support packet surgeries and their simultaneous/dyadic repair.

Only the four already used source fixtures and two mirror controls are read.
No source census is performed. All requirements remain active under -O.
"""
from collections import Counter
from fractions import Fraction
from math import gcd
from itertools import product
import json

from util.cyclic_compatibility import (
    OWNER, compositions, envelope, primitive_period, profile, q_for_word, require, solve,
)


def kernel_data(p, d):
    D, t = p['D'], p['t']
    g = gcd(D, d)
    S = [d * z for z in p['S'][:t]]
    require(all(z.denominator == 1 for z in S), 'actual ordinary sum row')
    S = list(map(int, S))
    require(S[0] % (d // g) == 0, 'kernel coordinate has the proved divisor')
    sigma = S[0] // (d // g) % g
    # L R = 0 modulo d has exactly g solutions, indexed by R_0.
    kernels = []
    for k in range(g):
        row = [(d // g) * k]
        for alpha in p['alpha'][:t]:
            row.append(3 * pow(1 << alpha, -1, d) * row[-1] % d)
        require(row[-1] == row[0], 'each modular kernel generator closes')
        require((not k) or all(row[:-1]), 'a nonzero kernel vector has full support')
        kernels.append(row[:-1])
    require(kernels[sigma] == [z % d for z in S], 'source kernel class')
    return S, g, sigma


def digital_path(alpha, source, target, d, materialize=False):
    """Scale endpoints, then order proper-support moves along a digital segment.

    Endpoints have the same row residue mod d. Every intermediate row is less
    than d away in each coordinate from a point of the line segment. The
    common scaling makes both values and all forcings strictly positive.
    """
    t = len(alpha)
    require(all((y - x) % d == 0 for x, y in zip(source, target)), 'same component')
    def forcing(row):
        return [(1 << alpha[i]) * row[(i + 1) % t] - 3 * row[i] for i in range(t)]
    fs, ft = forcing(source), forcing(target)
    require(min(source + target + fs + ft) > 0, 'positive endpoint values and forcings')
    shift = 0
    while (1 << shift) * min(source + target) <= d or any(
        (1 << shift) * min(fs[i], ft[i]) <= d * (3 + (1 << alpha[i]))
        for i in range(t)
    ):
        shift += 1
    scale = 1 << shift
    a, b = [[scale * x for x in row] for row in (source, target)]
    delta = [(y - x) // d for x, y in zip(a, b)]
    steps = sum(map(abs, delta))
    result = dict(common_shift=shift, coordinate_steps=steps,
                  positive_value_margin=min(a + b) - d,
                  positive_forcing_margin=min(scale * min(fs[i], ft[i])
                                             - d * (3 + (1 << alpha[i])) for i in range(t)))
    if materialize and steps <= 200000:
        # Events k/|delta_i|: at equal times update coordinates successively.
        # Every such intermediate row remains within d of the same segment.
        import heapq
        heap = [(Fraction(1, abs(z)), i, 1) for i, z in enumerate(delta) if z]
        heapq.heapify(heap)
        row = a[:]
        checked = 0
        while heap:
            time, i, k = heapq.heappop(heap)
            row[i] += d if delta[i] > 0 else -d
            ff = forcing(row)
            require(min(row + ff) > 0 and all(x % d == 0 for x in ff),
                    'every actual digital-path vertex retains positive integral normalized forcing')
            require(all(abs(Fraction(row[j]) - (a[j] + time * (b[j] - a[j]))) <= d
                        for j in range(t)), 'digital segment error at every vertex')
            checked += 1
            if k < abs(delta[i]):
                heapq.heappush(heap, (Fraction(k + 1, abs(delta[i])), i, k + 1))
        require(row == b and checked == steps, 'all coordinate moves terminate at the stated target')
        result['vertices_checked'] = checked
    return result


def simultaneous_jump(alpha, S, d, g, source_class, target_class):
    """A positive integral seed in any prescribed modular kernel class.

    Double the original sum row, then add the least nonnegative kernel
    representative. L(2S) >= 4d and L(eta) > -3d, so forcing stays positive.
    This does not purport to make the resulting forcing literal.
    """
    eta = [(d // g) * ((target_class - 2 * source_class) % g)]
    for e in alpha:
        eta.append(3 * pow(1 << e, -1, d) * eta[-1] % d)
    require(eta[-1] == eta[0], 'simultaneous kernel correction closes at the actual seam')
    eta = eta[:-1]
    seed = [2 * s + z for s, z in zip(S, eta)]
    forcing = [(1 << alpha[i]) * seed[(i + 1) % len(alpha)] - 3 * seed[i]
               for i in range(len(alpha))]
    require(min(seed + forcing) > 0 and all(f % d == 0 for f in forcing),
            'simultaneous jump keeps positive integer normalized forcing')
    require(seed[0] // (d // g) % g == target_class, 'prescribed new class')
    return dict(eta=eta, row=seed, normalized_forcing=[f // d for f in forcing])


def case_test(case, enumerate_targets=True):
    d, w = case['forcing'], case['word']
    p = profile(w, d)
    t, a, D = [p[k] for k in ('t', 'a', 'D')]
    alpha = p['alpha'][:t]
    S, g, sigma = kernel_data(p, d)
    result = dict(forcing=d, t=t, a=a, D=D, g=g, source_class=sigma,
                  source_S=S, source_F=p['F'], alpha=alpha,
                  unit_S_integral=all(z.denominator == 1 for z in p['S']),
                  unit_U_integral=all(z.denominator == 1 for z in p['U']))
    if not enumerate_targets:
        return result
    classes, witnesses, jumps = Counter(), [], []
    unit_hits = 0
    caps = envelope(p, d)
    for v in compositions(t, a):
        q = q_for_word(alpha, v)
        N = sum(c * (1 << z) for c, z in zip(p['c'], q))
        unit_hits += N % D == 0
        if d * N % D:
            continue
        R = solve(alpha, [d * (1 << z) for z in q])
        require(all(z.denominator == 1 and 0 < z <= cap for z, cap in zip(R, caps)),
                'canonical target inside complete envelope')
        R = list(map(int, R))
        odd = [Fraction(x, 1 << z) for x, z in zip(R, q)]
        require(all(x.denominator == 1 and x > 0 and x.numerator % 2 for x in odd),
                'ordinary positive odd cores, not merely an integral row')
        pp = primitive_period(v)
        require(pp <= t < 2 * t and sum(v[:pp]) <= a < 2 * a,
                'strict original primitive odd and shortcut rank decrease')
        correction = [R[i % t] - d * p['P'][i] for i in range(t + 1)]
        require(correction[-1] - correction[0] == d * p['U'][0], 'actual exchanged source seam')
        charge = d * sum(p['c'][i] * ((1 << q[i]) - (1 << p['ell'][i])) for i in range(t))
        charge -= (1 << a) * d * p['U'][0]
        require(D * correction[0] == charge, 'full source charge with its signed boundary term')
        target_class = N // (D // g) % g
        require(target_class == R[0] // (d // g) % g, 'target kernel coordinate')
        require((target_class == sigma) == all((r - s) % d == 0 for r, s in zip(R, S)),
                'proper-support reachability class uses every phase')
        classes[target_class] += 1
        seen, z, shift = set(), target_class, 0
        while z not in seen and z != sigma:
            seen.add(z)
            z = 2 * z % g
            shift += 1
        if z == sigma:
            lifted = [(1 << shift) * x for x in R]
            path = digital_path(alpha, S, lifted, d)
            witnesses.append(dict(q=q, v=v, N=N, R=R, target_class=target_class,
                                  dyadic_shift=shift, path=path))
        else:
            jump = simultaneous_jump(alpha, S, d, g, sigma, target_class)
            path = digital_path(alpha, jump['row'], R, d)
            jumps.append(dict(q=q, v=v, N=N, R=R, target_class=target_class,
                              jump=jump, path=path))
    result.update(unit_targets=unit_hits, canonical_targets=sum(classes.values()),
                  class_counts=dict(sorted(classes.items())),
                  same_class_targets=classes[sigma],
                  dyadically_reachable_targets=len(witnesses),
                  further_targets_repaired_by_simultaneous_jump=len(jumps))
    if witnesses:
        best = min(witnesses, key=lambda x: (x['path']['coordinate_steps'], x['dyadic_shift'], x['N']))
        best['path'] = digital_path(alpha, S, [(1 << best['dyadic_shift']) * r for r in best['R']],
                                    d, materialize=True)
        result['best_digital_repair'] = best
    if jumps:
        best = min(jumps, key=lambda x: (x['path']['coordinate_steps'], x['N']))
        best['path'] = digital_path(alpha, best['jump']['row'], best['R'], d, materialize=True)
        result['best_simultaneous_repair'] = best
    return result


def check_packet_repairs():
    fixtures = json.loads((OWNER / 'assets/fixtures.json').read_text())
    joint = json.loads((OWNER / 'assets/joint_sources.json').read_text())
    cases = fixtures['empty_cells'] + [fixtures['interior'], dict(forcing=2617, word=joint['switch_word'])]
    out = dict(cases=[case_test(case) for case in cases],
               mirrors=[case_test(case, False) for case in joint['mirror_controls']])
    expected = {59: (0, 0, 0), 2741: (0, 0, 0), 5063: (14, 0, 14), 2617: (504, 1, 297)}
    for case in out['cases']:
        require(tuple(case[k] for k in ('canonical_targets', 'same_class_targets',
                                        'dyadically_reachable_targets')) == expected[case['forcing']],
                'frozen fixture target and component counts')
        require(case['unit_targets'] == 0, 'no fixture is presented as a unit rectification')
    # The completed unit row (9,7,11) lies in this original complete envelope.
    # Enumerate positive forcing rows, not another source-word census.
    p = profile(fixtures['empty_cells'][0]['word'])
    alpha, caps = p['alpha'][:3], envelope(p, 1)
    cone = []
    for row in product(*(range(1, cap + 1) for cap in caps)):
        ff = [(1 << alpha[i]) * row[(i + 1) % 3] - 3 * row[i] for i in range(3)]
        if min(ff) <= 0:
            continue
        powers = all(f & (f - 1) == 0 for f in ff)
        rec = dict(row=row, forcing=ff, all_powers=powers)
        if powers:
            q = [f.bit_length() - 1 for f in ff]
            rec['q'] = q
            rec['v'] = [alpha[i] + q[(i + 1) % 3] - q[i] for i in range(3)]
            rec['odd_cores'] = [str(Fraction(row[i], 1 << q[i])) for i in range(3)]
        cone.append(rec)
    require([r['row'] for r in cone] == [(9, 7, 11), (10, 8, 13), (11, 9, 14)],
            'complete positive-forcing row list in the original canonical envelope')
    require(all(all(a != b for a, b in zip(r['row'], s['row']))
                for i, r in enumerate(cone) for s in cone[i + 1:]),
            'every nonidentity admissible change needs all three phases')
    require(all(not r['all_powers'] or min(r['v']) <= 0 for r in cone),
            'simultaneous positivity repair still lacks a legal literal target')
    out['bounded_unit_positive_forcing_cone'] = dict(alpha=alpha, caps=caps, rows=cone)
    return out
