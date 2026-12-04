"""Exact checks of source-built branch and component constructions.

Retained inputs are ordinary changed-forcing sources and explicit witnesses.
Graph guards delimit exploratory tests; exhaustion is checked separately.
No check asserts the unresolved ordinary unit-source supplier.
"""
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from util.arithmetic import profile, require, rho, valuation, primitive_period
from util.branch_shooting import probe, shooting, envelope
from util.branch_roots import root_graph
from util.branch_phases import phase_graph, odd_part
from util.literal_blocks import descend
from util.detached_repairs import repair_graph
from util.component_orbits import component_orbit, root_orbits, local_inverse_test
from util.unit_branch_kernel import kernel


ASSETS = Path(__file__).resolve().parents[2] / 'branch_rectification/evidence/assets'


def inputs():
    return json.loads((ASSETS / 'witnesses.json').read_text())


def sources(mirrors=False):
    data = inputs()
    cases = data['sources']
    if mirrors:
        for d, start in data['ordinary_U_starts']:
            orbit = component_orbit(start, d)
            require(orbit['closed'] and orbit['preperiod'] == 0, 'ordinary mirror source closes')
            cases.append(dict(d=d, word=orbit['word']))
    for case in cases:
        d = case['d']
        p = profile(case['word'], d)
        require(primitive_period(p['word']) == 2*p['t'] and p['t'] % 2 == 1,
                'original primitive odd-half period')
        require(len(set(p['H'])) > 1 and p['a'] < 2*p['t'], 'changing-height source dimensions')
        require(all(x.denominator == 1 and x > 0 and x.numerator % 2 for x in p['x']),
                'one complete positive ordinary changed-forcing source')
        for i, x in enumerate(p['x']):
            require(valuation(3*int(x)+d) == p['word'][i], 'exact source valuation')
        yield d, p


def cut_and_local_checks():
    expected = {59: ([3], [1]), 2741: ([2, 3, 9, 11], None),
                5063: ([3, 7, 13], [1494, 332, 1079]),
                2617: ([0, 1, 8, 17], [2617, 5234, 2617, 10468])}
    for d, p in sources():
        if d not in expected:
            continue
        w, t, D, M = p['word'], p['t'], p['D'], p['M']
        cuts, residues = [], []
        for i in range(2*t):
            ww = w[i:] + w[:i]
            pp = profile(ww, d)
            h = pp['h'][0]
            if not 0 <= h < ww[t-1]:
                continue
            v, z = list(ww[:t]), list(ww[t:])
            v[-1] -= h
            z[-1] += h
            A, B, L = rho(v), rho(z), 1 << h
            S, U = d*pp['S'][0], d*pp['U'][0]
            require(min(v+z) > 0 and sum(v) == sum(z) == p['a'], 'legal equal-total cut')
            require(D*S == d*(A+L*B) and M*U == d*(L*B-A), 'both cut conductors')
            require((d*A+3**t*U) % D == 0, 'full cut residue')
            require(d*A % D != 0, 'every available native source cut fails')
            cuts.append(i)
            residues.append(d*A % D)
        require(cuts == expected[d][0], 'complete available cut phases')
        if expected[d][1] is not None:
            require(residues == expected[d][1], 'exact failed cut residues')

    alpha = [1, 1, 2, 1, 1, 3, 3]
    caps = envelope(dict(t=7, a=12, alpha=alpha), 1)
    require(caps == [22, 34, 67, 58, 96, 152, 59], 'complete interpolation envelope')
    for seed, end in [(7, 8), (9, 8), (8, 32)]:
        r = probe(alpha, 1, seed, caps)
        require(F(r['endpoint']) == end, 'actual return differs from interpolated chord')
    z = F(8)
    for a in alpha[:6]:
        q = valuation(z.numerator)-valuation(z.denominator)
        low = F(2)**q
        z = (3*z+low)/(1 << a)
    require(z == 64 > caps[6], 'integer chord root leaves the upper boundary')
    for R, S, a, expected_low in [(10, 8, 2, 2), (9, 14, 1, 1)]:
        require((S << a)-3*R == expected_low == R & -R, 'incompatible midpoint edges')

    for x, y, expected in [(457, 167, (123, 141)), (459, 243, (-27, -13))]:
        X, Y, h, P, Q, total = x, y, 1, x, 2*y, 0
        for _ in range(17):
            ex, ey = valuation(3*X+1), valuation(3*Y+1)
            hn = h+ey-ex
            total += ex+max(-h, 0)-max(-hn, 0)
            X, Y, h = (3*X+1) >> ex, (3*Y+1) >> ey, hn
            require(min(X, Y) > 1, 'ordinary unit finite paths avoid one')
        Pn, Qn = (1 << max(-h, 0))*X, (1 << max(h, 0))*Y
        require(h == -1 and total == 27 and Pn+Qn == P+Q, 'returned sum and heights')
        require((P-Q, Pn-Qn) == expected and Pn-Qn != Q-P, 'missing antiperiodic unit seam')
    local_inverse_test()


def branch_checks():
    expected = {59: [], 2741: [], 5063: [0, 2, 3, 6, 7, 9, 10, 13],
                2617: list(range(18)), 4371895: [0, 1, 3, 7, 9, 10, 12, 16]}
    witnesses = {r['d']: r for r in inputs()['branch_witnesses']}
    for d, p in sources(mirrors=True):
        if d in (125, 251):
            require(all(u.denominator == 1 for u in p['U']) and
                    any(s.denominator != 1 for s in p['S']), 'ordinary-U mirror scope')
            graph = root_graph(p, d, limit=2000)
            require(graph['complete'] and not graph['accepted'] and
                    graph['nodes'] == {125: 16, 251: 15}[d], 'complete phase-zero mirror graph')
            continue
        hits = []
        for phase in range(2*p['t']):
            w = p['word'][phase:]+p['word'][:phase]
            pp = profile(w, d)
            graph = root_graph(pp, d, limit=10000)
            require(graph['complete'], 'complete root graph, no exhausted guard')
            if graph['accepted']:
                hits.append(phase)
            if d == 4371895:
                require(all(any(F(r) >= d*s for r, s in zip(hit['R'], pp['S']))
                            for hit in graph['accepted']), 'accepted targets leave source-sum box')
            if phase == 0 and d in witnesses:
                witness = witnesses[d]
                chain = witness['chain']
                require(chain[0] in graph['initial'], 'witness starts from source-generated probe')
                for x, y in zip(chain, chain[1:]):
                    require(y in graph['edges'][x], 'each witness edge generated before acceptance')
                hit = graph['states'][chain[-1]]
                for key in ['q', 'v', 'R', 'unit_N', 'unit_residue', 'source_charge',
                            'primitive_odd', 'primitive_shortcut']:
                    require(hit[key] == witness[key], 'retained branch witness '+key)
        require(hits == expected[d], 'complete root success phases')


def unit_graph_checks():
    for n in (7, 8):
        r = probe([2, 1, 2], 1, n, [12, 9, 15])
        R = F(r['R'][0])
        require(r['legal'] and not r['ordinary'] and
                {R.numerator//R.denominator, -(-R.numerator//R.denominator)} == {7, 8},
                'closed nonordinary unit two-state graph')
    for orbit, count, legal in [(False, 15, 9), (True, 17, 11)]:
        r = kernel([2, 1, 2], [(0, 7), (0, 1)], orbit)
        require((r['nodes'], r['legal']) == (count, legal), 'complete all-phase unit graph')


def block_checks():
    for d, p in sources():
        for width in (1, 2, 3):
            r = descend(p, d, width)
            require(not r['clipped'] and r['score'][0] == 1 and 'target' not in r,
                    'unclipped attached repairs retain a defective edge')


def detached_checks(guarded=False):
    expected = {59: (True, 3, 3), 5063: (True, 6, 6), 2617: (True, 6, 6),
                2741: (False, 300, 819), 4371895: (False, 300, 1400)}
    for d, p in sources():
        if not guarded and d in (2741, 4371895):
            continue
        r = repair_graph(p, d, limit=300, width=2)
        require((r['complete'], r['exhausted'], r['generated']) == expected[d]
                and r['accepted'] is None, 'complete or explicitly guarded detached graph')
        if d in (5063, 2617):
            rows = [r['start']['final']]+[edge['after'] for edge in r['edges']]
            source = {int(x) for x in p['x']}
            for row in rows:
                for n in row:
                    orbit = component_orbit(odd_part(n), d)
                    require(orbit['closed'] and set(orbit['cycle']) == source,
                            'every terminal coordinate returns to original source component')


def component_checks():
    expected = {59: [(4, 0), (3, 0)], 2741: [(14, 0), (3, 0)],
                5063: [(10, 0), (10, 5)], 2617: [(13, 2), (13, 2)],
                4371895: [(13, 0), (11, 11)], 125: [(53, 0), (53, 0)],
                251: [(32, 0), (32, 0)]}
    cycle_types = {
        59: [[(6, 10)], [(1, 2)]],
        2741: [[(18, 34), (36, 68)], [(1, 2)]],
        5063: [[(14, 24), (28, 48)], [(1, 2), (7, 12), (14, 24)]],
        2617: [[(9, 15), (18, 30), (27, 45), (36, 60)]]*2,
        4371895: [[(18, 34), (54, 102), (72, 136)], [(9, 17)]],
        125: [[(3, 5), (4, 8), (8, 16), (19, 33), (74, 118)]]*2,
        251: [[(40, 74), (50, 80)]]*2,
    }
    witnesses = {r['d']: r['witness'] for r in inputs()['orbit_witnesses']}
    for d, p in sources(mirrors=True):
        for projected in (False, True):
            trials = root_orbits(p, d, project_conductor=projected)
            require(all(r['orbit']['closed'] for r in trials), 'all retained probes close before guard')
            hits = [r for r in trials if r['target'] is not None]
            require((len(trials), len(hits)) == expected[d][int(projected)], 'source-derived orbit counts')
            types = sorted({(r['orbit']['period'], sum(r['orbit']['word'])) for r in trials})
            require(types == cycle_types[d][int(projected)], 'all retained orbit cycle types')
            for r in hits:
                k = d//gcd(d, p['D'])
                require(all(x % k == 0 for x in r['target']['R']), 'necessary conductor class')
                require(r['target']['unit_residue'] != 0, 'native success is not a unit target')
            if projected and d in (59, 2741):
                require({(r['orbit']['period'], sum(r['orbit']['word'])) for r in trials} == {(1, 2)},
                        'projected empty-cell controls reach the excluded ratio-two cycle')
            if projected and d in witnesses:
                w = witnesses[d]
                hit = next(r for r in hits if r['seed'] == w['seed'])
                require(hit['orbit']['values'] == w['orbit']['values'] and
                        hit['orbit']['word'] == w['orbit']['word'], 'entire retained ordinary orbit')
                target = dict(hit['target'], q=list(hit['target']['q']))
                require(target == w['target'] and hit['origin']['phase'] == w['origin']['phase'],
                        'same-source target witness, signs, denominators and original ranks')
                comparisons = [F(x)-d*s for x, s in zip(hit['target']['R'], p['S'])]
                require(all(x > 0 for x in comparisons) if d in (5063, 4371895)
                        else all(x < 0 for x in comparisons), 'target placement against source sum')


def phase_checks():
    expected = {59: [(True, 58, 0), (True, 182, 0)],
                2741: [(False, 20000, 0), (False, 20000, 0)],
                5063: [(True, 6393, 14), (False, 20000, 14)],
                2617: [(False, 20000, 418), (False, 20000, 417)],
                4371895: [(False, 20000, 6), (False, 20000, 6)]}
    for d, p in sources():
        for orbit in (False, True):
            r = phase_graph(p, d, limit=20000, include_orbit=orbit)
            require((r['complete'], r['nodes'], len(r['accepted'])) == expected[d][int(orbit)],
                    'explicitly scoped whole-phase graph test')


def signed_control_checks():
    controls = [(3, 1, -1, 1, 1), (3, 1, -5, 2, 3), (3, 1, -17, 7, 11),
                (3, -1, 5, 2, 3), (3, -1, 17, 7, 11), (5, 1, 13, 3, 7), (5, 1, 17, 3, 7)]
    for m, d, start, period, total in controls:
        x, values, exponents = start, [], []
        while x not in values:
            require(len(values) < 100, 'named control closes within its bound')
            values.append(x)
            n = m*x+d
            e = valuation(n)
            exponents.append(e)
            x = n//(1 << e)
        require(x == start and (len(values), sum(exponents)) == (period, total), 'exact signed control')
        require(not (period % 4 == 2 and total % 2 == 0), 'absent odd-half antecedent only')
    t, a = 559, 886
    M = (1 << a)+3**t
    v = [1]*554+[4, 1, 1, 2, 324]
    n, A = 0, 0
    for e in v:
        n = -3*n+(1 << A)
        A += e
    require(n == (3**559-238*(1 << 554))//5 and A == a, 'large signed numerator')
    require(gcd(n, M) == 247 and (M//247*n) % M == 0 and n % M != 0,
            'native signed large target retained without unit transfer')
