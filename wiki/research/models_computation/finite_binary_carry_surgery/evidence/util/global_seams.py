"""Exact global-cap seams, literal controls and source-relative returns."""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from util.arithmetic import require
from util.balanced_graph import evaluate, output_returns
from util.balanced_words import compare, returns
from util.pair_graph import step
from util.seam_words import data, path, sccs

RESULTS = []


def report(label, obj):
    """Keep exact observations for the owning checker's finite obligations."""
    RESULTS.append({'test': label, **obj})


def decode(source, vertices, g, s, m=3, ell=2, kt=1):
    comps, owner = sccs(g)
    for u, edges in enumerate(g):
        for v, op in edges:
            if op[0] == 'I' or owner[u] != owner[v]:
                continue
            walk = [(u, v, op)] + path(g, v, u, set(comps[owner[u]]))
            output, schedule = [], []
            consumed = 0
            for a, b, (kind, length) in walk:
                i, x = vertices[a]
                schedule.append([i, x, kind, length])
                if kind != 'I':
                    consumed += length
                if kind != 'D':
                    for _ in range(length):
                        output.append(x)
                        x = step(x, s, m)
                    require(x == vertices[b][1], 'actual output endpoint')
            require(
                output and consumed > 0 and consumed % len(source) == 0,
                'positive winding',
            )
            require(
                all(
                    step(x, s, m) == output[(i + 1) % len(output)]
                    for i, x in enumerate(output)
                ),
                'literal cyclic integer output',
            )
            require(
                0 < min(output) <= max(output) < max(source), 'complete strict maximum'
            )
            q = consumed // len(source)
            es = ell * sum(x % 2 for x in source) - kt * len(source)
            et = ell * sum(x % 2 for x in output) - kt * len(output)
            require(es != 0 and et == q * es, 'native excess conservation')
            return {
                'q': q,
                'output': output,
                'schedule': schedule,
                'above_source_seams': sum(x > source[i] for i, x, _, _ in schedule),
            }
    return None


def two_sided(source, s, m=3, ell=2, kt=1, target=None):
    """Target-free full bounded graph, or exact restriction to one target."""
    p, cap = len(source), max(source)
    allowed = list(range(1, cap)) if target is None else sorted(set(target))
    vertices = [(i, x) for i in range(p) for x in allowed]
    ids = {v: j for j, v in enumerate(vertices)}
    g = [[] for _ in vertices]
    sr = [returns([x % 2 for x in source], i, ell, kt) for i in range(p)]
    tr = {x: output_returns(x, cap, m, s, ell, kt) for x in allowed}
    for u, (i, x) in enumerate(vertices):
        if x % 2 == source[i] % 2:
            y = step(x, s, m)
            if ((i + 1) % p, y) in ids:
                g[u].append((ids[(i + 1) % p, y], ('M', 1)))
        for y, length in tr[x]:
            if (i, y) in ids:
                g[u].append((ids[i, y], ('I', length)))
        for j, length in sr[i]:
            g[u].append((ids[j, x], ('D', length)))
    return {
        'states': len(vertices),
        'edges': sum(map(len, g)),
        'witness': decode(source, vertices, g, s, m, ell, kt),
    }


def get_cycle(seed, s, m=3):
    seen, out, x = set(), [], seed
    while x not in seen:
        require(x > 0, 'positive literal fixture')
        seen.add(x)
        out.append(x)
        x = step(x, s, m)
        require(len(out) < 10000, 'finite fixture budget')
    require(x == seed, 'fixture begins on cycle')
    return out


def local_failures():
    c = Fraction(3, 4) * (1 + Fraction(1, 3))
    require(Fraction(1, 3) < 1 and c == 1, 'claimed threshold is insufficient')
    require(
        step(5, -5) == 5 and step(1, -5) == -1,
        'negative-offset positivity can fail before parity split',
    )
    for extra in (0, 1, 10, 1000):
        x, weight, peak = 3, 0, 0
        length = 4 + 2 * extra
        for _ in range(length):
            peak = max(peak, x)
            weight += 2 * (x % 2) - 1
            x = step(x, 1)
        require(
            (x, weight, peak) == (2, 0, 8), 'arbitrarily long off-terminal insertion'
        )
    report(
        'local_failures',
        {
            'm': 1,
            's': 1,
            'c': str(c),
            'unbounded_balanced_path': '3,5,8,4,2,(1,2)^r',
            'peak': 8,
        },
    )


def two_sided_tests():
    for s, seed, target_seed in ((119, 125, 161), (283, 821, 53)):
        source, target = get_cycle(seed, s), get_cycle(target_seed, s)
        require(max(target) < max(source), 'test has strict height improvement')
        strict = compare(source, target, True)
        require(strict is None, 'retained strict-order obstruction')
        info = two_sided(source, s, target=target)
        require(info['witness'] is not None, 'two-sided repair')
        report('two_sided_pair', {'s': s, 'source': source, 'target': target, **info})
        if s == 119:
            strict_full = evaluate(source, s=s)
            require(
                not strict_full['positive_winding'],
                'entire strict graph fails at the source',
            )
            report('strict_target_free_failure', strict_full)
            complete = two_sided(source, s)
            require(complete['witness'] is not None, 'target-free repair')
            report('two_sided_target_free', {'s': s, 'source_min': seed, **complete})
    for m, s, seed, ell, kt, expected in (
        (3, 5, 23, 2, 1, False),
        (3, -1, 5, 1, 1, False),
        (3, -1, 17, 1, 1, True),
        (5, 1, 13, 5, 2, True),
        (5, 1, 17, 5, 2, False),
    ):
        source = get_cycle(seed, s, m)
        info = two_sided(source, s, m, ell, kt)
        require(bool(info['witness']) == expected, 'native least controls remain')
        report('two_sided_control', {'m': m, 's': s, 'seed': seed, **info})


def boundary_tests():
    cache = {1: (0, 0)}

    def counts(x):
        stack = []
        y = x
        while y not in cache:
            stack.append(y)
            y = step(y, 1)
            require(len(stack) < 10000, 'only explicitly terminating starts used')
        odd, time = cache[y]
        for y in reversed(stack):
            odd += y % 2
            time += 1
            cache[y] = odd, time
        return cache[x]

    source, x = [27], 27
    while x != 23:
        x = step(x, 1)
        source.append(x)
        require(len(source) < 100, 'specified finite near-return')
    odd_sum = rank_sum = 0
    terms = []
    for n, nn in zip(source, source[1:]):
        a = 1 + 2 * (n % 2)
        require(step(n - 2, 1) == nn - a, 'shadow edge')
        o1, t1 = counts(nn - 2)
        o2, t2 = counts(nn - a)
        odd_sum += o1 - o2
        rank_sum += (2 * o1 - t1) - (2 * o2 - t2)
        terms.append([nn, o1 - o2, (2 * o1 - t1) - (2 * o2 - t2)])
    k = sum(n % 2 for n in source[:-1])
    p = len(source) - 1
    oa, ta = counts(source[0] - 2)
    ob, tb = counts(source[-1] - 2)
    require(odd_sum == k - oa + ob, 'odd boundary endpoint correction')
    require(
        rank_sum == 2 * k - p - (2 * oa - ta) + (2 * ob - tb),
        'rank boundary endpoint correction',
    )
    require(odd_sum > 0 and rank_sum > 0, 'nonpositive prefix bound fails')
    report(
        'boundary_near_return',
        {
            'source': source,
            'p': p,
            'k': k,
            'endpoints': [source[0], source[-1]],
            'odd_counts': [oa, ob],
            'F_endpoints': [2 * oa - ta, 2 * ob - tb],
            'odd_boundary_sum': odd_sum,
            'rank_boundary_sum': rank_sum,
            'largest_odd_jumps': sorted(
                terms, key=lambda row: abs(row[1]), reverse=True
            )[:5],
        },
    )


def source_coupling_test():
    source = get_cycle(209, 55)
    hit = evaluate(source, s=55)
    require(hit['positive_winding'], 'literal coprime-conductor seam descent')
    output = hit['target']
    a, b, q = data([n % 2 for n in source], s=55)
    aa, bb, qq = data([n % 2 for n in output], s=55)
    ds, dt = 55 // gcd(55, source[0]), 55 // gcd(55, output[0])
    require((ds, dt) == (5, 11), 'coprime unit denominators')
    # Compose the source-relative gap maps through the entire literal schedule.
    ag, bg, qg = 1, 0, 1
    gap_trace = []
    for i, x, kind, length in hit['walk']:
        if kind == 'M':
            aw, bw, qw = 1 + 2 * (source[i] % 2), 0, 2
        elif kind == 'D':
            aw, bw, qw = 1, source[(i + length) % len(source)] - source[i], 1
        else:
            y, word = x, []
            for _ in range(length):
                word.append(y % 2)
                y = step(y, 55)
            aw, bc, qw = data(word, s=55)
            bw = (qw - aw) * source[i] - bc
        ag, bg, qg = aw * ag, aw * bg + bw * qg, qw * qg
        gap_trace.append([i, x, kind, length, aw, bw, qw])
    i0, x0, _, _ = hit['walk'][0]
    require((ag, qg) == (aa, qq), 'whole relative slope is output slope')
    require(
        bg == (qq - aa) * source[i0] - bb,
        'source labels contribute to return numerator',
    )
    require(bg == (qq - aa) * (source[i0] - x0), 'integer gap closes')
    report(
        'source_coupling',
        {
            's': 55,
            'source': source,
            'output': output,
            'source_D': q - a,
            'output_D': qq - aa,
            'type_D_gcd': gcd(q - a, qq - aa),
            'unit_denominators': [ds, dt],
            'relative_return': [ag, bg, qg],
            'initial_gap': source[i0] - x0,
            'gap_maps': gap_trace,
        },
    )


def run_checks():
    local_failures()
    two_sided_tests()
    boundary_tests()
    source_coupling_test()
