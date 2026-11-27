"""Exact first tests of flow rounding in the complete integer height strip.

The return graph is computed from ordinary integer states, independently of
closed-word divisibility. Explicit exceptions also run under Python -O.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import gcd
from pathlib import Path

from util.carry_checks import carry_table, cycle, need, profile

HERE = Path(__file__).resolve().parents[1]


def v2(n):
    need(isinstance(n, int) and n > 0, 'v2 on positive integer')
    return (n & -n).bit_length() - 1


def strip_returns(alpha, heights, sums, d=1, upper=None):
    """Full finite partial return; no truncation or carry-sign assumption."""
    t = len(alpha)
    need(len(heights) == len(sums) == t, 'matched strip dimensions')
    need(all(isinstance(s, int) and s > 0 for s in sums), 'ordinary strip sums')
    for i in range(t):
        need((1 << alpha[i]) * sums[(i + 1) % t]
             == 3 * sums[i] + d * (1 + (1 << heights[i])), 'periodic S recurrence')
    result = {}
    for start in range(1, sums[0]):
        R = start
        if v2(R) > heights[0] or (upper is not None and R > upper[0]):
            continue
        for i in range(t):
            q = v2(R)
            b = 3 * R + d * (1 << q)
            if b % (1 << alpha[i]):
                break
            nxt = b >> alpha[i]
            j = (i + 1) % t
            if not (0 < nxt < sums[j]) or v2(nxt) > heights[j]:
                break
            if upper is not None and nxt > upper[j]:
                break
            need(alpha[i] + v2(nxt) - q >= 1, 'literal positive exponent')
            R = nxt
        else:
            result[start] = R
    return result


def basins(graph):
    """Label all nonisolated weak components by their cycle or terminal sink."""
    labels = {}
    for root in sorted(set(graph) | set(graph.values())):
        if root in labels:
            continue
        path, indices = [], {}
        x = root
        while x not in labels and x not in indices and x in graph:
            indices[x] = len(path)
            path.append(x)
            x = graph[x]
        if x in labels:
            label = labels[x]
        elif x in indices:
            c = path[indices[x]:]
            at = c.index(min(c))
            label = ('cycle', tuple(c[at:] + c[:at]))
        else:
            label = ('sink', (x,))
            labels[x] = label
        for x in path:
            labels[x] = label
    # An edge cannot join components with different labels.
    need(all(labels[x] == labels[y] for x, y in graph.items()), 'basin labels')
    return labels


def report_graph(alpha, heights, sums, d, source=None, upper=None):
    g = strip_returns(alpha, heights, sums, d, upper)
    labels = basins(g)
    cs = sorted({label[1] for label in labels.values() if label[0] == 'cycle'})
    data = dict(forcing=d, alpha=alpha, H=heights, S=sums,
                return_edges=len(g), vertices=len(labels),
                cycles=cs, cycle_lengths=dict(sorted(Counter(map(len, cs)).items())),
                fixed_points=sorted(x for x, y in g.items() if x == y))
    if source is not None:
        p, q = source
        need(p != q and g.get(p) == q and g.get(q) == p, 'source two-cycle')
        need(labels[p] == labels[q], 'source basin')
        need(all(labels[x] != labels[p] for x in data['fixed_points']),
             'every target occupies a different weak component')
        data['source'] = [p, q]
        data['source_component_size'] = sum(label == labels[p] for label in labels.values())
        # Incidence at p and the unit-return flow row on p->q, q->p.
        matrix = [[-1, 1], [1, 1]]
        det = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
        need(det == -2, 'nonunimodular source minor')
        f = [F(1, 2), F(1, 2)]
        need(sum(matrix[0][j] * f[j] for j in range(2)) == 0
             and sum(matrix[1][j] * f[j] for j in range(2)) == 1,
             'half-integral normalized source circulation')
        data['source_minor'] = matrix
        data['source_flow'] = list(map(str, f))
    return data, g


def source_case(w, d):
    z = profile(w, d)
    t = z['t']
    need(all(x.denominator == 1 for x in z['x']), 'ordinary source values')
    need(all(w != w[j:] + w[:j] for j in range(1, len(w))), 'primitive source word')
    need(len(set(z['H'])) > 1 and z['a'] < 2 * t, 'nonconstant source in target slope range')
    al, H = z['alpha'][:t], z['H'][:t]
    S = [int(s) for s in z['S'][:t]]
    P, Q = int(z['P'][0]), int(z['Q'][0])
    data, graph = report_graph(al, H, S, d, (P, Q))
    # Independent complete q-word calculation must find exactly the same loops.
    table = carry_table(w, d)
    by_words = sorted(int(F(row['R'][0])) for row in table['good'])
    need(data['fixed_points'] == by_words, 'graph/word fixed-point agreement')
    B = [int(max(p, q)) for p, q in zip(z['P'][:t], z['Q'][:t])]
    below, subgraph = report_graph(al, H, S, d, (P, Q), B)
    expected_below = sorted(int(F(row['R'][0])) for row in table['good']
                            if row['nonnegative'])
    need(below['fixed_points'] == expected_below, 'graph/carry-cone agreement')
    data['below_maximum'] = below
    data['target_components'] = [dict(start=x, component_size=sum(
        lab == ('cycle', (x,)) for lab in basins(graph).values()))
                                for x in data['fixed_points']]
    data['target_twice_midpoint_gaps'] = [
        [str(2 * F(R) - s) for R, s in zip(row['R'], S)]
        for row in table['good']]
    return data


def ordinary_boundary_case():
    starts, t, h0 = (731, 31), 17, 3
    paths, words = [], []
    for start in starts:
        x, path, word = start, [start], []
        for _ in range(t):
            n = 3 * x + 1
            e = v2(n)
            x = n >> e
            path.append(x)
            word.append(e)
        paths.append(path)
        words.append(word)
    h = [h0]
    for e, f in zip(*words):
        h.append(h[-1] + f - e)
    ell = [max(-z, 0) for z in h]
    rr = [max(z, 0) for z in h]
    P = [x << q for x, q in zip(paths[0], ell)]
    Q = [x << q for x, q in zip(paths[1], rr)]
    S = [x + y for x, y in zip(P, Q)]
    al = [words[0][i] - ell[i+1] + ell[i] for i in range(t)]
    need(S[0] == S[-1] == 979 and h[-1] == -h0, 'closed sum, twisted height')
    need((P[0], Q[0], P[-1], Q[-1]) == (731, 248, 728, 251),
         'ordinary boundary endpoints')
    data, g = report_graph(al, list(map(abs, h[:t])), S[:t], 1)
    need(g.get(P[0]) == P[-1] and g.get(Q[0]) == Q[-1],
         'both complete ordinary boundary paths are present')
    need(not data['cycles'], 'boundary graph has no recurrence in this example')
    data['boundary_paths'] = [P, Q]
    data['seam_defect'] = paths[1][0] - paths[0][-1]
    return data


def prime_compatibility(w):
    """Separate prime solutions need not come from one legal closed q."""
    z = profile(w)
    t, al, H, D = z['t'], z['alpha'][:z['t']], z['H'][:z['t']], z['D']
    weights, A = [], 0
    for i, e in enumerate(al):
        weights.append(3 ** (t - 1 - i) * (1 << A))
        A += e
    rows = []
    for q in product(*(range(h + 1) for h in H)):
        v = tuple(al[i] + q[(i + 1) % t] - q[i] for i in range(t))
        if min(v) < 1:
            continue
        N = sum(c * (1 << h) for c, h in zip(weights, q))
        need(cycle(v)[0] == F(N, D * (1 << q[0])), 'literal numerator check')
        rows.append(dict(q=q, word=v, N=N))
    need(D == 295 and len(rows) == 79, 'complete retained strip')
    matches = {p: [r for r in rows if r['N'] % p == 0] for p in (5, 59, 295)}
    need([len(matches[p]) for p in (5, 59, 295)] == [24, 4, 0],
         'primewise solubility without joint solubility')
    need(matches[5][0]['q'] == (0, 0, 0, 0, 0, 0)
         and matches[5][0]['N'] == 3125, 'mod-five witness')
    need(matches[59][0]['q'] == (1, 2, 0, 0, 0, 1)
         and matches[59][0]['N'] == 4366, 'mod-fifty-nine witness')
    need(gcd(1753, D) == 1 and all(x.denominator == 1 for x in cycle(w, 1753)),
         'same obstruction on a full ordinary changed-forcing source')
    return dict(weights=weights, height_lifts=len(rows),
                matching_lift_counts={p: len(rs) for p, rs in matches.items()},
                separate_witnesses={p: matches[p][0] for p in (5, 59)})


def run_checks():
    # Literal forcing 59 has no half target, despite the ordinary two-cycle.
    forced = source_case((2, 2, 1, 1, 2, 2), 59)
    need(forced['source'] == [347, 361] and forced['S'] == [708, 1121, 885],
         'literal forcing-59 source reconstruction')
    need(forced['cycles'] == [(347, 361), (353, 355)], 'complete forcing-59 cycles')
    need(not forced['fixed_points'], 'forcing-59 no fixed point')
    unit, _ = report_graph([1, 2, 2], [0, 1, 1], [12, 19, 15], 1)
    need(not unit['return_edges'], 'normalized unit graph is empty')

    w47 = (1,1,1,1,2,1,2,1,3,2,1,2,5,1,1,3)
    w47 = w47[4:] + w47[:4]
    w5063 = (1,1,1,1,1,5,1,1,1,3,1,1,2,4)
    positive47, positive5063 = source_case(w47, 47), source_case(w5063, 5063)
    need(positive5063['fixed_points'] == [13298], 'unique negative-carry target')
    need(not positive5063['below_maximum']['fixed_points'], 'cone deletes only target')
    need(positive5063['target_twice_midpoint_gaps']
         == [['305', '2989', '7015', '6527', '7259', '8357', '2501']],
         'every nonnegative nonzero phase-value objective prefers source flow')

    # Algebraic first test of the signed-flow repair; this is an abstract
    # graph, not an asserted Collatz strip or an ordinary unit source.
    toy = {0: 1, 1: 0, 2: 3, 3: 4, 4: 2}
    f = {0: -1, 1: -1, 2: 1, 3: 1, 4: 1}
    need(sum(f.values()) == 1, 'integer signed flow has unit return count')
    need(all(sum(f[x] for x, y in toy.items() if y == v) == f[v]
             for v in toy), 'signed flow conservation')
    need(all(x != y for x, y in toy.items()) and min(f.values()) < 0,
         'gcd-one integer signed flow is not a literal fixed point')

    # Ordinary S is insufficient: these unit graphs contain no source cycle.
    w1753 = (1,1,1,1,1,1,1,4,1,3,1,4)
    z = profile(w1753)
    need(all(s.denominator == 1 for s in z['S']), 'near-source ordinary S')
    near, _ = report_graph(z['alpha'][:6], z['H'][:6],
                            [int(s) for s in z['S'][:6]], 1)
    need(all(u.denominator == 1753 for u in z['U']), 'near-source missing ordinary U')
    need(not near['cycles'], 'near-source unit graph is acyclic')
    near['prime_compatibility'] = prime_compatibility(w1753)
    boundary = ordinary_boundary_case()
    trivial, _ = report_graph([2], [0], [2], 1)
    need(trivial['fixed_points'] == [1], 'unit positive calibration')

    data = dict(forcing59=forced, forcing59_normalized_unit=unit,
                forcing47=positive47, forcing5063=positive5063,
                near_source1753_unit=near, ordinary_unit_boundary=boundary,
                trivial_unit=trivial)
    (HERE / 'output').mkdir(exist_ok=True)
    (HERE / 'output/flow_checks.json').write_text(json.dumps(data, indent=2) + '\n')
    for name, row in data.items():
        print(name, 'edges', row['return_edges'], 'cycle lengths', row['cycle_lengths'],
              'fixed points', row['fixed_points'])
    print('abstract 2+3-cycle signed-flow counterexample passed; no strip realization claimed')
    print('All flow/component checks passed. No unit-source supplier is asserted.')
