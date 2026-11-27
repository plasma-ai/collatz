"""Direct integer-fixture replay of the literal reserve-window attempt.

Reads no search result/cache. Retained L11328 supplies actual prefixes and
partial clearings; every W, original content, local content and quality is
recomputed. This is author evidence for finite windows and explicit failures.
"""

from __future__ import annotations
import json
from fractions import Fraction as F
from math import gcd

from support import lit, output_path
from pc_coupled import move, original_pair, v


CASES = [
    (4194303, 3, 22, 26, (28, 28, 32, 23, 1), (26, 21, 33, 21, 4), F(48, 133)),
    (4194303, 3, 45, 46, (47, 16, 48, 18, 1), (47, 33, 48, 28, 2), F(2, 3)),
    (4194303, 3, 45, 46, (47, 16, 48, 18, 1), (46, 27, 48, 16, 2), F(25, 24)),
    (
        129999294555010143092735,
        3,
        77,
        81,
        (83, 81, 87, 74, 1),
        (77, 77, 81, 76, 4),
        F(16, 35),
    ),
    (
        129999294555010143092735,
        3,
        77,
        78,
        (83, 81, 84, 81, 4),
        (81, 76, 83, 77, 2),
        F(1),
    ),
    (13, 5, 7, 9, (15, 5, 16, 6, 2), (9, 9, 14, 4, 2), F(4, 25)),
]


def canonical(n, p, desc, z):
    i, bi, j, bj, q = desc
    x = lit.partial_rows(lit.original(n, i, p), bi, p)[q]
    y = lit.partial_rows(lit.original(n, j, p), bj, p)[q]
    r = lit.pair(x, y, z)
    lit.need(r is not None, 'literal nonzero original')
    return dict(tuple=desc, W=[2 ** w['N'] * 2 ** w['k'] * w['p'] for w in (x, y)], **r)


def run(spec):
    n, p, t, u, fd, sd, expected = spec
    hs = lit.history(n, max(u, fd[2], sd[2]) + 10, p)
    if p == 3:
        _, D = lit.complete_history(n)
        lit.need(
            all(D[w] == 3 * v(hs[w]['x'] + 1, 2) for w in (t, u)),
            'full future pd at both cuts',
        )
    else:
        lit.need(
            all(hs[w]['x'] == hs[w + 7]['x'] for w in range(u + 1)),
            'actual native-five cycle',
        )
        for w in (t, u):
            depth = max(
                3 * v((p - 2) * hs[w + h]['x'] + 1, 2) - 2 * h for h in range(7)
            )
            lit.need(depth == 3 * v((p - 2) * hs[w]['x'] + 1, 2), 'native five full pd')
    lit.need(
        all(z['x'] >= n for z in hs[: max(u, fd[2], sd[2]) + 1]),
        'whole unchanged source floor',
    )
    fresh = canonical(n, p, fd, hs[t])
    spent = canonical(n, p, sd, hs[t])
    r, s = fresh['local'], spent['local']
    X = hs[t]['x']
    beta = v(r[0] * X + r[1], 2)
    q = v(r[0], p)
    lit.need(
        beta >= u - t and q >= hs[u]['s'] - hs[t]['s'],
        'both actual reserves cover the window',
    )
    lit.need(s[0] % p and v(s[0] * X + s[1], 2) == 0, 'spent row pays the full raw map')
    lit.need(fd[0] > t, 'unconsumed leading native reserve uses a future left endpoint')
    initial = original_pair(n, (t, X, hs[t]['s'], hs[t]['C']), r, s, p)
    R0 = initial['R']
    peak = R0
    trace = []
    for j in range(t, u):
        odd = hs[j]['x'] % 2
        gf = gcd(2 * r[0], p**odd * r[1] - odd * r[0])
        gs = gcd(2 * s[0], p**odd * s[1] - odd * s[0])
        lit.need(gf == 2 * p**odd and gs == 1, 'both complete contents')
        nr, ns = move(r, odd, p), move(s, odd, p)
        if odd:
            lit.need(
                2 * p * max(nr[0], abs(nr[1])) <= (p + 1) * max(r[0], abs(r[1])),
                'fresh complete local norm contracts',
            )
        else:
            lit.need(
                max(nr[0], abs(nr[1])) <= max(r[0], abs(r[1])),
                'fresh even norm does not grow',
            )
        r, s = nr, ns
        z = hs[j + 1]
        now = original_pair(n, (j + 1, z['x'], z['s'], z['C']), r, s, p)
        lit.need(
            now['Q'] == initial['Q'] and now['rays'] == initial['rays'],
            'qualities and originals fixed',
        )
        lit.need(
            now['tuple'] == initial['tuple']
            and now['determinant'] == initial['determinant']
            and now['g'] == initial['g'],
            'entire cross-products preserved',
        )
        peak = max(peak, now['R'])
        trace.append(dict(t=j + 1, rows=[r, s], R=now['R']))
    actual = now['R'] / R0
    lit.need(actual == expected, 'exact fully paid window ratio')
    return dict(
        n=n,
        p=p,
        t=t,
        u=u,
        fresh=fresh,
        spent=spent,
        beta=beta,
        q=q,
        trace=trace,
        initial_R=R0,
        final_R=now['R'],
        peak_R=peak,
        initial_M=initial['M'],
        final_M=now['M'],
        actual_factor=actual,
        leading_factor=F(2 ** (u - t), p ** (hs[u]['s'] - hs[t]['s'])),
        state_normalized_factor=actual * F(hs[t]['x'], hs[u]['x']),
    )


if __name__ == '__main__':
    out = [run(spec) for spec in CASES]
    output_path('reserve_replay.json').write_text(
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
                        'beta',
                        'q',
                        'initial_R',
                        'final_R',
                        'peak_R',
                        'actual_factor',
                        'leading_factor',
                        'state_normalized_factor',
                    )
                }
                for z in out
            ],
            default=str,
        ),
        flush=True,
    )
