"""Exact checks of the joint potential, precision deadlines, and native returns.

Every mathematical input below is a literal source/cut/donor/operator tuple.
No cached output is read. These checks do not prove cofinal acquisition.
"""

from literal import output_path

from fractions import Fraction as F
from math import gcd
import json
import literal as j


def v(x, p):
    j.need(x != 0, 'finite valuation')
    x = abs(x)
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def pow2(e):
    return F(2**e) if e >= 0 else F(1, 2 ** (-e))


def operator(z, a, b):
    j.need(a > 0 and gcd(a, b) == 1, 'primitive nonconstant local row')
    A = a * z['p'] ** z['s']
    B = a * z['C'] + b * 2 ** z['t']
    g = gcd(A, B)
    A //= g
    B //= g
    E = A * z['n'] + B
    if not E:
        return None
    nu, eta = v(E, 2), v(A, 2)
    Q = F(2**nu, A + abs(B))
    Z = a * z['x'] + b
    beta = v(Z, 2)
    alpha = v(Z, z['p'])
    core = abs(Z) // (2**beta * z['p'] ** alpha)
    j.need(beta == max(nu - eta - z['t'], 0), 'exact precision deadline')
    return dict(
        local=(a, b),
        ray=(A, B),
        E=E,
        nu=nu,
        eta=eta,
        deadline=nu - eta,
        Q=Q,
        price=max(a, abs(b)),
        beta=beta,
        alpha=alpha,
        core=core,
    )


def pair_potential(z, r, s):
    j.need(
        r is not None and s is not None and r['ray'] != s['ray'],
        'nonzero independent pair',
    )
    n = abs(z['n'])
    R = F(r['price'] * s['price']) / (r['Q'] * s['Q'])
    for row in (r, s):
        j.need(row['Q'] <= n, 'integer-source ceiling')
        j.need(
            row['price'] <= n * n * R and row['Q'] >= 1 / (n * R),
            'both potential consequences',
        )
    return R


def deadline_pair(z, ops):
    r, s = [operator(z, *a) for a in ops]
    R = pair_potential(z, r, s)
    B = max(r['price'], s['price'])
    K = max(r['core'], s['core'])
    old, fresh = sorted((r, s), key=lambda x: x['beta'])
    j.need(
        2 ** old['beta'] <= 2 * B * B, 'determinant limits simultaneous fresh precision'
    )
    j.need(
        z['x'] - B <= 2 * K * B * B * 2 ** fresh['beta'],
        'one large binary order when X grows',
    )
    j.need(pow2(z['t'] - old['deadline']) <= B, 'old leading-price expiry charge')
    j.need(pow2(old['deadline'] - z['t']) <= 2 * B * B, 'old deadline upper bound')
    if z['x'] > B + 4 * K * B**4:
        j.need(
            old['beta'] < fresh['beta'] and fresh['beta'] > 0,
            'distinct asymptotic roles',
        )
        j.need(
            z['x'] - B <= 2 * K * B * B * pow2(fresh['deadline'] - z['t']),
            'fresh deadline must be far in the future',
        )
    return dict(n=z['n'], p=z['p'], T=z['t'], X=z['x'], R=R, rows=[r, s], B=B, K=K)


def clock_pair(n, cuts, offsets, q, T, native=3):
    hs = j.history(n, max(cuts) + 50, native)
    x, y = [
        j.partial_rows(j.original(n, t, native), b, native)[q]
        for t, b in zip(cuts, offsets)
    ]
    vi, vj = v(x['X'], 2), v(y['X'], 2)
    tau = y['N'] + vj
    r = j.pair(x, y, hs[tau])
    j.need(r is not None, 'same-pair nonzero evaluation')
    a, b = r['local']
    beta = v(a * hs[tau]['x'] + b, 2)
    Di, Dj = 2 ** x['k'] * x['p'], 2 ** y['k'] * y['p']
    S = Dj * x['X'] - Di * y['X']
    expected = v(S, 2) - min(y['k'] + vi, x['k'] + vj)
    tie = x['k'] - vi == y['k'] - vj
    j.need(beta == expected and (beta > 0) == tie, 'native complete clock criterion')
    if tie:
        j.need(
            beta == v(y['p'] * (x['X'] // 2**vi) - x['p'] * (y['X'] // 2**vj), 2),
            'tied weighted odd-state precision',
        )
    now = j.pair(x, y, hs[T])
    bn = v(now['local'][0] * hs[T]['x'] + now['local'][1], 2)
    an = v(now['local'][0] * hs[T]['x'] + now['local'][1], native)
    j.need(bn <= max(tau - T, 0) + beta, 'future borrowing allowance')
    age = hs[T]['s'] - x['s'] + q
    if hs[T]['s'] >= x['s']:
        j.need(an >= age, 'remaining conductor and left odd-age are fully retained')
    return dict(
        n=n,
        cuts=cuts,
        offsets=offsets,
        q=q,
        T=T,
        tau=tau,
        p=[x['p'], y['p']],
        clocks=[x['k'], y['k']],
        state_orders=[vi, vj],
        tie=tie,
        beta_at_tau=beta,
        beta_at_T=bn,
        alpha_at_T=an,
        left_odd_age_bound=age,
        row=now,
    )


def pivot():
    n = 4194303
    cuts = [22, 38, 47]
    offs = [22, 19, 17]
    q = 18
    hs = j.history(n, 47)
    xs = [j.partial_rows(j.original(n, t), o)[q] for t, o in zip(cuts, offs)]
    a, b, c = [j.pair(xs[i], xs[k], hs[47]) for i, k in ((0, 1), (0, 2), (1, 2))]
    W = [2 ** (r['N'] + r['k']) * r['p'] for r in xs]
    alpha, beta, gamma = W[1] * b['G'], W[2] * a['G'], W[0] * c['G']
    U = F(
        abs(alpha) * b['g'] * b['price'] + abs(beta) * a['g'] * a['price'],
        abs(gamma) * c['g'],
    )
    L = F(abs(gamma) * 2 ** c['nu'], abs(alpha) * b['H'] + abs(beta) * a['H'])
    costs = [F(r['price']) / r['Q'] for r in (a, b, c)]
    actual = costs[2] / max(costs[:2])
    paid = (U / L) / max(costs[:2])
    j.need(
        c['Q'] < 1 and min(a['Q'], b['Q']) >= 1,
        'the original quality-threshold failure',
    )
    j.need(actual <= paid < 1, 'paid product contracts despite the quality loss')
    j.need(
        actual == F(1757686441159642976, 192310571503039204621), 'exact actual factor'
    )
    return dict(
        n=n, cuts=cuts, offsets=offs, q=q, actual=actual, certified=paid, rows=[a, b, c]
    )


def landings():
    hs, D = j.complete_history(27)
    out = []
    for t, b, M in [(50, 1, 33), (44, 39, 3942)]:
        r = j.partial_rows(j.original(27, t), b)[0]
        j.need(r['floor'] and D[t] == 3 * v(hs[t]['x'] + 1, 2), 'full-pd whole floor')
        j.need(
            r['p'] == M and M // 2 ** v(M, 2) > 27,
            'odd landing is not paid by the original',
        )
        out.append({k: r[k] for k in ['n', 'N', 'X', 'offset', 'a', 'p', 'k']})
    return out


if __name__ == '__main__':
    out = {}
    cases = [
        (3, 2, [(1, 0), (1, 1)], 3),
        (31, 12, [(5, -3), (1, -7)], 3),
        (4194303, 45, [(1, -5), (101, -19)], 3),
        (129999294555010143092735, 96, [(1, -1), (167, -77)], 3),
        (13, 14, [(1, 0), (1, 1)], 5),
        (-5, 6, [(1, 0), (1, 1)], 3),
    ]
    out['deadlines'] = [
        deadline_pair(j.history(n, T, p)[T], ops) for n, T, ops, p in cases
    ]
    for n, T, ops, p in cases:
        if n < 0:
            continue
        z = j.history(n, T, p)[T]
        r, s = operator(z, 1, 0), operator(z, 1, 1)
        j.need(
            pair_potential(z, r, s) <= z['x'] * (z['x'] + 1),
            'state-squared bound is vacuous',
        )
    out['clock_pairs'] = [
        clock_pair(129999294555010143092735, [95, 99], [83, 71], 1, 96),
        clock_pair(129999294555010143092735, [78, 82], [78, 80], 3, 82),
        clock_pair(129999294555010143092735, [88, 96], [86, 75], 2, 96),
        clock_pair(4194303, [45, 48], [23, 32], 2, 45),
        clock_pair(4194303, [39, 46], [27, 20], 1, 45),
        clock_pair(13, [6, 8], [6, 5], 1, 7, 5),
    ]
    out['pivot'] = pivot()
    out['landings'] = landings()
    output_path('press_checks.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
    print(
        json.dumps(
            {
                'deadline_pairs': len(out['deadlines']),
                'clock_pairs': [
                    {
                        k: r[k]
                        for k in [
                            'n',
                            'cuts',
                            'q',
                            'T',
                            'tau',
                            'tie',
                            'beta_at_tau',
                            'beta_at_T',
                        ]
                    }
                    for r in out['clock_pairs']
                ],
                'paid_pivot_factor': str(out['pivot']['certified']),
                'landing_counterexamples': out['landings'],
            }
        )
    )
