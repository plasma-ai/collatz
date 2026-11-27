"""Exact integer run-block profiles, native controls, and deep-source replay."""

import json
from util.deep_sources import analyse, H, first_envelope, require, step, test_rank
from util.boundary_profiles import row


def v2(x):
    require(x != 0, 'nonzero valuation argument')
    return (x & -x).bit_length() - 1


def run_block(n, d=3, b=1):
    z = (d - 2) * n + b
    if z == 0:
        require((d, b, n) == (3, -1, 1), 'native fixed all-ones state')
        return None
    require(z > 0 and not z % 2, 'positive integral shifted coordinate')
    h = v2(z) - 1
    u = z >> (h + 1)
    V = d ** (h + 1) * u - b
    v = v2(V)
    require(v >= 1, 'first non-one valuation')
    denom = (d - 2) << v
    require(V % denom == 0, 'native block endpoint integral')
    q = V // denom
    require(q > 0 and q % 2, 'native positive odd endpoint')
    return h, u, v, q


def profile(n, B, d=3, b=1):
    gain = maximum = 0
    while B:
        z = (d - 2) * n + b
        if z == 0:
            return max(maximum, gain + 9 * B)
        h = v2(z) - 1
        if B <= h:
            return max(maximum, gain + 9 * B)
        h, u, v, q = run_block(n, d, b)
        maximum = max(maximum, gain + 9 * h)
        cost = h + 1 + v
        if B < cost:
            return maximum
        gain += 9 * (h + 1) - 10 * v
        B -= cost
        n = q
    return max(maximum, gain)


def direct_profile(n, B, d=3, b=1):
    A = w = mx = 0
    while True:
        q, a = step(n, d, b)
        if A + a > B:
            return mx
        A += a
        w += 19 - 10 * a
        mx = max(mx, w)
        n = q


def run_checks():
    tests = 0
    for d, b in ((3, 1), (3, -1), (5, 1)):
        sources = list(range(1, 200, 2))
        sources += [4607, 1224961663, 51173735510107, 7219136416377236271195]
        for n in sources:
            block = run_block(n, d, b)
            if block:
                h, u, v, q = block
                cur = n
                for _ in range(h):
                    cur, a = step(cur, d, b)
                    require(a == 1, 'literal run of ones')
                cur, a = step(cur, d, b)
                require(cur == q and a == v + 1, 'literal final block letter')
            for B in sorted(
                {0, 1, 2, 9, 17, max(0, H(n, 16) - 11), H(n, 16), H(n, 16) + 11}
            ):
                require(
                    profile(n, B, d, b) == direct_profile(n, B, d, b),
                    ('exact block profile', d, b, n, B),
                )
                tests += 1
    require(run_block(1) == (0, 1, 1, 1), 'literal fixed terminal block')
    require(run_block(1, 3, -1) is None, 'native minus fixed ones')
    require(
        run_block(1, 5, 1) == (1, 1, 3, 1) and step(1, 5, 1) == (3, 1),
        'five-plus-one returns by a two-letter cycle, not terminal twos',
    )

    out = dict(
        profile_tests=tests,
        finite_phase_obstruction=[],
        delayed_bursts=[],
        witnesses=[],
        native=[],
    )
    for h in (2, 4, 8, 16, 64, 128):
        n = (1 << (h + 1)) - 1
        got = run_block(n)
        require(got == (h, 1, 1, (3 ** (h + 1) - 1) // 2), 'long exact literal burst')
        q = got[3]
        A = h + 2
        g = 9 * h - 1
        require(
            q > n and H(n, 16) - A >= 0, 'legal decreasing budget, increasing height'
        )
        require(H(n, 16) - A <= H(q, 16), 'both recursive arguments in horizon domain')
        # For beta=8 and nonnegative alpha, a bounded phase must compensate
        # at least this deficit. It tends to infinity with even h.
        require(g - 8 * A == h - 17, 'unbounded bounded-phase deficit')
        out['finite_phase_obstruction'].append(
            dict(h=h, n=str(n), q=str(q), A=A, g=g, beta8_deficit=h - 17)
        )

    # The second family defeats a positive coefficient of the current run.
    out['long_next_runs'] = []
    for L in (3, 5, 9, 17, 65, 129):
        q = (1 << L) - 1
        x = ((1 << (L + 2)) - 5) // 3
        require(run_block(x) == (0, (x + 1) // 2, 1, q), 'single two before long run')
        require(run_block(q)[0] == L - 1, 'unbounded next run flag')
        require(H(q, 16) + 2 <= H(x, 16), 'both arguments in horizon domain')
        out['long_next_runs'].append(dict(L=L, x=str(x), q=str(q)))

    # An arbitrarily long next run can be born after any prescribed finite
    # number of exact valuation-two blocks. This is a fixed-source family;
    # every carry, divisibility and valuation is checked in its native word.
    for r in range(1, 6):
        for k in (1, 2, 7):
            L = 1 + 2 * 3 ** (r - 1) * k
            target = (1 << L) - 1
            require(
                (target - 1) % 3**r == 0, 'literal divisibility before delayed burst'
            )
            z = (target - 1) // 3**r
            m = 1 + (z << (2 * r))
            cur = m
            for _ in range(r):
                h, u, v, q = run_block(cur)
                require(h == 0 and v == 1, 'delayed burst has only twos before it')
                cur = q
            require(
                cur == target and run_block(cur)[:3] == (L - 1, 1, 1),
                'arbitrarily long burst after the prescribed twos',
            )
            out['delayed_bursts'].append(
                dict(r=r, k=k, L=L, m=str(m), endpoint=str(target))
            )

    for m in (1224961663, 51173735510107, 1451806415, 7219136416377236271195):
        r = row(m)
        d = analyse(m, detail=True)
        cert = first_envelope(d)
        r['first_envelope'] = cert
        ns = list(map(int, d['ns']))
        A = d['As']
        w = d['ws']
        s = d['argmax'][1]
        r['support_rank_bits'] = (ns[s] ** 10).bit_length() + d['mus'][s] - w[s]
        require(r['first'] > 1 and r['exit_drop'], 'finite boundary-rank calibration')
        require(
            test_rank(m, ns[s], A[s], s, d['mus'][s] - d['mus'][0]),
            'finite first-support rank calibration',
        )
        # A new first-shell maximizer is a global record, hence a reverse
        # ballot word with every suffix cost bounded by floor(19*j/10).
        require(w[s] > max(w[:s]), 'strict new supporting record')
        require(
            all(10 * (A[s] - A[s - j]) < 19 * j for j in range(1, s + 1)),
            'reverse record budget',
        )
        if m == 51173735510107:
            require(
                (d['H0'], r['p'], r['T'], r['first'], r['y'])
                == (728, 460, 464, 6, 54194779318049),
                'conditional height counterexample',
            )
            require(
                r['y'] > m and r['s1'] == 463 and r['support1'] == 45726845049605,
                'larger exit, smaller first support',
            )
            require(cert['deep'], 'counterexample remains deep')
        out['witnesses'].append(r)

    for d, b, m in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)):
        data = analyse(m, mult=d, add=b, detail=True)
        lam = profile(m, H(m, 16), d, b)
        require(
            lam == data['mus'][0] and data['first_rank_drop'] is None,
            'native occupied failing profile retained',
        )
        r = row(m, d, b)
        require(r['cut_first_certificate'] is None, 'native cut retains failure')
        out['native'].append(dict(mult=d, add=b, m=m, lambda_value=lam))
    print('PASS', tests, 'exact profile checks; native failures retained')
    for r in out['witnesses']:
        print(
            'literal',
            r['m'],
            'first',
            r['first'],
            'exit',
            r['y'],
            'rank bits',
            r['source_rank_bits'],
            r['endpoint_rank_bits'],
            'deep',
            r['first_envelope']['deep'],
            flush=True,
        )

    return out
