"""Replay source-preserving witnesses and finite independent comparisons.

These are author checks, not an independent verification tier.
"""

import json
from pathlib import Path
from itertools import product
from .checks import require as check
from .inverse_branches import (
    affine,
    at_branch,
    brute_forward,
    certify,
    f_end,
    f_prefix,
    family,
    greedy_trace,
    history,
    one_branch_full_runs,
    one_branch_unpriced,
    one_defect,
    one_runs,
    original_certificate,
    run_bound,
    search,
    step,
    valuation,
)


def run():
    """Recompute every finite claim in the inverse-branch construction."""
    asset = Path(__file__).resolve().parents[1] / 'assets/inverse_path_witnesses.json'
    data = json.loads(asset.read_text())
    results = {
        'source_bounds': test_source_bounds(),
        'fixed_sources': fixed_source_checks(),
        'refill_families': refill_families(),
        'independent_run_queries': independent_full_runs(),
        'shortest_witnesses': [],
        'run_queries': [],
        'delayed_merges': [],
        'word_comparisons': [],
    }
    for row in data['inverse']:
        n = row['n']
        original = f_end(n, row['blocks'])
        check(original[-1] == row['endpoint'], 'original F endpoint')
        certificate = certify(n, original, (row['m'], row['path']))
        for key in ('extra_odd', 'extra_twos'):
            check(certificate[key] == row[key], 'full original-source price')
        ball = search(n, original[-1], 32)
        check(
            ball['complete'] and ball['answer'] is not None,
            'complete accepting inverse ball',
        )
        check(len(ball['answer'][1]) == row['minimum_odd'], 'minimum odd-step count')
        # A replayed witness and a separate complete search establish the
        # stated length minimum, not a minimum among all smaller sources.
        certify(n, original, ball['answer'])
        results['shortest_witnesses'].append(certificate)
        if n == 1275:
            check(
                greedy_trace(original[-1], n, 32)['kind'] == 'dead',
                'short-extra witness needs a genuine branch',
            )
            check(64 * n - 33 == 81 * row['m'], 'four-extra-odd affine formula')
            check(n % 64 == 59 and n % 81 == 60, 'joint binary and ternary phase')
    cases = [
        (188629308582567, 2, 2128, 176640523080519),
        (753147, 3, 841, None),
        (619468888059, 7, 1750, None),
        (1275, 2, 412, 1007),
        (39, 2, 182, None),
        (16324603, 9, 1033, None),
    ]
    for n, blocks, radius, expected in cases:
        query = one_branch_full_runs(n, f_end(n, blocks), 4)
        check(query['radius'] == radius, 'source-derived radius')
        sources = {hit['m'] for hit in query['hits']}
        check(
            sources == (set() if expected is None else {expected}),
            'complete one-branch four-run acceptance',
        )
        results['run_queries'].append(query)
    signed = one_branch_full_runs(5, [5], 4, -1)
    check(signed['radius'] == 36 and not signed['hits'], 'signed run-budget control')
    results['run_queries'].append(signed)
    for n, y, a, b in [
        (39, 76, 3, 1),
        (16324603, 70681648, 3, 1),
        (5, 5, 3, -1),
        (7, 407433, 5, 1),
    ]:
        query = search(n, y, 32, a, b)
        check(
            query['complete'] and query['answer'] is None,
            'negative certificate only through odd radius 32',
        )
    compared = 0
    for a, b in ((3, 1), (3, -1), (5, 1)):
        for n in range(3, 35):
            for y in range(n + 1, 3 * n + 1):
                direct = brute_forward(n, y, 8, a, b)
                query = search(n, y, 8, a, b)
                check(query['complete'], 'small inverse ball has no node cutoff')
                check(
                    bool(direct) == bool(query['answer']),
                    'forward and inverse acceptance agree',
                )
                if direct:
                    check(
                        direct[0] == len(query['answer'][1]),
                        'independent shortest-odd comparison',
                    )
                compared += 1
    results['forward_ball_comparisons'] = compared
    for args in (
        (39, 76, 10),
        (753147, 1429805, 10),
        (188629308582567, 477467937349625, 12),
        (5, 5, 10, 3, -1),
        (7, 407433, 6, 5, 1),
    ):
        results['word_comparisons'].append(independent_words(*args))
    results['valuation_checks'] = valuation_controls(data)
    for row in data['delayed_merges']:
        n, m, t = row['n'], row['m'], row['t']
        original, alternate = history(n), history(m)
        y = original[t]
        check(y == row['endpoint'] and m < n, 'same-source delayed merge')
        j = alternate.index(y)
        check(original[t:] == history(y), 'actual original suffix is retained')
        check(alternate[j:] == history(y), 'smaller ancestor has the same suffix')
        check(f_prefix(n)[1] < t, 'displayed merge occurs after initial F prefix')
        results['delayed_merges'].append(
            dict(
                **row,
                certificate=original_certificate(
                    n, original[: t + 1], alternate[: j + 1]
                ),
            )
        )
    return results


def valuation_controls(data):
    """Replay the formula and its F echo, with both control maps."""
    counts = []
    for a, b in ((3, 1), (3, -1), (5, 1)):
        count = sum(one_defect(y, a, b) is not None for y in range(1, 100001))
        counts.append(dict(a=a, b=b, endpoints=100000, accepted_words=count))
    for row in data['delayed_merges']:
        n = row['n']
        if n in (1096359, 29152999, 43882491):
            candidate = one_defect(row['endpoint'])
            check(
                candidate is not None and candidate['m'] == row['m'],
                'valuation merge witness',
            )
        u = n
        for letter in f_prefix(n)[0]:
            d = int(letter)
            z = (3**d * (u + 1) - 2**d) // 2 ** (d + 1)
            if z & 1 and u % 3 == 1:
                candidate = one_defect(step(z))
                check(
                    candidate is not None
                    and candidate['m'] == u
                    and candidate['r'] == d + 1,
                    'F valuation functional returns the existing source',
                )
            u = z
    check([step(x, 3, -1) for x in (5, 7, 10)] == [7, 10, 5], 'signed cycle survives')
    check(
        all(
            one_defect(y, 3, -1) is None or one_defect(y, 3, -1)['m'] >= 5
            for y in (5, 7, 10)
        ),
        'valuation functional does not exclude signed cycle',
    )
    cycle = [5, 13, 33, 83, 208, 104, 52, 26, 13]
    check(
        all(step(x, 5, 1) == y for x, y in zip(cycle, cycle[1:])),
        'bounded quinary control has no descent below its start',
    )
    check(min(cycle[1:]) > 5, 'stopping scan needs cycle detection')
    x = 7
    for _ in range(2000):
        candidate = one_defect(x, 5, 1)
        check(
            candidate is None or candidate['m'] >= 7,
            'finite quinary functional control',
        )
        x = step(x, 5, 1)
    return counts


def independent_words(n, y, R, a=3, b=1):
    """Enumerate all words; final integrality forces each inverse step."""
    hits = {}
    period = {3: 2, 5: 4}[a]
    for r in range(R + 1):
        for word in product(range(1, period + 1), repeat=r):
            row = family(n, y, word, a, b)
            for j, m in zip(row['accepting_j'], row['sources'], strict=True):
                if j not in hits:
                    hits[j] = (r, m)
    direct = at_branch(n, y, R, a, b)
    expected = {
        hit['j']: (len(hit['tail']), hit['source']) for hit in direct['successes']
    }
    check(hits == expected, 'hits == expected')
    return dict(n=n, y=y, R=R, a=a, b=b, hits=hits)


def independent_full_runs():
    """Forward enumeration independently checks finite query decisions."""
    checked = 0
    for b in (1, -1):
        for n in range(4, 25):
            for K in (1, 2):
                R = run_bound(n, K)['R'] + 1
                accepting = set()
                for m in range(3, n, 2):
                    x, exps = (m, [])
                    for _ in range(R):
                        z = 3 * x + b
                        e = valuation(z, 2)
                        for partial in range(1, e + 1):
                            y = z // 2**partial
                            path = exps + [partial]
                            if (
                                n < y <= 3 * n
                                and one_runs(path) <= K
                                and (sum((k >= 3 for k in path)) <= 1)
                            ):
                                accepting.add(y)
                        exps.append(e)
                        x = z // 2**e
                        if (
                            x == 1
                            or one_runs(exps) > K
                            or sum((k >= 3 for k in exps)) > 1
                        ):
                            break
                for y in range(n + 1, 3 * n + 1):
                    result = one_branch_unpriced(n, y, K, b)
                    check(result == (y in accepting), 'result == (y in accepting)')
                    checked += 1
    return dict(
        queries=checked, odd_sources_below=24, run_budgets=[1, 2], maps=['3x+1', '3x-1']
    )


def test_source_bounds():
    rows = []
    for b in (1, -1):
        count = 0
        for m in range(3, 2000, 2):
            n = m + 1
            caps = [run_bound(n, K) for K in range(5)]
            x, previous, K, r = (m, None, 0, 0)
            while x > 1 and K <= 4:
                check(
                    x <= caps[K]['height'] and r <= caps[K]['R'],
                    "x <= caps[K]['height'] and r <= caps[K]['R']",
                )
                y = 3 * x + b
                e = valuation(y, 2)
                y >>= e
                if y == 1:
                    break
                K += e == 1 and previous != 1
                if K > 4:
                    break
                previous, x = (e, y)
                r += 1
                count += 1
                check(r < 100000, 'r < 100000')
        rows.append(
            dict(
                a=3,
                b=b,
                odd_sources_from=3,
                odd_sources_below=2000,
                run_budget=4,
                checked_transitions=count,
            )
        )
    check(
        (5 * 7 + 1) // 4 == 9 and valuation(5 * 7 + 1, 2) == 2,
        '(5 * 7 + 1) // 4 == 9 and valuation(5 * 7 + 1, 2) == 2',
    )
    rows.append(dict(a=5, b=1, n=7, exponent=2, next_odd=9, nonunit_contraction=False))
    return rows


def fixed_source_checks():
    rows = []
    for seed in (1, 3, 27, (4**8 - 1) // 3, 2**30):
        original = history(seed)
        check(1 in original, '1 in original')
        x = seed
        while x % 2 == 0:
            x //= 2
        r, K, previous, largest_R = (0, 0, None, 0)
        bounds = {}
        while x > 1:
            z = 3 * x + 1
            e = valuation(z, 2)
            y = z // 2**e
            if y == 1:
                break
            K += e == 1 and previous != 1
            previous, x = (e, y)
            r += 1
            if K not in bounds:
                bounds[K] = run_bound(seed + 1, K)
            bound = bounds[K]
            check(
                r <= bound['R'] and x <= bound['height'],
                "r <= bound['R'] and x <= bound['height']",
            )
            largest_R = max(largest_R, bound['R'])
        rows.append(
            dict(
                original_source=seed,
                full_shortcut_steps=len(original) - 1,
                reaches_one=True,
                checked_odd_transitions=r,
                expanding_runs_before_final_drop=K,
                largest_checked_radius=largest_R,
            )
        )
    return rows


def refill_families():
    rows = []
    for h in (3, 9, 15, 63, 255, 1023):
        check(h % 6 == 3, 'h % 6 == 3')
        n = 3**h
        y = (3 * n + 1) // 2
        check(n % 8 == 3 and y == step(n), 'n % 8 == 3 and y == step(n)')
        z = (8 * y - 1) // 3
        check(z == 4 * n + 1, 'z == 4 * n + 1')
        trace = greedy_trace(z, n, h + 10)
        check(
            trace['kind'] == 'dead' and trace['path'] == [2] * h + [1],
            "trace['kind'] == 'dead' and trace['path'] == [2] * h + [1]",
        )
        check(
            trace['source'] == (2 * 4 ** (h + 1) + 1) // 3 > z,
            "trace['source'] == (2 * 4 ** (h + 1) + 1) // 3 > z",
        )
        rows.append(
            dict(
                kind='long_mandatory_run',
                h=h,
                source_bits=n.bit_length(),
                branch_power=1,
                tail_length=len(trace['path']),
                terminal_bits=trace['source'].bit_length(),
            )
        )
    for h in (2, 18, 34, 130, 1026):
        check(h % 16 == 2, 'h % 16 == 2')
        n = (3 ** (h + 1) + 1) // 4
        y = (3 * n + 1) // 2
        z = (8 * y - 1) // 3
        check(n % 16 == 7 and y == step(n), 'n % 16 == 7 and y == step(n)')
        check(
            z == 3 ** (h + 1) + 2 and valuation(z + 1, 3) == 1,
            'z == 3 ** (h + 1) + 2 and valuation(z + 1, 3) == 1',
        )
        w = (2 * z - 1) // 3
        check(
            w == 2 * 3**h + 1 and valuation(w - 1, 3) == h,
            'w == 2 * 3 ** h + 1 and valuation(w - 1, 3) == h',
        )
        trace = greedy_trace(z, n, h + 10)
        check(
            trace['kind'] == 'dead' and trace['path'] == [1] + [2] * h,
            "trace['kind'] == 'dead' and trace['path'] == [1] + [2] * h",
        )
        check(
            trace['source'] == 2 * 4**h + 1 > z, "trace['source'] == 2 * 4 ** h + 1 > z"
        )
        rows.append(
            dict(
                kind='valuation_refill',
                h=h,
                source_bits=n.bit_length(),
                branch_power=1,
                initial_valuation=1,
                refilled_valuation=h,
                tail_length=len(trace['path']),
            )
        )
    return rows
