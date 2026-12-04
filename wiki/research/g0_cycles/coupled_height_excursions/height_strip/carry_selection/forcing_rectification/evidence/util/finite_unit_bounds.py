"""Ordinary unit finite-path counterexamples and a bounded seam census."""

from fractions import Fraction as F
from pathlib import Path
import json

from util.arithmetic import require, rho, valuation
from util.finite_correction import finite_columns

ASSETS = Path(__file__).resolve().parents[1] / 'assets'

from collections import defaultdict


def odd_step(n):
    z = 3 * n + 1
    e = valuation(z)
    return (z >> e, e)


def unit_defect_family():
    results = []
    for k in (0, 1, 2, 10, 100, 10000, 10**8):
        P = [7 + 48 * k, 11 + 72 * k, 17 + 108 * k]
        Q = [17 + 384 * k, 26 + 576 * k, 40 + 864 * k]
        B = [8 + 144 * k, 5 + 168 * k, 19 + 324 * k]
        for path in (P, Q):
            require(
                all((z >> valuation(z) > 1 and z % 3 for z in path)),
                'all((z >> valuation(z) > 1 and z % 3 for z in path))',
            )
            for i in range(2):
                require(
                    3 * path[i] + (path[i] & -path[i]) == 2 * path[i + 1],
                    '3 * path[i] + (path[i] & -path[i]) == 2 * path[i + 1]',
                )
                finite_columns(path[i], 2 * path[i + 1], valuation(path[i]), 1)
        require(
            [valuation(z) for z in P] == [0, 0, 0],
            '[valuation(z) for z in P] == [0, 0, 0]',
        )
        require(
            [valuation(z) for z in Q] == [0, 1, 3],
            '[valuation(z) for z in Q] == [0, 1, 3]',
        )
        require(
            [valuation(z) for z in B] == [3, 0, 0],
            '[valuation(z) for z in B] == [3, 0, 0]',
        )
        require(
            B == [(P[0] + Q[0]) // 3, (Q[1] - P[1]) // 3, (P[2] + Q[2]) // 3],
            'B == [(P[0] + Q[0]) // 3, (Q[1] - P[1]) // 3, (P[2] + Q[2]) // 3]',
        )
        f = [2 * B[i + 1] - 3 * B[i] for i in range(2)]
        require(f == [-14 - 96 * k, 23 + 144 * k], 'f == [-14 - 96 * k, 23 + 144 * k]')
        results.append(dict(k=k, P=P, Q=Q, B=B, forcing=f))
    return results


def trace(start, t):
    xs = [start]
    es = []
    for _ in range(t):
        end, e = odd_step(xs[-1])
        xs.append(end)
        es.append(e)
    return (xs, es)


def check_match(x, xt, y, yt, t, a, H):
    L = 1 << H
    require(x + L * y == L * xt + yt, 'x + L * y == L * xt + yt')
    xs, u = trace(x, t)
    ys, v = trace(y, t)
    require(
        min(xs + ys) > 1 and sum(u) == a + H and (sum(v) == a - H),
        'min(xs + ys) > 1 and sum(u) == a + H and (sum(v) == a - H)',
    )
    require(xs[-1] == xt and ys[-1] == yt, 'xs[-1] == xt and ys[-1] == yt')
    h = H
    P = []
    Q = []
    alpha = []
    for i in range(t + 1):
        P.append(xs[i] << max(-h, 0))
        Q.append(ys[i] << max(h, 0))
        if i < t:
            al = min(max(-h, 0) + u[i], max(h, 0) + v[i])
            alpha.append(al)
            h += v[i] - u[i]
    require(h == -H and sum(alpha) == a, 'h == -H and sum(alpha) == a')
    for i in range(t):
        for path in (P, Q):
            finite_columns(path[i], path[i + 1] << alpha[i], valuation(path[i]), 1)
    c = 3**t
    D = (1 << a) - c
    M = (1 << a) + c
    g = L * rho(v) - rho(u)
    k = x - L * xt
    delta = x - yt
    require(
        delta == L * (xt - y) and delta % (2 * L) == 0,
        'delta == L * (xt - y) and delta % (2 * L) == 0',
    )
    require(M * k - g == D * delta, 'M * k - g == D * delta')
    require(
        (x - L * y) * (L * xt - yt) == delta * delta - k * k,
        '(x - L * y) * (L * xt - yt) == delta * delta - k * k',
    )
    merge = next((i for i in range(t + 1) if xs[i] == ys[i]), None)
    return dict(
        t=t,
        a=a,
        H=H,
        x=xs,
        y=ys,
        u=u,
        v=v,
        P=P,
        Q=Q,
        alpha=alpha,
        endpoints=[x, L * y, L * xt, yt],
        k=k,
        delta=delta,
        g=g,
        reversal=abs(delta) < abs(k),
        exchange=delta == 0,
        first_merge=merge,
    )


def seam_search(bound, max_t):
    states = {n: (n, 0) for n in range(3, bound + 1, 2)}
    cells = []
    witnesses = []
    matches = merged = 0
    high_entries = low_queries = 0
    max_quotient = F(0)
    max_quotient_witness = None
    all_positive = []
    for t in range(1, max_t + 1):
        new = {}
        for n, (end, E) in states.items():
            end, e = odd_step(end)
            if end > 1:
                new[n] = (end, E + e)
        states = new
        if t % 2 == 0:
            continue
        aa = [
            a for a in range(t + 1, 2 * t) if 1 << a > 3**t and (1 << a) * 3**t <= 10**t
        ]
        table = defaultdict(list)
        for n, (end, E) in states.items():
            for a in aa:
                H = E - a
                if 1 <= H <= a - t:
                    table[a, H, n - (end << H)].append((n, end))
                    high_entries += 1
        found = merge_found = 0
        for n, (end, E) in states.items():
            for a in aa:
                H = a - E
                if 1 <= H <= a - t:
                    low_queries += 1
                    for x, xt in table.get((a, H, end - (n << H)), ()):
                        rec = check_match(x, xt, n, end, t, a, H)
                        found += 1
                        all_positive.append(
                            dict(
                                t=t,
                                a=a,
                                H=H,
                                x=x,
                                y=n,
                                xt=xt,
                                yt=end,
                                k=rec['k'],
                                delta=rec['delta'],
                                merge=rec['first_merge'],
                            )
                        )
                        quotient = F(abs(rec['k']), 1 << H + 1)
                        if quotient > max_quotient:
                            max_quotient = quotient
                            max_quotient_witness = rec
                        if rec['first_merge'] is not None:
                            merge_found += 1
                        if rec['reversal']:
                            return dict(
                                bound=bound,
                                max_t=max_t,
                                complete_through_t=t - 2,
                                status='counterexample',
                                counterexample=rec,
                                cells=cells,
                                matches=matches + found,
                                high_entries=high_entries,
                                low_queries=low_queries,
                            )
                        if len(witnesses) < 12 or rec['first_merge'] is not None:
                            if len(witnesses) < 100:
                                witnesses.append(rec)
        matches += found
        merged += merge_found
        cells.append(
            dict(t=t, a=aa, paths=len(states), matches=found, merged=merge_found)
        )
    return dict(
        bound=bound,
        max_t=max_t,
        status='no reversal in declared finite domain',
        cells=cells,
        matches=matches,
        merged=merged,
        witnesses=witnesses,
        all_positive=all_positive,
        max_k_over_2L=str(max_quotient),
        max_quotient_witness=max_quotient_witness,
        high_entries=high_entries,
        low_queries=low_queries,
    )


def check_finite_unit_bounds():
    expected = json.loads((ASSETS / 'quotient_bounds.json').read_text())
    unit_defect_family()
    narrow = check_match(457, 233, 167, 325, 17, 27, 1)
    require(
        narrow['k'] == -9 and narrow['delta'] == 132 and not narrow['reversal'],
        'narrow-quotient bound fails on ordinary unit paths',
    )
    require(
        all(z % 3 for z in narrow['x'] + narrow['y']),
        'narrow witness odd cores are units modulo three',
    )
    rec = seam_search(expected['seams']['bound'], expected['seams']['max_t'])
    require(
        rec['status'] == 'no reversal in declared finite domain',
        'bounded seam non-reversal check',
    )
    summary = {key: rec[key] for key in expected['seams'] if key != 'coprime_matches'}
    summary['coprime_matches'] = sum(
        r['x'] % 3 != 0 and r['y'] % 3 != 0 for r in rec['all_positive']
    )
    require(
        summary == expected['seams'], 'finite seam census including coalesced paths'
    )
