"""Exact unrestricted-price reserve renewal on the retained endpoint universe.

The fresh and spent choices separate: their different 2/p valuation roles
guarantee independence. Thus minimizing their final product needs two one-row
minima, not a quadratic pair scan. There is no initial price or quality cutoff.
All positive conductors, all donors, all future endpoints in this declared
pre-floor universe, both full contents and every original quality are paid.
"""

from __future__ import annotations
import itertools
import json
import sys
from fractions import Fraction as F
from math import gcd

from support import lit, output_path
from pc_coupled import v, move


def run(
    n,
    Ts,
    p=3,
    all_endpoints=False,
    continue_after_ternary=False,
    deadline_handoff=False,
    opposite_roles=False,
    endpoint_ceiling=None,
):
    if p == 3:
        hs, D = lit.complete_history(n)
        end = next(z['t'] for z in hs if z['x'] < n)
        anchors = [
            t for t in range(n.bit_length(), end) if D[t] == 3 * v(hs[t]['x'] + 1, 2)
        ]
    else:
        hs = lit.history(n, 35, p)
        end = 28
        lit.need(
            n == 13 and all(hs[i]['x'] == hs[i + 7]['x'] for i in range(28)),
            'native control cycle',
        )
        anchors = [
            t
            for t in range(n.bit_length(), end)
            if max(3 * v((p - 2) * hs[t + h]['x'] + 1, 2) - 2 * h for h in range(7))
            == 3 * v((p - 2) * hs[t]['x'] + 1, 2)
        ]
    lit.need(
        all(t in anchors for t in Ts), 'full pd cuts in the original endpoint universe'
    )
    if endpoint_ceiling is not None:
        anchors = [t for t in anchors if t <= endpoint_ceiling]
    endpoint_end = (
        min(end, endpoint_ceiling + 1) if endpoint_ceiling is not None else end
    )
    endpoints = list(range(n.bit_length(), endpoint_end)) if all_endpoints else anchors
    windows = {
        (t, u): dict(
            h=u - t,
            o=hs[u]['s'] - hs[t]['s'],
            C=(hs[u]['C'] - p ** (hs[u]['s'] - hs[t]['s']) * hs[t]['C']) // 2**t,
            fresh=None,
            spent=None,
            fresh_count=0,
            spent_count=0,
            fresh_pool={},
            spent_pool={},
            role_pool={},
            cycle_one=None,
            cycle_rows={},
        )
        for t in Ts
        for u in anchors
        if u > t
    }
    cache = {}
    for t in endpoints:
        zz = lit.original(n, t, p)
        cache[t] = [
            rs for off in range(1, t + 1) if (rs := lit.partial_rows(zz, off, p))
        ]
    baseline = {t: [] for t in Ts}
    seen = set()
    count = zero = 0
    for i, j in itertools.combinations(endpoints, 2):
        if hs[i]['s'] == hs[j]['s']:
            continue
        for ii, jj in itertools.product(cache[i], cache[j]):
            for q in (ii.keys() & jj.keys()) - {0}:
                count += 1
                x, y = ii[q], jj[q]
                rr = lit.pair(x, y, hs[j])
                if rr is None:
                    zero += 1
                    continue
                if rr['ray'] in seen:
                    continue
                seen.add(rr['ray'])
                A, B = rr['ray']
                Q = rr['Q']
                desc = (i, x['offset'], j, y['offset'], q)
                for t in Ts:
                    aa, bb = 2**t * A, p ** hs[t]['s'] * B - A * hs[t]['C']
                    gg = gcd(aa, bb)
                    a, b = aa // gg, bb // gg
                    N = F(max(a, abs(b))) / Q
                    rec = dict(
                        source_tuple=desc,
                        ray=rr['ray'],
                        local=(a, b),
                        Q=Q,
                        cost=N,
                        original_content=rr['G'],
                        local_content=gg,
                        W=[2 ** w['N'] * 2 ** w['k'] * w['p'] for w in (x, y)],
                    )
                    baseline[t].append(rec)
                    baseline[t].sort(key=lambda r: (r['cost'], r['ray']))
                    del baseline[t][2:]
                    beta = v(a * hs[t]['x'] + b, 2)
                    zeta = v(a, p)
                    fresh = zeta > 0 and beta > 0
                    spent = zeta == 0 and beta == 0
                    if not deadline_handoff and not fresh and not spent:
                        continue
                    for (t0, u), w in windows.items():
                        if t0 != t:
                            continue
                        if deadline_handoff:
                            fresh_here = beta > w['h']
                        else:
                            fresh_here = fresh
                            if fresh and (
                                beta < w['h']
                                or (not continue_after_ternary and zeta < w['o'])
                            ):
                                continue
                        ca, cb = 2 ** w['h'] * a, p ** w['o'] * b - w['C'] * a
                        den = (
                            2 ** min(beta, w['h']) * p ** min(w['o'], zeta)
                            if deadline_handoff
                            else (2 ** w['h'] * p ** min(w['o'], zeta) if fresh else 1)
                        )
                        lit.need(gcd(ca, cb) == den, 'exact opposite-window contents')
                        local = (ca // den, cb // den)
                        cost = F(max(local[0], abs(local[1]))) / Q
                        role = 'fresh' if fresh_here else 'spent'
                        w[role + '_count'] += 1
                        item = dict(
                            **rec,
                            beta=beta,
                            zeta=zeta,
                            final_local=local,
                            final_cost=cost,
                        )
                        if opposite_roles:
                            key = (
                                v(local[0] * hs[u]['x'] + local[1], 2),
                                v(local[0] * hs[u]['x'] + local[1], p),
                            )
                            pool = w['role_pool']
                            if key not in pool or cost < pool[key]['final_cost']:
                                pool[key] = item
                            if local == (1, -1):
                                w['cycle_one'] = item
                            if local[0] == 1 and local[1] in (-1, -2, 1, 5, 7, 10):
                                w['cycle_rows'][local[1]] = item
                            continue
                        if deadline_handoff:
                            alpha = v(local[0] * hs[u]['x'] + local[1], p)
                            pool = w[role + '_pool']
                            if alpha not in pool or cost < pool[alpha]['final_cost']:
                                pool[alpha] = item
                        elif w[role] is None or cost < w[role]['final_cost']:
                            w[role] = item
    results = []
    for (t, u), w in windows.items():
        if opposite_roles:
            best = None
            for (bf, af), f in w['role_pool'].items():
                for (bs, ass), s in w['role_pool'].items():
                    if bf <= bs or ass <= af:
                        continue
                    product = f['final_cost'] * s['final_cost']
                    if best is None or product < best[0]:
                        best = (product, f, s)
            if best is not None:
                w['fresh'], w['spent'] = best[1:]
            one = w['cycle_one']
            cycle_best = None
            if one is not None:
                bz = v(hs[u]['x'] - 1, 2)
                az = v(hs[u]['x'] - 1, p)
                for (bs, ass), s in w['role_pool'].items():
                    if bs >= bz or ass <= az:
                        continue
                    product = one['final_cost'] * s['final_cost']
                    if cycle_best is None or product < cycle_best['product']:
                        cycle_best = dict(product=product, other=s)
            w['cycle_one_pair'] = cycle_best
            cycles = {}
            for b, cyc in w['cycle_rows'].items():
                bz = v(hs[u]['x'] + b, 2)
                az = v(hs[u]['x'] + b, p)
                best = None
                for (bs, ass), s in w['role_pool'].items():
                    if bs >= bz or ass <= az:
                        continue
                    product = cyc['final_cost'] * s['final_cost']
                    if best is None or product < best['product']:
                        best = dict(product=product, fresh=cyc, other=s)
                if best is not None:
                    cycles[b] = best
            w['cycle_pairs'] = cycles
        del w['cycle_rows']
        if deadline_handoff and not opposite_roles:
            best = None
            for af, f in w['fresh_pool'].items():
                for ass, s in w['spent_pool'].items():
                    if ass <= af:
                        continue
                    product = f['final_cost'] * s['final_cost']
                    if best is None or product < best[0]:
                        best = (product, f, s)
            if best is not None:
                w['fresh'], w['spent'] = best[1:]
        del w['fresh_pool'], w['spent_pool'], w['role_pool']
        if w['fresh'] is None or w['spent'] is None:
            continue
        f, s = w['fresh'], w['spent']
        F0 = baseline[t][0]['cost'] * baseline[t][1]['cost']
        R0 = f['cost'] * s['cost']
        R1 = f['final_cost'] * s['final_cost']
        credit = max(F(1), F(hs[u]['x'], hs[t]['x']))
        r, q = f['local'], s['local']
        peak = R0
        for t1 in range(t, u):
            odd = hs[t1]['x'] % 2
            r, q = move(r, odd, p), move(q, odd, p)
            peak = max(
                peak, F(max(r[0], abs(r[1])) * max(q[0], abs(q[1]))) / (f['Q'] * s['Q'])
            )
        results.append(
            dict(
                t=t,
                u=u,
                X=hs[t]['x'],
                Y=hs[u]['x'],
                **w,
                baseline=baseline[t],
                baseline_R=F0,
                initial_R=R0,
                final_R=R1,
                peak_R=peak,
                acquisition_factor=R0 / F0,
                transport_factor=R1 / R0,
                state_credit=credit,
                paid_factor=R1 / (F0 * credit),
            )
        )
    return dict(
        n=n,
        p=p,
        Ts=Ts,
        anchors=anchors,
        endpoints=endpoints,
        continue_after_ternary=continue_after_ternary,
        deadline_handoff=deadline_handoff,
        opposite_roles=opposite_roles,
        rows=count,
        distinct=len(seen),
        zero=zero,
        windows=results,
    )


if __name__ == '__main__':
    out = []
    opposite_roles = '--opposite-roles' in sys.argv
    deadline_handoff = '--deadline-handoff' in sys.argv or opposite_roles
    all_endpoints = '--all-endpoints' in sys.argv or deadline_handoff
    for n, Ts, p in [
        (4194303, [22, 40, 45], 3),
        (129999294555010143092735, [77, 83], 3),
        (13, [7, 14], 5),
    ]:
        z = run(
            n,
            Ts,
            p,
            all_endpoints=all_endpoints,
            continue_after_ternary=all_endpoints,
            deadline_handoff=deadline_handoff,
            opposite_roles=opposite_roles,
        )
        out.append(z)
        summary = []
        for t in Ts:
            ws = [w for w in z['windows'] if w['t'] == t]
            if ws:
                w = min(ws, key=lambda w: w['paid_factor'])
                summary.append(
                    {
                        k: w[k]
                        for k in (
                            't',
                            'u',
                            'initial_R',
                            'final_R',
                            'peak_R',
                            'baseline_R',
                            'paid_factor',
                            'acquisition_factor',
                            'transport_factor',
                        )
                    }
                    | {
                        'rows': [w['fresh']['local'], w['spent']['local']],
                        'final_rows': [
                            w['fresh']['final_local'],
                            w['spent']['final_local'],
                        ],
                        'source_tuples': [
                            w['fresh']['source_tuple'],
                            w['spent']['source_tuple'],
                        ],
                    }
                )
        print(
            json.dumps(
                dict(
                    n=n, p=p, rows=z['rows'], distinct=z['distinct'], best_paid=summary
                ),
                default=str,
            ),
            flush=True,
        )
    name = (
        'opposite_roles.json'
        if opposite_roles
        else 'deadline_handoff.json'
        if deadline_handoff
        else ('reserve_all_endpoints.json' if all_endpoints else 'reserve_bank.json')
    )
    output_path(name).write_text(json.dumps(out, default=str, indent=2) + '\n')
