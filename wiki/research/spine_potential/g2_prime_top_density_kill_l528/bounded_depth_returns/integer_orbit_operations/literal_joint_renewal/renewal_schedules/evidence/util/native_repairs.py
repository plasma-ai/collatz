"""First tests of odd-run and two-cut repairs, with exact native costs."""

from __future__ import annotations
from fractions import Fraction as F
from math import gcd

from renewal_support import ca

from renewal_support import canonical, lit


def row(X, a, b, p=3):
    P = max(a, abs(b))
    Z = a * X + b
    K = ca.nonS(Z, p)
    return dict(a=a, b=b, P=P, K=K, S=abs(Z) // K, m=P * K)


def runs():
    result = []
    for n, p in [
        (4194303, 3),
        (129999294555010143092735, 3),
        (59718906902231428199135911, 3),
        (13, 5),
    ]:
        if p == 3:
            hs, D = lit.complete_history(n)
            end = next(z['t'] for z in hs if z['x'] < n)
        else:
            hs = lit.history(n, 35, p)
            end = 21
            D = [
                max(3 * ca.v2((p - 2) * hs[t + h]['x'] + 1) - 2 * h for h in range(7))
                for t in range(28)
            ]
        out = []
        for i in range(end):
            Y = hs[i]['x']
            if Y % 2 == 0 or (i and hs[i - 1]['x'] % 2):
                continue
            r = ca.v2((p - 2) * Y + 1)
            t = i + r
            if t >= end:
                continue
            U = ((p - 2) * Y + 1) // 2**r
            X = hs[t]['x']
            ca.need(
                (p - 2) * X + 1 == p**r * U and X % 2 == 0,
                'exact maximal native odd run',
            )
            rr = row(X, p - 2, 1, p)
            ca.need(rr['K'] == ca.nonS(U, p), 'uncancelled original cofactor')
            src = ca.original(n, p, t, hs[t]['s'], hs[t]['C'], rr)
            if D[t] != 0:
                continue
            ms = ca.census(X, p)
            other = next((z for z in ms if (z['a'], z['b']) != (p - 2, 1)), None)
            cost = rr['m'] * (other['m'] if other else F(X, 2))
            out.append(
                dict(
                    start=i,
                    t=t,
                    r=r,
                    X=X,
                    U=U,
                    Q=src['Q'],
                    run_row=rr,
                    other=other,
                    pair_M_lower=cost,
                    under_X=cost < X,
                    post_entry=t >= n.bit_length(),
                )
            )
        result.append(dict(n=n, p=p, floor_end=end, run_ends=out))
    # Pure three-power run ends expose the terminal-fraction exception too.
    pure = []
    for r in (6, 12, 22, 40, 60):
        X = 3**r - 1
        ms = ca.census(X)
        ca.need(
            any((z['a'], z['b']) == (1, 1) and z['m'] == 1 for z in ms),
            'one free ray in the pure-run subfamily only',
        )
        pure.append(dict(r=r, X=X, pair_M=ms[0]['m'] * ms[1]['m'], winners=ms[:2]))
    return dict(native=result, pure=pure)


def two_cut():
    cases = [
        (4194303, 3, 40, 45),
        (129999294555010143092735, 3, 77, 83),
        (59718906902231428199135911, 3, 71, 72),
        (59718906902231428199135911, 3, 71, 102),
        (13, 5, 7, 9),
    ]
    out = []
    for n, p, t, u in cases:
        hs = lit.history(n, u, p)
        X, Y = hs[t]['x'], hs[u]['x']
        h, o = u - t, hs[u]['s'] - hs[t]['s']
        C = (hs[u]['C'] - p**o * hs[t]['C']) // 2**t
        Fword = p**o + C + 2**h
        ca.need(2**h * Y == p**o * X + C, 'actual word')
        left = ca.census(X, p)
        right = ca.census(Y, p)
        # Testing the exact first twenty source-cost winners at the future cut;
        # the theorem in the handoff is universal and does not rely on this cap.
        future = sorted(
            (ca.original(n, p, u, hs[u]['s'], hs[u]['C'], r) for r in right),
            key=lambda r: r['N'],
        )[:20]
        tests = []
        lookup = {(r['a'], r['b']): r for r in left}
        for z in future:
            aa, bb = p**o * z['a'], C * z['a'] + 2**h * z['b']
            g = gcd(aa, bb)
            a, b = aa // g, bb // g
            w = row(X, a, b, p)
            ca.need(
                (2**h * p**o) % g == 0, 'all word reanchoring content is native-smooth'
            )
            ca.need(w['K'] == z['K'], 'non-native core invariant')
            ca.need(w['m'] <= Fword * z['m'], 'full coefficient pullback charge')
            src = ca.original(n, p, t, hs[t]['s'], hs[t]['C'], w)
            ca.need(
                (src['A'], src['B'], src['Q']) == (z['A'], z['B'], z['Q']),
                'one unchanged original and complete quality',
            )
            if 2 * w['m'] < X:
                ca.need(
                    (a, b) in lookup,
                    'every cheap future row is already in common-cut census',
                )
            tests.append(
                dict(
                    future=(z['a'], z['b']),
                    pulled=(a, b),
                    g=g,
                    m_future=z['m'],
                    m_pulled=w['m'],
                    Q=z['Q'],
                )
            )
        out.append(
            dict(n=n, p=p, t=t, u=u, X=X, Y=Y, h=h, o=o, C=C, Fword=Fword, tests=tests)
        )
    return out


def path_record():
    out = []
    for n in (27, 1980976057694848447):
        hs, D = lit.complete_history(n)
        end = next(z['t'] for z in hs if z['x'] < n)
        peak = max(hs[:end], key=lambda z: z['x'])
        ca.need(peak['x'] > n * n, 'uniform square-height bound false before descent')
        out.append(
            dict(
                n=n,
                floor_exit=end,
                peak_cut=peak['t'],
                peak=peak['x'],
                over_square=F(peak['x'], n * n),
            )
        )
    return out
