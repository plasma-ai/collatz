"""Recompute the historical path, source-matching and first-dip witnesses."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from . import dip, history as h
from .packet import require


def json_form(value):
    return json.loads(json.dumps(value))


def initial_graph(q, c, x):
    forest = h.PathForest(h.Rewrite(q, c))
    a, b = x // 2, (q * x + 1) // 2
    for n in range(1, b + 1):
        forest.add(n, q * (a < n <= x) - 1)
    for n in range(1, b + 1):
        forest.normalize_paths(n)
    return forest


def next_round(forest):
    requests = [
        forest.front[r]
        for r in forest.components()
        if not forest.bounded[r] and forest.mass[r]
    ]
    for u in requests:
        r, _ = forest.find(u)
        if forest.bounded[r] or forest.front[r] != u or not forest.mass[r]:
            continue
        require(u not in forest.edges, 'current frontier is not an actual sink')
        forest.advance(u)


def replay(q, c, x, vector, height):
    """Independent complete walks from every original source, with cycle detection."""
    a, b = x // 2, (q * x + 1) // 2
    left, right = Counter(), Counter()
    for n in range(1, b + 1):
        z = h.exitlabel(n, height, q, c)
        if z:
            left[z] += q * (a < n <= x) - 1
    for n, charge in vector.items():
        z = h.exitlabel(n, height, q, c)
        if z:
            right[z] += charge
    require(h.clean(left) == h.clean(right), 'complete original-source replay')
    return bool(h.clean(left))


def clock_checks(witness):
    rewrite = h.Rewrite(3, 1)
    require(len(witness['clock_families']) == 8, 'zero-clock witness domain')
    for row in witness['clock_families']:
        t, n, height = row['t'], row['n'], row['Y']
        m = 7 + 23328 * t
        require(n == 16 * m - 1 and height == 81 * m - 1, 'zero-clock parameters')
        require(rewrite.normalize(n)[0] == n, 'zero-clock initial root')
        require(rewrite.lifted(n) == (n, height, 0, 'transport'), 'zero-clock loop')
        require(
            rewrite.advancing(n) == (24 * m - 1, height, 1, 'transport'),
            'positive-clock repair',
        )
    require(len(witness['long_odd_runs']) == 8, 'long-run witness domain')
    for row in witness['long_odd_runs']:
        k, m, n = row['k'], row['m'], row['n']
        require(
            n == 2**k * m - 1
            and (3**k * m) % 32 == 23
            and n % 9 == 0
            and 1 <= m <= 288,
            'long-run congruences',
        )
        require(rewrite.normalize(n)[0] == n, 'long-run initial root')
        for j in range(k - 2):
            u = 3**j * 2 ** (k - j) * m - 1
            v, _, clock, kind = rewrite.advancing(u)
            require(
                (v, clock, kind)
                == (3 ** (j + 1) * 2 ** (k - j - 1) * m - 1, 1, 'transport'),
                'long-run guarded step',
            )
        v, _, clock, _ = rewrite.advancing(4 * 3 ** (k - 2) * m - 1)
        require(v == (3**k * m - 1) // 2 and clock == 3, 'last guarded turn')
    vector = Counter()
    for n in range(1, 192):
        root = rewrite.normalize(n)[0]
        if root:
            vector[root] += 3 * (63 < n <= 127) - 1
    vector = h.clean(vector)
    require(len(witness['clock_packet']) == 7, 'clock packet domain')
    for row in witness['clock_packet']:
        require(json_form(dict(vector)) == row['vector'], 'whole clock packet')
        vector, _ = h.push(vector, rewrite)


def path_panels(witness):
    expected_domain = {
        (q, c, x)
        for q, c in ((3, 1), (3, -1), (5, 1))
        for x in (39, 111, 127, 511, 1023, 4095, 8191)
    } | {(3, 1, x) for x in (315, 6651, 20475)}
    rows = witness['path_panels']
    require(
        len(rows) == len(expected_domain)
        and {(r['q'], r['c'], r['x']) for r in rows} == expected_domain,
        'whole path-panel domain',
    )
    count, nonzero = 0, 0
    for row in rows:
        q, c, x = row['q'], row['c'], row['x']
        forest = initial_graph(q, c, x)
        positive, first_zero, first_empty = [], None, None
        for k in range(33):
            forest.audit_sinks()
            state = forest.stats()
            positive.append(state['positive'])
            # Initial positive charge is exactly 2*ceil(x/2) in the ternary case.
            original_positive = (q - 1) * (x - x // 2)
            require(
                state['positive'] + sum(forest.credit.values()) == original_positive,
                'exact credit account from the full raw vector',
            )
            if k:
                require(positive[-1] <= positive[-2], 'monotone positive mass')
            if not state['positive'] and first_zero is None:
                first_zero = k
            if not state['components'] and first_empty is None:
                first_empty = k
            if x in (39, 111, 127, 511) and k in (0, 1, 2, 4, 8):
                height = max(forest.J + 1, (q * x + 1) // 2 + 1)
                nonzero += replay(q, c, x, forest.vector(), height)
                count += 1
            if k < 32:
                next_round(forest)
        require(positive == row['positive_history'], 'entire finite positive history')
        require(
            (first_zero, first_empty) == (row['first_zero'], row['first_empty']),
            'finite extinction indices',
        )
    require((count, nonzero) == (60, 33), 'nonvacuous direct path replay domain')


def credit_membership(witness):
    require(
        {r['x'] for r in witness['credit_witnesses']}
        == {511, 1023, 8191, 315, 6651, 20475},
        'credit witness domain',
    )
    for record in witness['credit_witnesses']:
        x = record['x']
        a, b = x // 2, (3 * x + 1) // 2
        forest = initial_graph(3, 1, x)
        for expected in record['rows']:
            forest.audit_sinks()
            state = forest.stats()
            for key in ('positive', 'negative', 'J', 'credit'):
                require(state[key] == expected[key], f'whole credit witness {key}')
            target, _ = forest.find(x)
            target_data = {
                'frontier': forest.front[target],
                'charge': forest.mass[target],
                'bounded': forest.bounded[target],
            }
            require(target_data == expected['target_component'], 'top source component')
            if 'vector' in expected:
                require(
                    json_form(dict(forest.vector())) == expected['vector'],
                    'full residual',
                )
                groups = []
                for r in forest.components():
                    if forest.bounded[r] or forest.mass[r] <= 0:
                        continue
                    sources = [
                        [n, 3 * (a < n <= x) - 1]
                        for n in range(1, b + 1)
                        if forest.find(n)[0] == r
                    ]
                    require(
                        sum(w for _, w in sources) == forest.mass[r],
                        'source charge sum',
                    )
                    groups.append(
                        {
                            'frontier': forest.front[r],
                            'mass': forest.mass[r],
                            'sources': sources,
                        }
                    )
                require(
                    groups == expected['positive_components'],
                    'all original memberships',
                )
            next_round(forest)


def shadow_families(witness):
    require(
        [r['t'] for r in witness['isolated_families']] == [3, 4, 5, 8, 16, 32, 64],
        'shadow-family domain',
    )
    for row in witness['isolated_families']:
        t, m, n = row['t'], row['m'], row['n']
        require(m == (5 if t % 2 == 0 else 13) and n == 8**t * m - 5, 'shadow input')
        forest = h.PathForest(h.Rewrite(3, 1), cap_bits=None)
        forest.add(n, 1)
        require(forest.normalize_paths(n) == n, 'shadow initial root')
        for j in range(t - 2):
            u = 9**j * 8 ** (t - j) * m - 5
            r, _ = forest.find(n)
            require(not forest.bounded[r] and forest.front[r] == u, 'shadow old sink')
            forest.advance(u)
            r, _ = forest.find(n)
            require(
                not forest.bounded[r]
                and forest.front[r] == 9 ** (j + 1) * 8 ** (t - j - 1) * m - 5
                and forest.mass[r] == 1
                and len(forest.edges) == 3 * (j + 1),
                'normalizer retraces exactly the recorded OOE paths',
            )
            forest.audit_sinks()
        require(
            (forest.front[r], len(forest.edges), forest.J)
            == (row['frontier'], row['edges'], row['J']),
            'final shadow witness',
        )


def matching_checks(witness):
    counts = {(r['c'], r['x']): r['matches'] for r in witness['matching_counts']}
    count, nonzero = 0, 0
    for c in (1, -1):
        for x in [*range(2, 513), 1023, 8191, 20475]:
            triples = h.matches(x, c)
            if (c, x) in counts:
                require(len(triples) == counts[c, x], 'exact matching count')
            if x not in (39, 111, 127, 511, 1023):
                continue
            a, b = x // 2, (3 * x + 1) // 2
            vector = Counter({n: 3 * (a < n <= x) - 1 for n in range(1, b + 1)})
            for row in triples:
                n, v, u = row['n'], row['negative_odd_image'], row['negative_endpoint']
                require(
                    (vector[n], vector[v], vector[u]) == (2, -1, -1),
                    'unspent original charges',
                )
                del vector[n], vector[v], vector[u]
            nonzero += replay(3, c, x, vector, 2 * b + 1)
            count += 1
    require((count, nonzero) == (10, 10), 'nonzero matching replay domain')
    require(h.path(9, 3, 5, 1) == [9, 23, 58, 29], 'literal quinary contrast path')
    require(
        [5 * (7 < n <= 14) - 1 for n in (9, 23, 29)] == [4, -1, -1],
        'unpaid quinary weight',
    )


def check(checker):
    witness = json.loads(
        (Path(__file__).parents[1] / 'assets/history_witnesses.json').read_text()
    )
    clock_checks(witness)
    checker.check(
        'clock counterfamilies and seven complete guarded packet vectors', True
    )
    path_panels(witness)
    checker.check(
        '24 whole path panels, exact credits and 60 direct first-exit replays', True
    )
    credit_membership(witness)
    checker.check(
        'full residual unit witnesses and every original source membership', True
    )
    shadow_families(witness)
    checker.check(
        'seven actual-path shadow families, including 62 expanding turns', True
    )
    matching_checks(witness)
    checker.check(
        '1028 disjoint matching cutoffs, ten whole-vector replays and quinary contrast',
        True,
    )
    expected = witness['dip_census']
    require(
        [(r['q'], r['c'], r['B']) for r in expected]
        == [(3, 1, 8191), (3, -1, 8191), (5, 1, 512)],
        'dip census domain',
    )
    for row in expected:
        require(
            dip.census(row['q'], row['c'], row['B']) == row,
            'distinct-source dip census',
        )
    low = [n for n in range(1, 28) if 4616 in dip.trace_dip(n, 3, 1)[0]]
    require(low == [27], 'unique small sterile hitting source')
    post = []
    for n in range(1, 4617):
        path, complete, _ = dip.trace_dip(n, 3, 1)
        require(complete, 'complete path in sterile first-dip witness')
        if 4616 in path:
            hit = path.index(4616)
            if any(v < 28 for v in path[:hit]):
                post.append(n)
    require(post == [27 * 2**j for j in range(8)], 'eight original post-dip sources')
    checker.check(
        'complete ternary dip counts and explicit unresolved quinary starts', True
    )
