"""Refine the two triangle conditions on eligible stars, retaining literal rows.

Precompute edges once and examine only stars whose two inputs have Q >= 1.
This tests quality slack and orientation, rather than redoing all raw triples.
"""

from literal import output_path

from fractions import Fraction as F
from itertools import combinations
import json
import literal as j


def run(n, anchors, p=3):
    hs = j.history(n, max(anchors), p)
    levels = {}
    for t in anchors:
        z = j.original(n, t, p)
        for off in range(1, t + 1):
            for q, x in j.partial_rows(z, off, p).items():
                if q:
                    levels.setdefault(q, []).append(x)
    summary = dict(
        n=n,
        p=p,
        anchors=anchors,
        eligible=0,
        strict_joint=0,
        weighted_certificate=0,
        actual_good_lower_price=0,
        actual_good_price_at_most_128=0,
        certified_price_at_most_128=0,
    )
    best = {}
    joint_records = []
    output_banks = {
        name: {} for name in ('strict_joint', 'weighted', 'oriented_quality')
    }
    for q, verts in levels.items():
        edges = {}
        good_neighbors = {}
        for i, x in enumerate(verts):
            for k in range(i + 1, len(verts)):
                y = verts[k]
                if y['N'] <= x['N'] or y['s'] <= x['s']:
                    continue
                r = j.pair(x, y, hs[0])
                edges[i, k] = r
                if r and r['Q'] >= 1:
                    good_neighbors.setdefault(i, []).append(k)
        for i, neighbors in good_neighbors.items():
            for jj, k in combinations(neighbors, 2):
                if (jj, k) not in edges:
                    continue
                x, y, z = verts[i], verts[jj], verts[k]
                orig = [edges[i, jj], edges[i, k], edges[jj, k]]
                if orig[2] is None or orig[0]['ray'] == orig[1]['ray']:
                    continue
                T = z['N']
                a, b, c = [j.press.reanchor(hs[T], r['ray']) for r in orig]
                gs = []
                for r, loc in zip(orig, (a, b, c)):
                    A, B = r['ray']
                    g = __import__('math').gcd(
                        2**T * A, p ** hs[T]['s'] * B - A * hs[T]['C']
                    )
                    gs.append(g)
                    j.need(loc['Q'] == r['Q'], 'same source quality')
                W = [2 ** (v['N'] + v['k']) * v['p'] for v in (x, y, z)]
                alpha, beta, gamma = (
                    W[1] * orig[1]['G'],
                    W[2] * orig[0]['G'],
                    W[0] * orig[2]['G'],
                )
                lp, mp = (
                    F(abs(alpha) * gs[1], abs(gamma) * gs[2]),
                    F(abs(beta) * gs[0], abs(gamma) * gs[2]),
                )
                lq, mq = (
                    F(abs(alpha) * 2 ** orig[1]['nu'], abs(gamma) * 2 ** orig[2]['nu']),
                    F(abs(beta) * 2 ** orig[0]['nu'], abs(gamma) * 2 ** orig[2]['nu']),
                )
                prices = [r['price'] for r in (a, b, c)]
                pbound = lp * prices[1] + mp * prices[0]
                qbound = 1 / (lq / orig[1]['Q'] + mq / orig[0]['Q'])
                j.need(
                    prices[2] <= pbound and orig[2]['Q'] >= qbound,
                    'both rigorous bounds',
                )
                summary['eligible'] += 1
                joint = lp + mp <= 1 and lq + mq <= 1 and pbound < max(prices[:2])
                weighted = qbound >= 1 and pbound < max(prices[:2])
                actual = orig[2]['Q'] >= 1 and prices[2] < max(prices[:2])
                oriented = qbound >= 1 and prices[2] < max(prices[:2])
                cheap = actual and prices[2] <= 128
                summary['strict_joint'] += joint
                summary['weighted_certificate'] += weighted
                summary['actual_good_lower_price'] += actual
                summary['actual_good_price_at_most_128'] += cheap
                summary['certified_price_at_most_128'] += weighted and prices[2] <= 128
                rec = dict(
                    cuts=[x['N'], y['N'], z['N']],
                    q=q,
                    offsets=[x['offset'], y['offset'], z['offset']],
                    prices=prices,
                    Q=[r['Q'] for r in orig],
                    price_bound=pbound,
                    quality_lower=qbound,
                    price_weights=[lp, mp],
                    quality_weights=[lq, mq],
                    outer_merger=x['p'] == z['p'],
                    original_rays=[r['ray'] for r in orig],
                )
                for name, test, bound in (
                    ('strict_joint', joint, pbound),
                    ('weighted', weighted, pbound),
                    ('oriented_quality', oriented, F(prices[2])),
                ):
                    if test:
                        bank = output_banks[name].setdefault(T, {})
                        ray = tuple(orig[2]['ray'])
                        if ray not in bank or bound < bank[ray]['certified_price']:
                            bank[ray] = dict(
                                certified_price=bound,
                                actual_price=prices[2],
                                Q_lower=qbound,
                                ray=ray,
                                provenance=rec,
                            )
                for name, test in (
                    ('strict_joint', joint),
                    ('weighted', weighted),
                    ('actual', actual),
                    ('missed_cheap', cheap and not weighted),
                ):
                    if test and (
                        name not in best or prices[2] < best[name]['prices'][2]
                    ):
                        best[name] = rec
                if joint:
                    joint_records.append(rec)
    summary['best'] = best
    summary['joint_records'] = joint_records
    summary['independent_output_pairs'] = {}
    for name, by_time in output_banks.items():
        summary['independent_output_pairs'][name] = {}
        for T, bank in sorted(by_time.items()):
            chosen = sorted(
                bank.values(), key=lambda r: (r['certified_price'], r['actual_price'])
            )[:2]
            if len(chosen) == 2:
                a, b = chosen[0]['ray'], chosen[1]['ray']
                j.need(
                    a[0] * b[1] != b[0] * a[1], 'two independent output rays at ONE cut'
                )
                summary['independent_output_pairs'][name][T] = dict(
                    distinct_outputs=len(bank), chosen=chosen
                )
    return summary


if __name__ == '__main__':
    cases = [
        (
            129999294555010143092735,
            [77, 78, 81, 82, 83, 84, 86, 87, 88, 89, 90, 92, 94, 96],
            3,
        ),
        (4194303, [22, 26, 38, 40, 45, 47, 48], 3),
        (13, [7, 14, 21], 5),
        (-5, [3, 6, 9], 3),
    ]
    for n, cuts, p in cases:
        out = run(n, cuts, p)
        output_path(f'refined_{n}_{p}.json').write_text(
            json.dumps(out, default=str, indent=2) + '\n'
        )
        print(
            json.dumps(
                {
                    k: v
                    for k, v in out.items()
                    if k not in ('best', 'joint_records', 'independent_output_pairs')
                }
            ),
            flush=True,
        )
