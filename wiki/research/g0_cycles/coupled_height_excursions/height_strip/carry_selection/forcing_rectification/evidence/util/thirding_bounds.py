"""Stable thirding, finite shadow failures and exact good-block amplitudes."""

from fractions import Fraction as F
from pathlib import Path
import json

from util.arithmetic import (
    compositions,
    primitive_period,
    profile,
    require,
    rho,
    target,
    valuation,
)
from util.finite_correction import finite_columns

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def stable_family():
    out = []
    for k in (0, 1, 2, 10, 10000, 10**8):
        P = [7 + 48 * k, 11 + 72 * k, 17 + 108 * k]
        Q = [17 + 384 * k, 26 + 576 * k, 40 + 864 * k]
        S = [p + q for p, q in zip(P, Q)]
        T = [s // 3 for s in S]
        R = [7 + 144 * k, 11 + 216 * k, 17 + 324 * k]
        E = [r - t for r, t in zip(R, T)]
        require(E == [-1, -1, -2], 'E == [-1, -1, -2]')
        require(
            [2 * T[i + 1] - 3 * T[i] for i in range(2)] == [0, 2],
            '[2 * T[i + 1] - 3 * T[i] for i in range(2)] == [0, 2]',
        )
        for i in range(2):
            require(2 * R[i + 1] == 3 * R[i] + 1, '2 * R[i + 1] == 3 * R[i] + 1')
            finite_columns(R[i], 2 * R[i + 1], 0, 1)
        out.append(dict(k=k, T=T, R=R, E=E))
    return out


def phase_data(case):
    d = case['forcing']
    p = profile(case['word'], d)
    t = p['t']
    for i in range(t):
        for key in ('P', 'Q'):
            n = int(d * p[key][i])
            out = int(d * p[key][i + 1]) << p['alpha'][i]
            finite_columns(n, out, valuation(n), d)
    S = [int(d * s) for s in p['S'][:t]]
    T = [s // 3 for s in S]
    rem = [s % 3 for s in S]
    f = [(1 << p['alpha'][i]) * T[(i + 1) % t] - 3 * T[i] for i in range(t)]
    require(all((z > 0 for z in T)), 'all((z > 0 for z in T))')
    for i in range(t):
        numerator = (
            d * (1 + (1 << p['H'][i]))
            + 3 * rem[i]
            - (1 << p['alpha'][i]) * rem[(i + 1) % t]
        )
        require(3 * f[i] == numerator, '3 * f[i] == numerator')
        require(
            F(d * (1 + (1 << p['H'][i])) - (1 << p['alpha'][i] + 1), 3) <= f[i],
            "F(d * (1 + (1 << p['H'][i])) - (1 << p['alpha'][i] + 1), 3) <= f[i]",
        )
        require(
            f[i] <= F(d * (1 + (1 << p['H'][i])), 3) + 2,
            "f[i] <= F(d * (1 + (1 << p['H'][i])), 3) + 2",
        )
    return (
        p,
        dict(
            forcing=d,
            t=t,
            a=p['a'],
            S=S,
            T=T,
            remainder=rem,
            unit_S_ordinary=all((s.denominator == 1 for s in p['S'])),
            unit_U_ordinary=all((u.denominator == 1 for u in p['U'])),
            f=f,
            good=[i for i in range(t) if f[i] == d * (T[i] & -T[i])],
        ),
    )


def third_strip(case):
    d = case['forcing']
    p, rec = phase_data(case)
    S = rec['S']
    t = p['t']
    best = None
    count = 0
    admitted = 0
    candidates = []
    for v in compositions(t, p['a']):
        if d * rho(v) % p['D']:
            continue
        count += 1
        q = [0]
        for i in range(t - 1):
            q.append(q[-1] + v[i] - p['alpha'][i])
        m = min(q)
        q = [z - m for z in q]
        _, N, Rf = target(p, q, d)
        R = [int(z) for z in Rf[:-1]]
        shift = 0
        while True:
            numerator = [3 * R[i] - S[i] for i in range(t)]
            width = max(
                (F(abs(numerator[i]), d * (1 + (1 << p['H'][i]))) for i in range(t))
            )
            if width <= 1:
                admitted += 1
            r = dict(
                q=[z + shift for z in q],
                v=list(v),
                R=R[:],
                C=numerator,
                width=str(width),
                shift=shift,
                in_box=all((0 < R[i] < S[i] for i in range(t))),
            )
            candidates.append((width, r))
            if best is None or width < best[0]:
                best = (width, r)
            # Coordinatewise monotonicity proves the minimum; leaving W<=1
            # as well is needed to count every admitted scale, including ties.
            if all((z >= 0 for z in numerator)) and width > 1:
                break
            shift += 1
            R = [2 * z for z in R]
    rec.update(
        canonical_count=count,
        scales_tested=len(candidates),
        admitted=admitted,
        best=best[1] if best else None,
    )
    if best:
        chosen = best[1]
        q = chosen['q']
        R = chosen['R']
        for i in range(t):
            require(
                (1 << p['alpha'][i]) * R[(i + 1) % t] == 3 * R[i] + d * (1 << q[i]),
                "(1 << p['alpha'][i]) * R[(i + 1) % t] == 3 * R[i] + d * (1 << q[i])",
            )
            finite_columns(R[i], R[(i + 1) % t] << p['alpha'][i], q[i], d)
        k = int(d * p['Q'][0]) - R[0]
        require(k != 0, 'k != 0')
        yy = [R[i] >> q[i] for i in range(t)]
        require(
            min(yy) > 1 and (not set(yy) & {int(z) for z in p['x']}),
            "min(yy) > 1 and (not set(yy) & {int(z) for z in p['x']})",
        )
        pp = primitive_period(chosen['v'])
        require(
            pp <= t < 2 * t and sum(chosen['v'][:pp]) <= p['a'] < 2 * p['a'],
            "pp <= t < 2 * t and sum(chosen['v'][:pp]) <= p['a'] < 2 * p['a']",
        )
        chosen.update(
            k=k,
            I=p['D'] * k,
            primitive_odd=primitive_period(chosen['v']),
            primitive_shortcut=sum(chosen['v'][: primitive_period(chosen['v'])]),
        )
    return rec


def finite_shadow(n, bound):
    k, l = (2, 5) if n % 2 else (1, 4)
    P = [(k << n + 1) - 1]
    Q = [(l << n + 1) - 1]
    alpha = []
    for i in range(n + 1):
        gp = 3 * P[-1] + (P[-1] & -P[-1])
        gq = 3 * Q[-1] + (Q[-1] & -Q[-1])
        a = min(valuation(gp), valuation(gq))
        require(i == n or a == 1, 'i == n or a == 1')
        alpha.append(a)
        P.append(gp >> a)
        Q.append(gq >> a)
    require(
        all((z >> valuation(z) > 1 and z % 3 for z in P + Q)),
        'all((z >> valuation(z) > 1 and z % 3 for z in P + Q))',
    )
    H = [abs(valuation(x) - valuation(y)) for x, y in zip(P, Q)]
    require(len(set(H)) > 1, 'len(set(H)) > 1')
    S = [p + q for p, q in zip(P, Q)]
    lo = max(1, -(-(S[0] - 3 * bound) // 3))
    hi = (S[0] + 3 * bound) // 3
    surviving = []
    failed = []
    for r0 in range(lo, hi + 1):
        R = [r0]
        for i, a in enumerate(alpha):
            z = 3 * R[-1] + (R[-1] & -R[-1])
            if z % (1 << a):
                failed.append(dict(r0=r0, phase=i, reason='noninteger edge'))
                break
            R.append(z >> a)
            if abs(3 * R[-1] - S[i + 1]) > 3 * bound:
                failed.append(
                    dict(
                        r0=r0, phase=i + 1, reason='outside bound', R=R[-1], S=S[i + 1]
                    )
                )
                break
        else:
            surviving.append(R)
    rec = dict(
        n=n,
        bound=bound,
        P=P,
        Q=Q,
        alpha=alpha,
        H=H,
        initial_range=[lo, hi],
        failed=failed,
        surviving=surviving,
    )
    if not surviving:
        for i, a in enumerate(alpha):
            for path in (P, Q):
                finite_columns(path[i], path[i + 1] << a, valuation(path[i]), 1)
    return rec


def homogeneous_block():
    from util.normal_form_quotients import repairs, ternary_fold

    p = profile([1, 1, 1, 1, 1, 5, 1, 1, 1, 3, 1, 1, 2, 4], 5063)
    r = repairs(p, 5063)['chosen']
    B = [F(z) for z in ternary_fold(p, 5063)['row']]
    S = [5063 * z for z in p['S']]
    E = [F(z) for z in r['E']]
    require(
        E[3] == 32 * 427
        and E[4] == 48 * 427
        and (E[5] == 72 * 427)
        and (E[6] == 27 * 427),
        'E[3] == 32 * 427 and E[4] == 48 * 427 and (E[5] == 72 * 427) and (E[6] == 27 * 427)',
    )

    def bounds(start, factors):
        lower = max((-(-(1 - int(B[start + j])) // v) for j, v in enumerate(factors)))
        upper = min(
            ((int(S[start + j] - B[start + j]) - 1) // v for j, v in enumerate(factors))
        )
        return [lower, upper]

    frozen = [256, 384, 288, 432, 648, 243]
    repaired = [32, 48, 72, 27]
    box1 = bounds(1, frozen)
    box2 = bounds(3, repaired)
    require(box2[0] <= 427 <= box2[1], 'box2[0] <= 427 <= box2[1]')
    return dict(
        forcing=5063,
        block=[3, 4, 5],
        exponents=[1, 1, 3],
        multiplier=427,
        correction=list(map(str, E[3:7])),
        frozen_five_edge_factors=frozen,
        frozen_multiplier_box=box1,
        repaired_multiplier_box=box2,
    )


def complement_controls():
    checks = 0
    for c in range(1, 65):
        K = 3 * (1 << 12)
        require(valuation(K) > valuation(c), 'valuation(K) > valuation(c)')
        R = K - c
        rn = (3 * R + (R & -R)) // 2
        cn = (3 * c - (c & -c)) // 2
        require(rn == 3 * K // 2 - cn, 'rn == 3 * K // 2 - cn')
        require(
            cn >= c and (cn == c) == (c & c - 1 == 0),
            'cn >= c and (cn == c) == (c & c - 1 == 0)',
        )
        checks += 1
    K = 12
    c = 4
    R = K - c
    actual = 3 * K // 2 - (3 * R + (R & -R)) // 2
    predicted = (3 * c - (c & -c)) // 2
    require(actual == 2 and predicted == 4, 'actual == 2 and predicted == 4')
    cycles = []
    for start, period, total in ((1, 1, 1), (5, 2, 3), (17, 7, 11)):
        x = start
        odd = [x]
        word = []
        for _ in range(period):
            z = 3 * x - 1
            e = valuation(z)
            x = z >> e
            odd.append(x)
            word.append(e)
        require(x == start and sum(word) == total, 'x == start and sum(word) == total')
        raw = [start]
        for _ in range(period):
            x = raw[-1]
            raw.append((3 * x - (x & -x)) // 2)
        require(
            raw[-1] == start * (1 << total - period),
            'raw[-1] == start * (1 << total - period)',
        )
        cycles.append(
            dict(
                start=start,
                odd=odd,
                word=word,
                normalized=raw,
                normalized_multiplier=1 << total - period,
            )
        )
    return dict(
        interior_checks=checks,
        boundary=dict(K=K, c=c, actual=actual, predicted=predicted),
        minus_cycles=cycles,
    )


def check_thirding_bounds(joint):
    from util.normal_form_quotients import control_cases, internal_switch

    expected = json.loads((ASSETS / 'quotient_bounds.json').read_text())
    cases = control_cases(joint)
    for case in cases:
        phase_data(case)
    for case in cases:
        if case['forcing'] in (59, 2741, 5063, 2617):
            row = third_strip(case)
            require(
                row == expected['strips'][str(case['forcing'])],
                'all words and all relevant dyadic scales in the thirding strip',
            )
    for want in expected['shadows']:
        first = None
        for n in range(1, want['n'] + 1):
            row = finite_shadow(n, want['bound'])
            if not row['surviving']:
                first = row
                break
        require(first == want, 'complete fixed-radius finite shadow counterexample')
    require(
        homogeneous_block() == expected['homogeneous_block'],
        'integer amplitudes and complete source-box intervals',
    )
    require(
        complement_controls() == expected['complement_controls'],
        'restricted minus-map complement and boundary failure',
    )
    stable_family()
    internal_switch(joint['switch_word'])
