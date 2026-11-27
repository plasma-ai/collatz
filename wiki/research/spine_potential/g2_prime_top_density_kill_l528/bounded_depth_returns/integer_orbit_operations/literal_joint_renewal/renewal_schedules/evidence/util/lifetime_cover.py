"""Exact one-original lifetime cover with fully paid common-cut switches.

The finite vertex set is declared, all its positive common conductors included.
Originals are never changed by transport.  Storage uses N^4 <= B0*X, where
N=P/Q and B0=R_entry^2/X_entry.  Thus a switch between two stored originals
pays (N_old*N_new)^2 <= B0*X.  Every intervening actual letter is checked.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction as F

from renewal_support import canonical, lit


SPECS = [
    dict(
        n=109777992601182043,
        p=3,
        start=60,
        end=92,
        descs=[
            (70, 55, 74, 61, 7),
            (57, 57, 66, 57, 1),
            (76, 53, 82, 62, 3),
            (89, 48, 91, 53, 1),
        ],
    ),
    dict(
        n=4194303,
        p=3,
        start=22,
        end=54,
        descs=[
            (28, 28, 32, 23, 1),
            (26, 21, 33, 21, 4),
            (47, 16, 48, 18, 1),
            (46, 27, 48, 16, 2),
        ],
    ),
    dict(
        n=129999294555010143092735,
        p=3,
        start=77,
        end=100,
        descs=[
            (83, 81, 87, 74, 1),
            (77, 77, 81, 76, 4),
            (95, 83, 99, 71, 1),
            (87, 81, 99, 75, 5),
        ],
    ),
    dict(n=13, p=5, start=7, end=28, descs=[(15, 5, 16, 6, 2), (9, 9, 14, 4, 2)]),
]


def mixed_reach(curves, cuts, start, end, level):
    """Exact product at a cut can pay an old ray that just left its solo budget."""
    active = {r for r, z in curves.items() if z['trace'][0]['J'] <= level}
    if not active:
        return dict(until=start - 1, path=[])
    pred = {}
    for t in range(start + 1, end):
        affordable = {
            r for r, z in curves.items() if z['trace'][t - start]['J'] <= level
        }
        if t in cuts:
            donor = min(active, key=lambda r: (curves[r]['trace'][t - start]['J'], r))
            oldJ = curves[donor]['trace'][t - start]['J']
            new = {
                r
                for r in affordable
                if oldJ * curves[r]['trace'][t - start]['J'] <= level**2
            }
            for r in new:
                pred[t, r] = r if r in active else donor
        else:
            new = active & affordable
            for r in new:
                pred[t, r] = r
        if not new:
            end = t
            break
        active = new
    r = min(active, key=lambda r: (curves[r]['trace'][end - start - 1]['J'], r))
    path = [dict(t=end - 1, ray=r)]
    for t in range(end - 1, start, -1):
        r = pred[t, r]
        path.append(dict(t=t - 1, ray=r))
    path.reverse()
    for before, after in itertools.pairwise(path):
        if before['ray'] != after['ray']:
            t = after['t']
            oldJ = curves[before['ray']]['trace'][t - start]['J']
            newJ = curves[after['ray']]['trace'][t - start]['J']
            lit.need(t in cuts and oldJ * newJ <= level**2, 'exact mixed cut charge')
    return dict(until=end - 1, path=path)


def run(spec):
    n, p, start, end = spec['n'], spec['p'], spec['start'], spec['end']
    if p == 3:
        hs, D = lit.complete_history(n)
        actual_exit = next(z['t'] for z in hs if z['x'] < n)
        lit.need(end <= actual_exit, 'test before actual descent')
        cuts = [
            t for t in range(start, end) if D[t] == 3 * lit.order(hs[t]['x'] + 1, 2)
        ]
    else:
        hs = lit.history(n, end + 7, p)
        lit.need(
            all(hs[t]['x'] == hs[t + 7]['x'] for t in range(end + 1)),
            'actual native-five control cycle',
        )
        actual_exit = None
        cuts = [
            t
            for t in range(start, end)
            if max(3 * lit.order(3 * hs[t + h]['x'] + 1, 2) - 2 * h for h in range(7))
            == 3 * lit.order(3 * hs[t]['x'] + 1, 2)
        ]
    lit.need(start in cuts, 'initial full-pd cut')
    descs = spec['descs']
    vertices = sorted({(d[0], d[1]) for d in descs} | {(d[2], d[3]) for d in descs})
    clear = {v: lit.partial_rows(lit.original(n, v[0], p), v[1], p) for v in vertices}
    rays = {}
    occurrences = 0
    for vi, vj in itertools.combinations(vertices, 2):
        if vi[0] == vj[0]:
            continue
        for q in (clear[vi].keys() & clear[vj].keys()) - {0}:
            occurrences += 1
            r = lit.pair(clear[vi][q], clear[vj][q], hs[start])
            if r is not None:
                rays.setdefault(r['ray'], (vi[0], vi[1], vj[0], vj[1], q))
    rr = [canonical(n, p, d, hs[start]) for d in descs[:2]]
    R0 = F(rr[0]['price'] * rr[1]['price']) / (rr[0]['Q'] * rr[1]['Q'])
    B0 = R0**2 / hs[start]['x']
    curves = {}
    for ray, desc in rays.items():
        r = canonical(n, p, desc, hs[start])
        A, B = ray
        seq = []
        for t in range(start, end):
            a, b = 2**t * A, p ** hs[t]['s'] * B - A * hs[t]['C']
            g = math.gcd(a, b)
            a, b = a // g, b // g
            N = F(max(a, abs(b))) / r['Q']
            seq.append(dict(t=t, local=(a, b), N=N, J=N**4 / (B0 * hs[t]['x'])))
        curves[ray] = dict(desc=desc, initial=r, trace=seq)

    # Independent exact reachable-set decision: at a permitted switch cut,
    # one surviving stored ray gives access to every currently affordable ray.
    # No new ray can repair an empty incoming set at the same cut.
    def reach(level):
        reachable = {r for r, z in curves.items() if z['trace'][0]['J'] <= level}
        if not reachable:
            return start - 1
        for t in range(start + 1, end):
            affordable = {
                r for r, z in curves.items() if z['trace'][t - start]['J'] <= level
            }
            reachable &= affordable
            if not reachable:
                return t - 1
            if t in cuts:
                reachable = affordable
        return end - 1

    costs = sorted({z['J'] for r in curves.values() for z in r['trace']})
    lo, hi = 0, len(costs) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if reach(costs[mid]) == end - 1:
            hi = mid
        else:
            lo = mid + 1
    optimum = costs[lo]
    lit.need(
        reach(optimum) == end - 1 and (not lo or reach(costs[lo - 1]) < end - 1),
        'exact least lifetime-cover budget in the declared domain',
    )
    pointwise = max(
        min(z['trace'][t - start]['J'] for z in curves.values())
        for t in range(start, end)
    )
    cutwise = max(
        min(z['trace'][t - start]['J'] for z in curves.values()) for t in cuts
    )
    budget = dict(
        optimal_ratio=optimum,
        pointwise_ratio=pointwise,
        cutwise_ratio=cutwise,
        overlap_penalty=optimum / pointwise,
        reach_at_pointwise=reach(pointwise),
        reach_at_cutwise=reach(cutwise),
        levels=len(costs),
    )
    mixed = {}
    for label, lev in [
        ('baseline', F(1)),
        ('pointwise', pointwise),
        ('cutwise', cutwise),
    ]:
        res = mixed_reach(curves, cuts, start, end, lev)
        entries = []
        previous = None
        for st in res['path']:
            if st['ray'] == previous:
                continue
            t, ray = st['t'], st['ray']
            item = dict(
                t=t,
                descriptor=curves[ray]['desc'],
                new=canonical(n, p, curves[ray]['desc'], hs[t]),
            )
            if previous is not None:
                old = canonical(n, p, curves[previous]['desc'], hs[t])
                R = F(old['price'] * item['new']['price']) / (
                    old['Q'] * item['new']['Q']
                )
                item.update(
                    old=old,
                    R=R,
                    J=R**2 / (B0 * hs[t]['x']),
                    old_storage_J=curves[previous]['trace'][t - start]['J'],
                    new_storage_J=curves[ray]['trace'][t - start]['J'],
                )
                lit.need(item['J'] <= lev, 'source-pulled mixed switch price')
            entries.append(item)
            previous = ray
        mixed[label] = dict(until=res['until'], level=lev, entries=entries)
    # At a switching cut, choose the affordable original whose uninterrupted
    # affordable interval reaches farthest.  This is optimal for this finite
    # interval-cover problem, since all affordable intervals contain that cut.
    trace = []
    active = None
    covered_until = start - 1
    switches = []
    failure = None
    last_switch = None
    for t in range(start, end):
        live = [ray for ray, z in curves.items() if z['trace'][t - start]['J'] <= 1]
        if active is not None and curves[active]['trace'][t - start]['J'] > 1:
            failure = dict(
                t=t,
                reason='stored original leaves budget before an affordable switch',
                still_some_affordable=bool(live),
                active=active,
                active_J=curves[active]['trace'][t - start]['J'],
            )
            break
        if t in cuts:
            if not live:
                failure = dict(
                    t=t, reason='no original meets the normalized storage budget'
                )
                break

            def lifetime(ray):
                a = curves[ray]['trace']
                return next((u for u in range(t, end) if a[u - start]['J'] > 1), end)

            chosen = max(
                live,
                key=lambda ray: (lifetime(ray), -curves[ray]['trace'][t - start]['J']),
            )
            if active != chosen:
                sw = dict(
                    t=t,
                    old=active,
                    new_ray=chosen,
                    new_descriptor=curves[chosen]['desc'],
                    new=canonical(n, p, curves[chosen]['desc'], hs[t]),
                    affordable_until=lifetime(chosen) - 1,
                )
                if active is not None:
                    ro = canonical(n, p, curves[active]['desc'], hs[t])
                    rn = sw['new']
                    lit.need(
                        ro['ray'] != rn['ray'], 'new primitive original at every switch'
                    )
                    R = F(ro['price'] * rn['price']) / (ro['Q'] * rn['Q'])
                    sw.update(old_row=ro, R=R, switch_J=R**2 / (B0 * hs[t]['x']))
                    lit.need(sw['switch_J'] <= 1, 'complete common-cut switch cost')
                switches.append(sw)
                last_switch = t
            active = chosen
        lit.need(active is not None, 'one initially affordable source')
        z = curves[active]['trace'][t - start]
        lit.need(z['J'] <= 1, 'all intermediate storage charges')
        trace.append(dict(**z, ray=active, last_switch=last_switch))
        covered_until = t
    lit.need(
        covered_until == reach(F(1)),
        'farthest-expiry cover equals independent reachable-set decision',
    )
    return dict(
        **spec,
        vertices=vertices,
        occurrences=occurrences,
        distinct=len(rays),
        R0=R0,
        B0=B0,
        cuts=cuts,
        actual_exit=actual_exit,
        budget=budget,
        mixed=mixed,
        covered_until=covered_until,
        failure=failure,
        switches=switches,
        trace=trace,
    )
