"""Exact rational obligations for the original-source birth boundary.

No numerical optimizer, private inputs, or cached successes are used.
The mathematical reduction has author standing only.
"""

from fractions import Fraction as Q
import heapq
from types import SimpleNamespace
from .checks import require
from .cohort_compression import geometry, stocks


def prices():
    N = 512
    g = geometry(N, True)
    variables, rows, incoming, active, aggregate, edges, parents, counts = g
    active = set(active)
    equation = {z: (c, k) for c, k, z in aggregate}
    deps = {z: {r for r, a in equation[z][0].items() if r != z and a} for z in active}
    future = {z: set() for z in active}
    for z, rs in deps.items():
        for r in rs:
            future[r].add(z)
    ready = [z for z in active if not deps[z]]
    heapq.heapify(ready)
    U, order = ({}, [])
    while ready:
        z = heapq.heappop(ready)
        c, k = equation[z]
        U[z] = max(Q(0), k + sum((a * U[r] for r, a in c.items() if r != z), Q(0)))
        order.append(z)
        for v in future[z]:
            deps[v].remove(z)
            if not deps[v]:
                heapq.heappush(ready, v)
    require(len(order) == len(active), 'Exact check: len(order) == len(active)')
    e = {z: Q(int(bool(edges[z]) and edges[z][0] > N), z * z) for z in active}
    p = {}
    for z in reversed(order):
        require(0 <= e[z] <= Q(1, z * z), 'Exact check: 0 <= e[z] <= Q(1, z * z)')
        p[z] = e[z] if U[z] > 0 else Q(0)
        c, k = equation[z]
        for r, a in c.items():
            if r != z:
                e[r] += a * p[z]
    d = {z: e[z] - p[z] for z in active}
    require(
        all((d[z] * U[z] == 0 for z in active)),
        'Exact check: all((d[z] * U[z] == 0 for z in active))',
    )

    def path(r, s):
        x, h2, peak, m, o, b = (r, Q(1), r, 0, 0, 0)
        out = []
        while x != s:
            odd = x & 1
            if odd:
                b = 3 * b + (1 << m)
                o += 1
            m += 1
            h2 *= Q(9 if odd else 1, 4)
            x = (3 * x + 1) // 2 if odd else x // 2
            peak = max(peak, x)
            require(
                (1 << m) * x == 3**o * r + b,
                'Exact check: (1 << m) * x == 3 ** o * r + b',
            )
            out.append(
                {'x': x, 'h2': h2, 'peak': peak, 'odd': odd, 'm': m, 'o': o, 'b': b}
            )
            require(len(out) <= 100000, 'Exact check: len(out) <= 100000')
        return out

    def debit(event, earlier_peak):
        x = event['x']
        if x not in active or max(earlier_peak, event['peak']) > 64 * x:
            return Q(0)
        return 1 - Q(2 * x - 1, 2 * x) ** 6 if event['odd'] else Q(1)

    checks, fixtures, caps, false_kill = ([], [], [], [])
    for r in sorted(active):
        if not edges[r] or edges[r][0] > N:
            continue
        s = edges[r][0]
        segment = path(r, s)
        own_h2 = segment[-1]['h2']
        require(
            p[r] <= Q(2 * s - 1, 2 * s) ** 6 * own_h2 * p[s],
            'Exact check: p[r] <= Q(2 * s - 1, 2 * s) ** 6 * own_h2 * p[s]',
        )
        mid = [u for u in segment[:-1] if u['x'] in active]
        if p[r] and any((p[u['x']] == 0 for u in mid)):
            false_kill.append(
                {
                    'r': r,
                    's': s,
                    'p_r': str(p[r]),
                    'zero_prices': [u['x'] for u in mid if p[u['x']] == 0],
                }
            )
        if r % 4:
            continue
        v = r // 4
        require(
            mid and mid[0]['x'] == v and (not mid[0]['odd']),
            "Exact check: mid and mid[0]['x'] == v and (not mid[0]['odd'])",
        )
        require(debit(mid[0], r) == 1, 'Exact check: debit(mid[0], r) == 1')
        chain = []
        t = v
        start_h2 = mid[0]['h2']
        accumulated = Q(0)
        correction = Q(0)
        while t != s:
            require(t in active and edges[t], 'Exact check: t in active and edges[t]')
            w = edges[t][0]
            require(t < w <= s, 'Exact check: t < w <= s')
            local = path(t, w)
            chain.append(t)
            accumulated += start_h2 * d[t]
            for event in local[:-1]:
                if event['x'] in active:
                    local_delta = debit(event, t)
                    old_delta = debit(event, r)
                    require(
                        local_delta >= old_delta,
                        'Exact check: local_delta >= old_delta',
                    )
                    correction += (
                        start_h2
                        * event['h2']
                        * (local_delta - old_delta)
                        * p[event['x']]
                    )
            if w != s:
                event = local[-1]
                slack = 1 - Q(2 * w - 1, 2 * w) ** 6
                deficit = slack - debit(event, r)
                require(deficit >= 0, 'Exact check: deficit >= 0')
                correction += start_h2 * event['h2'] * deficit * p[w]
            start_h2 *= local[-1]['h2']
            t = w
        require(
            sum((d[t] > 0 for t in chain)) <= 1,
            'Exact check: sum((d[t] > 0 for t in chain)) <= 1',
        )
        require(
            e[r] == accumulated + correction,
            'Exact check: e[r] == accumulated + correction',
        )
        row = {
            'r': r,
            's': s,
            'path': [r] + [u['x'] for u in segment],
            'record_chain_from_quarter': chain,
            'p_r': str(p[r]),
            'e_r': str(e[r]),
            'reset_contribution': str(accumulated),
            'history_guard_correction': str(correction),
            'reset_prices': {t: str(d[t]) for t in chain if d[t]},
            'normalized_price': str(r * r * p[r]),
        }
        checks.append(row)
        if p[r] and accumulated:
            fixtures.append(row)
        if correction:
            caps.append(row)
    for row in fixtures:
        r, s = (row['r'], row['s'])
        chain = row['record_chain_from_quarter']
        require(
            [t for t in chain if d[t]] == [r // 4],
            'Exact check: [t for t in chain if d[t]] == [r // 4]',
        )
        require(e[r] == d[r // 4] / 16, 'Exact check: e[r] == d[r // 4] / 16')
        theta = p[r] / (Q(2 * s - 1, 2 * s) ** 6 * path(r, s)[-1]['h2'] * p[s])
        expected = Q(1)
        for t in chain[1:]:
            expected *= Q(2 * t - 1, 2 * t) ** 6
        require(theta == expected, 'Exact check: theta == expected')
        row['relative_record_price_retention'] = str(theta)
    out = {
        'N': N,
        'all_prices_verified': len(p),
        'quarter_descent_identities': checks,
        'positive_price_across_full_even_debit': fixtures,
        'history_guard_corrections': caps,
        'zero_future_active_price_does_not_kill_earlier_price': false_kill,
        'stocks': {z: str(U[z]) for z in active},
        'prices': {z: str(p[z]) for z in active},
        'reduced_costs': {z: str(d[z]) for z in active},
    }
    require(len(active) == 170 and len(variables) == 544, 'complete N=512 geometry')
    require(len(checks) == 6, 'all six interior quarter descents')
    require(
        [row['r'] for row in fixtures] == [188, 380], 'two protected price witnesses'
    )
    require(len(false_kill) == 7, 'seven arbitrary-future zero-price counterexamples')
    for r, lo, hi, theta in (
        (188, Q(805, 1000), Q(806, 1000), Q(4176088873797475881, 4565571811399696384)),
        (380, Q(896, 1000), Q(897, 1000), Q(6053445140625, 6327518887936)),
    ):
        require(lo < r * r * p[r] < hi, ('stated protected price enclosure', r))
        row = next((row for row in fixtures if row['r'] == r))
        require(
            Q(row['relative_record_price_retention']) == theta,
            ('stated exact retained fraction', r),
        )
    W, A = stocks(N, active, parents, U)
    K = sum(
        (W[r] / (r * r) for r in range(1, N + 1) if edges[r] and edges[r][0] > N), Q(0)
    )
    c0 = sum(
        (Q(1, r * r) for r in range(1, N + 1) if edges[r] and edges[r][0] > N), Q(0)
    )
    require(
        c0 + sum((p[z] * equation[z][1] for z in active), Q(0)) == K,
        'exact primal-dual equality',
    )
    births = {z: sum((a for _, a in parents[z]), Q(0)) for z in active}
    require(
        all((max(equation[z][1], Q(0)) <= births[z] for z in active)),
        'positive row constants dominated by births',
    )
    require(
        all((edges[n][0] <= Q(3 * n + 1, 2) for n in range(1, N + 1) if edges[n])),
        'record endpoint bound',
    )
    for R in (16, 32, 64, 128, 256):
        mr, mn = ((2 * R - 1) // 3, (2 * N - 1) // 3)
        tail = sum((p[z] * max(equation[z][1], Q(0)) for z in active if z > R), Q(0))
        majorant = sum((births[z] / z**2 for z in active if z > R), Q(0))
        require(tail <= majorant <= Q(1, mr), ('positive birth tail', R))
        low = sum((p[z] * max(equation[z][1], Q(0)) for z in active if z <= R), Q(0))
        require(
            K + Q(1, N) <= Q(1, mn) + low + Q(1, mr),
            ('complete boundary upper bound', R),
        )
    return SimpleNamespace(N=N, g=g, p=p, e=e, U=U, equation=equation, report=out)
