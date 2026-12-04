"""Reconstruct fixed LOW witnesses and test their complete affine repairs.

No discovery search, random source, private path or cached verdict is used.
All-subset optimization is over the displayed expansion only. Full-source
pair nonprojection and first-28-label canonical/bounded nonprojection have
different scopes. The PS regressions are not BOD draws.
"""
from fractions import Fraction as F
from functools import reduce
from math import gcd
from pathlib import Path
import json
import sys

import residual_arithmetic as p
from adaptive_arithmetic import expand
from arithmetic import PERMS

sys.set_int_max_str_digits(0)
ASSETS = Path(__file__).resolve().parents[1] / 'assets/residual_inputs.json'


def val(x, prime):
    x = abs(F(x))
    p.require(x != 0, 'valuation has nonzero argument')
    n, d, result = x.numerator, x.denominator, 0
    while n % prime == 0:
        n //= prime
        result += 1
    while d % prime == 0:
        d //= prime
        result -= 1
    return result


def bod(w):
    K, E = len(w), sum(w)
    ell = K % 4 or 4
    M = (K-ell)//4
    blocks = [tuple(w[4*j:4*j+4]) for j in range(M)]
    p.require(all(b in PERMS or b == (1, 1, 1, 1) for b in blocks), 'legal BOD blocks')
    J = blocks.count((1, 1, 1, 1))
    p.require(w[4*M:-1] == [1]*(ell-1), 'fixed trailing ones')
    p.require(w[-1] == E-6*M-(ell-1)+2*J, 'literal closing exponent')


def coordinates(w, length):
    mu, off = [F(1)], [F(0)]
    for e in w[:length-1]:
        mu.append(3*mu[-1]/2**e)
        off.append((3*off[-1]+1)/2**e)
    return mu, off


def rebuild(xs, D, w, labels, expected=None):
    fs = [p.exact_form(xs, D, tuple(ls)) for ls in labels]
    d = p.detail(*fs, xs, w)
    if expected is not None:
        for key in ('units', 'divisors', 'R', 'C'):
            p.require(d[key] == expected[key], 'reconstructed actual ' + key)
        coeff = [{int(i): c for i, c in cs.items()} for cs in expected['coefficients']]
        p.require(d['coefficients'] == coeff, 'reconstructed primitive coefficients')
    p.require(sum(F(t) for t in d['terms']) != 0, 'declared nonzero residual slope')
    opt = p.optimal_residual(d['terms'])
    B = max(abs(F(t)) for t in opt['residual'])/(fs[0]['g']*fs[1]['g'])
    U = max(2**f['s']*3**f['t'] for f in fs)
    return fs, d, opt, B, U


def deleted_constant(fs, d, opt, w):
    a = min(i for f in fs for i in f['coeff'])
    last = max(i for f in fs for i in f['coeff'])
    mu, off = {a: F(1)}, {a: F(0)}
    for i in range(a, last):
        mu[i+1] = 3*mu[i]/2**w[i]
        off[i+1] = (3*off[i]+1)/2**w[i]
    terms, constants = [], []
    for sg, j in ((1, 0), (-1, 1)):
        f, other = fs[j], fs[1-j]
        multiples = [F(1)] if other['g'] == 1 else [F(other['g']+1), F(-1)]
        for i, c in f['terms']:
            for v in multiples:
                cf = sg*v*c*f['u']
                terms.append(cf*mu[i])
                constants.append(cf*off[i])
    p.require(list(map(str, terms)) == d['terms'], 'complete tagged expansion order')
    mask = opt['mask']
    p.require(sum(t for j, t in enumerate(terms) if not (mask >> j & 1)) == 0,
              'deleted leading terms sum to zero')
    return sum(c for j, c in enumerate(constants) if not (mask >> j & 1))/(fs[0]['g']*fs[1]['g'])


def no_local_projection(xs, D, virtual):
    fs = p.forms(xs, D, 28)
    hs = [p.lg(x) for x in xs[:28]]
    p.require(all(sum(c*virtual[i] for i, c in f['coeff'].items()) for f in fs),
              'no canonical or pair projection in first 28 labels')
    checked = 0
    for f in fs:
        if len(f['labels']) != 3:
            continue
        tv = sum(c*virtual[i] for i, c in f['coeff'].items())
        # Inactive anchors and s overlapping other presentation labels remain.
        for t in f['labels']:
            for s in range(28):
                if s == t or hs[s] != hs[t]:
                    continue
                checked += 1
                pq = -tv/(virtual[s]-virtual[t])
                if not (0 < abs(pq.numerator) <= 3 and pq.denominator <= 3):
                    continue
                cs = {i: pq.denominator*c for i, c in f['coeff'].items()}
                cs[s] = cs.get(s, 0)+pq.numerator
                cs[t] = cs.get(t, 0)-pq.numerator
                if not any(cs.values()):
                    continue
                gg = reduce(gcd, cs.values())
                cs = {i: c//gg for i, c in cs.items() if c}
                p.require(p.normalized(xs, cs, D) is None,
                          'no nonzero bounded original projection in first 28 labels')
    return checked


def fixed_recipe_repairs(data):
    """Retain the failed transplants without interpreting a finite search as a barrier."""
    original = data['ps']['six_label']
    original_coeff = [{int(i): c for i, c in cs.items()} for cs in original['coefficients']]
    kept = 0
    for src in data['ps_transplants']:
        w = src['word']
        bod(w)
        xs, D = p.prefix_states(w, 64)
        ff = [p.exact_form(xs, D, ls) for ls in [(22, 40, 43), (6, 34, 50)]]
        coeff, units = [f['coeff'] for f in ff], [str(f['u']) for f in ff]
        p.require(coeff == [{int(i): c for i, c in cs.items()} for cs in src['coefficients']]
                  and units == src['units'], 'twelve fixed-prefix transplants reconstructed')
        kept += coeff == original_coeff and units == original['units']
    p.require(len(data['ps_transplants']) == 12 and kept == 0,
              'none of the twelve completions retains both PS actual forms')

    base = data['ps_transplants'][0]['word']
    ps = data['ps']['word']
    K, E = len(base), sum(base)
    M = (K-1)//4
    retained_coefficients = retained_branches = 0
    for first in list(PERMS)+[(1, 1, 1, 1)]:
        for residue in range(9):
            blocks = [list(base[4*j:4*j+4]) for j in range(M)]
            blocks[0] = list(first)
            for j in range(15):
                blocks[j+1] = ps[4*j:4*j+4]
            J = sum(b == [1, 1, 1, 1] for b in blocks)
            need = (residue-J) % 9
            for j in range(100, M-10):
                if need and blocks[j] != [1, 1, 1, 1]:
                    blocks[j] = [1, 1, 1, 1]
                    need -= 1
            p.require(need == 0, 'phase completion closing residue')
            J = sum(b == [1, 1, 1, 1] for b in blocks)
            w = [e for b in blocks for e in b]+[E-6*M+2*J]
            bod(w)
            xs, D = p.prefix_states(w, 68)
            ff = [p.exact_form(xs, D, ls) for ls in [(26, 44, 47), (10, 38, 54)]]
            same = [f['coeff'] for f in ff] == [{44: 3, 26: -1, 47: -2}, {54: 16, 10: 5, 38: -21}]
            retained_coefficients += same
            retained_branches += same and [str(f['u']) for f in ff] == ['-1/13824', '1/157464']
    p.require(retained_coefficients == 9 and retained_branches == 0,
              'five prepended blocks and nine closing residues fail to retain both branches')

    small = lost = 0
    for row in data['periodic_recipe_matches']:
        w = row['word']
        bod(w)
        xs, D = p.prefix_states(w, 33)
        ff = [p.exact_form(xs, D, tuple(ls)) for ls in row['labels']]
        d = p.detail(*ff, xs, w)
        a = min(i for f in ff for i in f['coeff'])
        virtual = F(-4039, 493)
        for e in w[:a]:
            virtual = (3*virtual+1)/2**e
        p.require(F(d['R'])*virtual+F(d['C']) == 0,
                  'retained recipe has the full periodic affine root')
        eta = F(d['gap'])/(xs[a+8]-xs[a])
        close, loss = 0 < abs(F(d['gap'])) < 2, F(d['surviving_fraction']) < 1
        p.require(close == row['close'] and loss == row['loss'] and str(p.norm(eta)) == row['eta_norm'],
                  'fixed periodic recipe match with actual scalar')
        small += close and p.norm(eta) < 1
        lost += close and loss
    p.require(len(data['periodic_recipe_matches']) == 56 and small == 12 and lost == 0,
              '56 retained periodic recipe matches, 12 close small scalars, no close loss')
    return dict(prefix_completions=12, phase_completions=45, periodic_matches=56)


def main():
    data = json.loads(ASSETS.read_text())
    ratios, floors, adaptive = [], [], []
    nondegenerate, loss_gaps = [], []
    for src in data['low']:
        w = src['word']
        bod(w)
        xs, D = p.prefix_states(w, 32)
        nd, seen = 0, {}
        for expected in src['comparisons']:
            fs, d, opt, B, U = rebuild(xs, D, w, expected['labels'], expected)
            p.require(0 < abs(F(d['gap'])) < 2, 'literal selected close gap')
            ratios.append(abs(F(d['C']))/B)
            floors.append(B*U)
            nd += opt['zero_subsets'] == 0
            if opt['zero_subsets']:
                adaptive.append(expand(*fs, xs, w, p.lg(xs[0])-3))
            if F(opt['theta_max']) < 1:
                a = min(i for f in fs for i in f['coeff'])
                p.require(F(d['C']) == F(d['R']) and w[a] == 1 and p.norm(2*F(d['R'])) >= 1,
                          'five initial loss gaps project with actual scalar')
                seen.setdefault(d['gap'], opt['theta_max'])
        nondegenerate.append(nd)
        loss_gaps.append(sorted(seen.values()))
    p.require(nondegenerate == [15, 11], 'nondegenerate close counterexamples in both periods')
    p.require(loss_gaps == [sorted(['4194304/387420489', '262144/10460353203', '32/59049']),
                           sorted(['131072/1594323', '1/243'])],
              'exact optimal loss for all five distinct initial gap values: ' + repr(loss_gaps))

    nonperiodic = []
    for src, expected_C in zip(data['nonperiodic'], ['1/72', '1/36', '-43/432']):
        w = src['word']
        bod(w)
        xs, D = p.prefix_states(w, len(w))
        fs, d, opt, B, U = rebuild(xs, D, w, src['detail']['labels'], src['detail'])
        p.require(0 < abs(F(d['gap'])) < 2 and opt['theta_max'] == src['theta'],
                  'actual close loss has the exact optimal fraction')
        mu, off = coordinates(w, len(w))
        a = min(i for f in fs for i in f['coeff'])
        root = -(F(d['R'])*off[a]+F(d['C']))/(F(d['R'])*mu[a])
        p.require(str(root) == src['global_root'], 'complete global affine root')
        virtual = [m*root+c for m, c in zip(mu, off)]
        p.require(len(set(virtual)) == len(w), 'no pair projection on all 306 source labels')
        checks = no_local_projection(xs, D, virtual)
        dc = deleted_constant(fs, d, opt, w)
        p.require(str(dc) == expected_C, 'nonzero discarded affine constant retained')
        r, Fv = len(src['pattern']), sum(src['pattern'])
        m = 32//r
        p.require(w[:m*r] == src['pattern']*m, 'literal repeated word certificate')
        H = max(p.lg(xs[0]), p.lg(xs[r]))
        p.require(xs[r] != xs[0] and val(xs[r]-xs[0], 2) >= (m-1)*Fv+1
                  and (m-1)*Fv >= H and p.norm(xs[r]-xs[0]) < 1,
                  'independent strict original pair despite nonprojecting gap')
        ratios.append(abs(F(d['C']))/B)
        floors.append(B*U)
        nonperiodic.append(dict(root=str(root), deleted_constant=str(dc),
                                bounded_comparisons=checks, budget=(m-1)*Fv, height=H))
    p.require(max(ratios) == F(54480484761, 17179869184) and min(floors) == F(4, 3),
              'exact 51-comparison BOD surviving-scale extrema')

    phase_counts, padding_counts = [], []
    for src in data['periodic']:
        w = src['word']
        bod(w)
        xs, D = p.prefix_states(w, len(w))
        mu, off = coordinates(w, len(w))
        r = len(src['pattern'])
        P = mu[r]
        root = -off[r]/(P-1)
        q = 3**r-2**sum(src['pattern'])
        A = int(-q*root)
        div = gcd(q, A)
        fs = p.forms(xs, D, 28)
        phase_count = 0
        for f in fs:
            if len({i % r for i in f['coeff']}) == 1:
                a = min(f['coeff'])
                multiplier = f['value']/p.norm(xs[a+r]-xs[a])
                p.require(multiplier.denominator == 1 and gcd(multiplier.numerator, 6) == 1,
                          'common-phase positive integral norm multiplier')
                phase_count += 1
        phase_counts.append(phase_count)
        tested = paid = 0
        for witness in src['comparisons']:
            if not witness['close']:
                continue
            ff = [p.exact_form(xs, D, tuple(ls)) for ls in witness['labels']]
            Z = ff[0]['value']-ff[1]['value']
            R = sum(sg*f['u']*c*mu[i] for sg, f in zip([1, -1], ff) for i, c in f['coeff'].items())
            C = sum(sg*f['u']*c*off[i] for sg, f in zip([1, -1], ff) for i, c in f['coeff'].items())
            p.require(R*root+C == 0 and 0 < abs(Z) < 2, 'complete close periodic-root gap')
            last = max(i for f in ff for i in f['coeff'])
            b = sum(w[last:src['prefix_length']])-max(f['s'] for f in ff)+1
            p.require(val(Z, 2) >= b and val(Z, 3) >= 0, 'binary-padding inequality')
            tested += 1
            if b >= 0 and 2**b >= 2*div:
                p.require(p.norm(xs[r]-xs[0]) < 1, 'padding pays original pair')
                paid += 1
        padding_counts.append((tested, paid))
        if src['pattern'] == [3, 1, 1, 1, 1, 1, 3, 1]:
            ff = [p.exact_form(xs, D, ls) for ls in [(5, 10, 16), (11, 12, 15)]]
            Z = ff[0]['value']-ff[1]['value']
            R, C = F(-13311, 268435456), F(-109053, 268435456)
            p.require(Z == R*xs[0]+C and R*root+C == 0 and div == 5,
                      'literal divisor-five mixed-phase obstruction')
            virtual = [m*root+c for m, c in zip(mu, off)]
            projections = [p.norm(R/(mu[j]-mu[i])) for j in range(len(w)) for i in range(j)
                           if virtual[i] == virtual[j]]
            p.require(projections and max(projections) == F(1, 5), 'all full-source projection scalars below one')
            p.require(virtual[33] == F(-5812, 493) and val(Z, 2) == 21 and val(Z, 3) == 3,
                      'virtual mismatch and exact actual content')
            p.require(p.norm(xs[8]-xs[0]) == 5*p.norm(Z) < 1, 'binary repair supplies a strict pair')
    p.require(phase_counts == [3654, 572, 578, 162], 'four common-phase exact domains')
    p.require(sum(t for t, _ in padding_counts) == 1177 and sum(v for _, v in padding_counts) == 508,
              'retained padding domain and paid count')

    large = data['adaptive_large']
    bod(large['word'])
    xs, D = p.prefix_states(large['word'], 250)
    for item in large['comparisons']:
        ff = [p.exact_form(xs, D, tuple(ls)) for ls in item['labels']]
        p.require([f['g'] for f in ff] == item['divisors'], 'actual large primitive divisors')
        adaptive.append(expand(*ff, xs, large['word'], p.lg(xs[0])-3))
    p.require(len(adaptive) == 28 and max(len(r['terms']) for r in adaptive) == 14,
              '28 adaptive expansions including six large-divisor cases')
    p.require(min(F(r['surviving_floor_ratio']) for r in adaptive) == 8,
              'adaptive floor is reconstructed independently of deleted amplitude')

    ps = data['ps']
    xs, D = p.prefix_states(ps['word'], 2923)
    ps_ratios, ps_thetas = [], []
    for labels in ps['large_loss_labels']:
        _, d, opt, B, _ = rebuild(xs, D, ps['word'], labels)
        ps_ratios.append(abs(F(d['C']))/B)
        ps_thetas.append(F(opt['theta_max']))
    p.require(max(ps_ratios) < F(1537, 1000) and min(ps_thetas) < F(1, 10**73),
              'four separate PS severe-loss surviving-scale regressions')
    _, d, opt, _, _ = rebuild(xs, D, ps['word'], ps['six_label']['labels'], ps['six_label'])
    p.require(-F(d['C'])/F(d['R']) == F(-240856663735435684181, 357665921168968373)
              and opt['theta_max'] == '8/27', 'separate PS six-label nontrivial root')
    repairs = fixed_recipe_repairs(data)
    print(json.dumps(dict(bod_comparisons=len(ratios), max_offset=str(max(ratios)),
                         nondegenerate=nondegenerate, nonperiodic=nonperiodic,
                         common_phase=phase_counts, padding=padding_counts,
                         adaptive=len(adaptive), ps_large_loss=4, fixed_repairs=repairs)))


if __name__ == '__main__':
    main()
