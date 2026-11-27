"""Unconditioned merger-star search, with both norm budgets paid.

Input is an original and declared full-pd anchors. No desired output operator
is supplied. All positive conductors, all donor offsets, and every middle
endpoint are searched. Output rays must have an explicit quality certificate;
two different rays at one common cut, not an old maximum, define a pair.
"""

from literal import output_path

from collections import defaultdict
from fractions import Fraction as F
import itertools
import json
import time

import literal as j


def run(
    n,
    anchors,
    common_cuts=None,
    epsilon=F(1),
    native=3,
    objective='price',
    require_pd_endpoints=True,
    cost_prune=True,
):
    if native == 3:
        hs, D = j.complete_history(n)
        j.need(
            all(
                (not require_pd_endpoints or D[t] == 3 * j.order(hs[t]['x'] + 1, 2))
                and min(z['x'] for z in hs[: t + 1]) >= n
                for t in anchors
            ),
            'declared endpoint conditions and whole source floor',
        )
    else:
        hs = j.history(n, max(anchors), native)
    cuts = anchors if common_cuts is None else common_cuts
    if native == 3:
        j.need(
            all(D[t] == 3 * j.order(hs[t]['x'] + 1, 2) for t in cuts),
            'every common cut is full pd',
        )
    j.need(objective in ('price', 'cost'), 'declared objective')
    clearing = defaultdict(list)
    by_id = {}
    for t in anchors:
        z = j.original(n, t, native)
        for off in range(1, t + 1):
            levels = j.partial_rows(z, off, native)
            for q, r in levels.items():
                if q:
                    clearing[q].append(r)
                    by_id[t, off, q] = r
    counts = defaultdict(int)
    outputs = {T: {} for T in cuts}
    pair_cache = {}

    def row(x, y, T):
        key = (x['N'], x['offset'], y['N'], y['offset'], x['q'], T)
        if key not in pair_cache:
            pair_cache[key] = j.pair(x, y, hs[T])
            if pair_cache[key] is not None:
                pair_cache[key]['cost'] = (
                    F(pair_cache[key]['price']) / pair_cache[key]['Q']
                )
        return pair_cache[key]

    for q, clearing_q in sorted(clearing.items(), reverse=True):
        groups = defaultdict(list)
        for x in clearing_q:
            groups[x['p']].append(x)
        for group in groups.values():
            for x, z in itertools.combinations(group, 2):
                if not x['N'] < z['N'] or not x['s'] < z['s']:
                    continue
                counts['merger_pairs'] += 1
                native_ref = row(x, z, z['N'])
                if native_ref is None or native_ref['Q'] < epsilon:
                    continue
                counts['good_references'] += 1
                for y in clearing_q:
                    if not x['N'] < y['N'] < z['N'] or not x['s'] < y['s'] < z['s']:
                        continue
                    counts['good_reference_triples'] += 1
                    W = [2 ** (r['N'] + r['k']) * r['p'] for r in (x, y, z)]
                    for T in cuts:
                        c = row(y, z, T)
                        if c is None:
                            continue
                        if objective == 'cost' and cost_prune and len(outputs[T]) == 2:
                            # Any triangle certificate is >= the actual cost.
                            # A candidate above the current second certificate
                            # cannot improve either of the selected two rows.
                            threshold = max(r['score'] for r in outputs[T].values())
                            if c['cost'] >= threshold:
                                counts['exact_cost_prunes'] += 1
                                continue
                        a, b = row(x, y, T), row(x, z, T)
                        if a is None or b is None or c is None or a['ray'] == b['ray']:
                            continue
                        alpha, beta, gamma = W[1] * b['G'], W[2] * a['G'], W[0] * c['G']
                        qbound = F(
                            abs(gamma) * 2 ** c['nu'],
                            abs(alpha) * b['H'] + abs(beta) * a['H'],
                        )
                        if qbound < epsilon:
                            continue
                        lp = F(abs(alpha) * b['g'], abs(gamma) * c['g'])
                        mp = F(abs(beta) * a['g'], abs(gamma) * c['g'])
                        pbound = lp * b['price'] + mp * a['price']
                        u = F(alpha * b['g'], gamma * c['g'])
                        v = F(-beta * a['g'], gamma * c['g'])
                        j.need(
                            all(
                                c['local'][l] == u * b['local'][l] + v * a['local'][l]
                                for l in (0, 1)
                            ),
                            'literal signed local relation',
                        )
                        j.need(c['price'] <= pbound and c['Q'] >= qbound, 'two budgets')
                        counts['certificates'] += 1
                        rec = dict(
                            cuts=[x['N'], y['N'], z['N']],
                            offsets=[x['offset'], y['offset'], z['offset']],
                            q=q,
                            common_cut=T,
                            numerators=[r['p'] for r in (x, y, z)],
                            clocks=[r['k'] for r in (x, y, z)],
                            W=W,
                            rows=[a, b, c],
                            quality_lower=qbound,
                            price_bound=pbound,
                            signed_weights=[u, v],
                            available=z['N'],
                            cost_bound=pbound / qbound,
                            score=pbound if objective == 'price' else pbound / qbound,
                        )
                        old = outputs[T].get(c['ray'])
                        if old is None or (rec['score'], z['N']) < (
                            old['score'],
                            old['available'],
                        ):
                            outputs[T][c['ray']] = rec
                            if objective == 'cost' and len(outputs[T]) > 2:
                                worst = max(
                                    outputs[T],
                                    key=lambda r: (outputs[T][r]['score'], r),
                                )
                                del outputs[T][worst]
        # Only certificates persist between levels; recomputing cheap pairs
        # avoids storing every row in every common-cut representation.
        pair_cache.clear()
    reports = []
    for T in cuts:
        records = sorted(
            outputs[T].values(), key=lambda z: (z['score'], z['rows'][2]['ray'])
        )
        first = records[:2]
        if len(first) == 2:
            r, s = (z['rows'][2] for z in first)
            j.need(
                r['ray'][0] * s['ray'][1] != r['ray'][1] * s['ray'][0],
                'independent nonzero output rays at one common cut',
            )
        reports.append(
            dict(
                T=T,
                retained_outputs=len(records),
                first_two=first,
                certified_potential=(
                    first[0]['cost_bound'] * first[1]['cost_bound']
                    if len(first) == 2
                    else None
                ),
            )
        )
    return dict(
        n=n,
        native=native,
        anchors=anchors,
        epsilon=epsilon,
        objective=objective,
        require_pd_endpoints=require_pd_endpoints,
        exact_cost_pruning=objective == 'cost' and cost_prune,
        counts=dict(counts),
        reports=reports,
    )


if __name__ == '__main__':
    specs = [
        (4194303, [22, 26, 38, 40, 45, 47, 48], [40, 45, 48]),
        (
            129999294555010143092735,
            [77, 78, 81, 82, 83, 84, 86, 87, 88, 89, 90, 92, 94, 96],
            [77, 84, 96],
        ),
    ]
    for n, anchors, common in specs:
        start = time.monotonic()
        result = run(n, anchors, common)
        output_path(f'merger_budget_{n}.json').write_text(
            json.dumps(result, default=str, indent=2) + '\n'
        )
        print(
            json.dumps(
                dict(
                    n=n,
                    seconds=time.monotonic() - start,
                    counts=result['counts'],
                    reports=[
                        dict(
                            T=r['T'],
                            outputs=r['retained_outputs'],
                            pair=[
                                dict(
                                    local=z['rows'][2]['local'],
                                    price=z['rows'][2]['price'],
                                    certified_price=str(z['price_bound']),
                                    quality_lower=str(z['quality_lower']),
                                    cuts=z['cuts'],
                                    offsets=z['offsets'],
                                    q=z['q'],
                                )
                                for z in r['first_two']
                            ],
                        )
                        for r in result['reports']
                    ],
                )
            ),
            flush=True,
        )
