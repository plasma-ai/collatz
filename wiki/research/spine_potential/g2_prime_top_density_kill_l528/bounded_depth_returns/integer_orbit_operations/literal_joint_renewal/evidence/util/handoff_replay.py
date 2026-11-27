"""Exact deadline-handoff fixtures, reconstructed without a search cache.

The comparison pair is supplied explicitly. The complete finite bank search,
not this replay, certifies that it minimizes the starting-cut product.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd
from support import output_path

from reserve_replay import canonical, lit
from pc_coupled import move, original_pair, v


SMALL_F = (46, 20, 48, 22, 1)
SMALL_S = (39, 19, 47, 25, 2)
SMALL_BASE = ((26, 22, 27, 22, 19), (27, 26, 36, 20, 1))
LARGE = 129999294555010143092735
LARGE_F = (95, 83, 99, 71, 1)
LARGE_S = (83, 81, 93, 86, 1)
LARGE_BASE = ((97, 76, 99, 91, 9), (88, 81, 95, 75, 2))
CASES = [
    (4194303, 3, 22, 25, SMALL_BASE[1], SMALL_BASE[0], SMALL_BASE, F(1)),
    (
        4194303,
        3,
        40,
        46,
        SMALL_F,
        SMALL_S,
        SMALL_BASE,
        F(65246885388945070825, 108115864458821113856),
    ),
    (4194303, 3, 45, 46, SMALL_F, SMALL_S, (SMALL_S, SMALL_F), F(25611272, 15778373)),
    (
        LARGE,
        3,
        77,
        92,
        LARGE_F,
        LARGE_S,
        LARGE_BASE,
        F(
            489679382895990523692089643019776631347374426919566049280,
            27679312181152057218396091230020513787813897607038548839281,
        ),
    ),
    (
        LARGE,
        3,
        83,
        92,
        LARGE_F,
        LARGE_S,
        LARGE_BASE,
        F(
            489679382895990523692089643019776631347374426919566049280,
            123698249482662188976922542266758449722456204817698997891781,
        ),
    ),
    (
        13,
        5,
        7,
        8,
        (10, 4, 15, 4, 2),
        (7, 7, 9, 9, 2),
        ((7, 7, 9, 9, 2), (6, 6, 8, 5, 1)),
        F(15743, 49104),
    ),
    (
        4194303,
        3,
        40,
        45,
        SMALL_F,
        SMALL_S,
        SMALL_BASE,
        F(214382623420819518425, 864926915670568910848),
    ),
    (
        LARGE,
        3,
        77,
        96,
        LARGE_F,
        (87, 81, 99, 75, 5),
        LARGE_BASE,
        F(
            1680529848039823948986587738011074924176895742742989109617,
            221434497449216457747168729840164110302511180856308390714248,
        ),
    ),
    (
        LARGE,
        3,
        83,
        96,
        LARGE_F,
        (87, 81, 99, 75, 5),
        LARGE_BASE,
        F(
            1680529848039823948986587738011074924176895742742989109617,
            989585995861297511815380338134067597779649638541591983134248,
        ),
    ),
    (
        13,
        5,
        7,
        8,
        (10, 4, 15, 4, 2),
        (6, 6, 8, 5, 1),
        ((7, 7, 9, 9, 2), (6, 6, 8, 5, 1)),
        F(2249, 12672),
    ),
    (
        13,
        5,
        14,
        15,
        (16, 5, 17, 5, 1),
        (10, 8, 16, 5, 1),
        ((10, 4, 15, 4, 2), (10, 8, 16, 5, 1)),
        F(360997, 1461504),
    ),
]


def run(spec):
    n, p, t, u, fd, sd, base_desc, expected = spec
    end = max(u, fd[2], sd[2], *(r[2] for r in base_desc))
    hs = lit.history(n, end + 8, p)
    if p == 3:
        _, D = lit.complete_history(n)
        lit.need(
            all(D[w] == 3 * v(hs[w]['x'] + 1, 2) for w in (t, u)),
            'actual entire-future full pd',
        )
    else:
        lit.need(
            all(hs[w]['x'] == hs[w + 7]['x'] for w in range(end + 1)),
            'native-five cycle, no hypothetical divergence',
        )
        lit.need(
            all(
                max(3 * v(3 * hs[w + h]['x'] + 1, 2) - 2 * h for h in range(7))
                == 3 * v(3 * hs[w]['x'] + 1, 2)
                for w in (t, u)
            ),
            'native-five full pd',
        )
    lit.need(all(z['x'] >= n for z in hs[: end + 1]), 'one unchanged original floor')
    fresh = canonical(n, p, fd, hs[t])
    spent = canonical(n, p, sd, hs[t])
    baseline = [canonical(n, p, desc, hs[t]) for desc in base_desc]
    baseline_R = F(baseline[0]['price'] * baseline[1]['price']) / (
        baseline[0]['Q'] * baseline[1]['Q']
    )
    r, s = fresh['local'], spent['local']
    beta = [v(a * hs[t]['x'] + b, 2) for a, b in (r, s)]
    zeta = [v(a, p) for a, b in (r, s)]
    z = hs[t]
    initial = original_pair(n, (t, z['x'], z['s'], z['C']), r, s, p)
    peak = initial['R']
    trace = []
    peak_with_state_credit = initial['R'] / baseline_R
    for j in range(t, u + 1):
        if j > t:
            odd = hs[j - 1]['x'] % 2
            r, s = move(r, odd, p), move(s, odd, p)
        z = hs[j]
        h = j - t
        o = z['s'] - hs[t]['s']
        C = (z['C'] - p**o * hs[t]['C']) // 2**t
        for k, (orig, desc, current) in enumerate(((fresh, fd, r), (spent, sd, s))):
            a, b = orig['local']
            ca, cb = 2**h * a, p**o * b - C * a
            g = gcd(ca, cb)
            lit.need(
                g == 2 ** min(h, beta[k]) * p ** min(o, zeta[k]),
                'complete block content',
            )
            lit.need(
                (ca // g, cb // g) == current, 'block and letter transports coincide'
            )
            again = canonical(n, p, desc, z)
            lit.need(
                again['local'] == current
                and again['Q'] == orig['Q']
                and again['G'] == orig['G']
                and again['W'] == orig['W'],
                'original clearings, complete contents and all W weights fixed',
            )
        now = original_pair(n, (j, z['x'], z['s'], z['C']), r, s, p)
        lit.need(
            now['tuple'] == initial['tuple']
            and now['Q'] == initial['Q']
            and now['rays'] == initial['rays'],
            'primitive source tuple and both originals fixed',
        )
        peak = max(peak, now['R'])
        peak_with_state_credit = max(
            peak_with_state_credit,
            now['R'] / (baseline_R * max(F(1), F(z['x'], hs[t]['x']))),
        )
        trace.append(
            dict(
                t=j,
                X=z['x'],
                rows=[r, s],
                R=now['R'],
                beta=now['beta'],
                alpha=now['alpha'],
            )
        )
    lit.need(
        now['beta'][0] > now['beta'][1] and now['alpha'][0] < now['alpha'][1],
        'opposite final native roles, including common positive binary precision',
    )
    factor = now['R'] / (baseline_R * max(F(1), F(hs[u]['x'], hs[t]['x'])))
    lit.need(factor == expected, 'exact paid endpoint factor')
    return dict(
        n=n,
        p=p,
        t=t,
        u=u,
        fresh=fresh,
        spent=spent,
        baseline=baseline,
        initial_R=initial['R'],
        final_R=now['R'],
        baseline_R=baseline_R,
        acquisition_factor=initial['R'] / baseline_R,
        paid_factor=factor,
        potential_half_squared=(now['R'] / baseline_R) ** 2 * F(hs[t]['x'], hs[u]['x']),
        peak_R=peak,
        peak_factor=peak / baseline_R,
        peak_with_state_credit=peak_with_state_credit,
        trace=trace,
    )


if __name__ == '__main__':
    out = [run(spec) for spec in CASES]
    output_path('handoff_replay.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
    print(
        json.dumps(
            [
                {
                    k: z[k]
                    for k in (
                        'n',
                        'p',
                        't',
                        'u',
                        'acquisition_factor',
                        'paid_factor',
                        'potential_half_squared',
                        'peak_factor',
                        'peak_with_state_credit',
                    )
                }
                for z in out
            ],
            default=str,
        )
    )
