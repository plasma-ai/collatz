"""Cycle-head saturation and exact positive sparse boundary transport."""

from fractions import Fraction as F
from .common import require
from .algebra import original, replay
from .core import N0, PERIOD, RET, T, pi, Q, rank, v2, v3, word

PHASES = (17, 25, 37, 55, 41, 61, 91)
B = F(2187, 2048)


def fibers(state):
    j, v = state
    return [2**i * 3 ** (j - i) * v - 1 for i in range(1, j + 1)]


def q_clock(n, target, limit=1000):
    state = pi(n)
    for t in range(limit):
        if state == target:
            return t
        state = Q(*state)
    raise ValueError(('missing Q clock', target))


def cycle_heads(z):
    """All L5164 heads over both excursion rungs and all their pi fibers."""
    H = rank(z) - 1
    d = v3(H - 1)
    unit = (H - 1) // 3**d
    heads = []
    rungs = []
    for i in range(d + 1):
        rung = 1 + 4**i * 3 ** (d - i) * unit
        rungs.append(rung)
        for root in fibers(pi(rung)):
            for c in PHASES:
                for k in range(1, v3(root + c) // 7 + 1):
                    numerator = 2 ** (11 * k) * (root + c)
                    require(
                        numerator % 3 ** (7 * k) == 0, 'numerator % 3 ** (7 * k) == 0'
                    )
                    head = numerator // 3 ** (7 * k) - c
                    if head <= 0:
                        continue
                    require(head % 2, 'head % 2')
                    require(
                        word(head, 11 * k)[3] == root, 'word(head, 11 * k)[3] == root'
                    )
                    target = pi(head)
                    state = target
                    for _ in range(2 * k + i):
                        state = Q(*state)
                    require(state == pi(z), 'state == pi(z)')
                    heads.append(
                        dict(
                            rung=i,
                            root=root,
                            phase=c,
                            cycles=k,
                            head=head,
                            state=target,
                            rank=rank(head),
                        )
                    )
    return (H, rungs, heads)


def saturation(p, K):
    code = 'D' + 'P' * p
    n = original(code, 2**K - 1, K + 1)
    R = n + 1
    row = replay(n, code)
    z = row['z']
    y = word(n, 67)[3]
    require(F(z + 61) == B**p * (y + 61), 'F(z + 61) == B ** p * (y + 61)')
    require(
        v3(y + 61) == 0 and v3(z + 61) == 7 * p,
        'v3(y + 61) == 0 and v3(z + 61) == 7 * p',
    )
    require(v2(z + 1) == K and v3(z + 1) == 1, 'v2(z + 1) == K and v3(z + 1) == 1')
    H, rungs, heads = cycle_heads(z)
    require(H == (2 * z - 1) // 3, 'H == (2 * z - 1) // 3')
    require(
        len(rungs) == 2 and rungs[1] == (8 * z - 7) // 9,
        'len(rungs) == 2 and rungs[1] == (8 * z - 7) // 9',
    )
    require(pi(rungs[1])[0] == 4, 'pi(rungs[1])[0] == 4')
    require(len(heads) == 7 * p - 5, 'len(heads) == 7 * p - 5')
    require(
        len({h['state'] for h in heads}) == 2 * p - 1, 'distinct saturated state count'
    )
    known_states = {}
    value = y
    for t in range(11 * p + 1):
        known_states.setdefault(pi(value), t)
        value = T(value)
    for h in heads:
        require(h['state'] in known_states, "h['state'] in known_states")
        require(h['rank'] >= R, "h['rank'] >= R")
    expected_minimum = y + 1 if p == 1 else F(9, 32) * (y + 61) - 16
    require(
        min((h['rank'] for h in heads)) == expected_minimum,
        "min((h['rank'] for h in heads)) == expected_minimum",
    )
    require(row['minimum_rank'] == R, "row['minimum_rank'] == R")
    return dict(
        p=p,
        K=K,
        n=n,
        m=(3 * n + 11) // 4,
        R=R,
        z=z,
        y=y,
        source_clock=67 + 11 * p,
        companion_clock=65 + 11 * p,
        head_count=len(heads),
        unique_states=len({h['state'] for h in heads}),
        smallest_head_rank=int(expected_minimum),
        smallest_head_over_original=str(expected_minimum / R),
        heads=heads,
        source_Q=q_clock(n, pi(z)),
        companion_Q=q_clock((3 * n + 11) // 4, pi(z + 6)),
    )


def complete_incoming(target, bound):
    """Every Q parent with canonical rank <= bound, no halving-tail cap.

    If parent rank = 2^j v <= B then j<=J and 3^j v <= B3^J/2^J.
    Thus 2^ell*root+1 <= V is necessary at every root in the target fiber.
    The exact rank filter makes this finite enumeration complete.
    """
    J = bound.bit_length() - 1
    V = bound * 3**J // 2**J
    out = {}
    trials = 0
    for root in fibers(target):
        value = 2 * root + 1
        ell = 1
        while value <= V:
            trials += 1
            j = v3(value)
            if j:
                v = value // 3**j
                rr = 2**j * v
                if rr <= bound:
                    state = (j, v)
                    require(Q(*state) == target, 'Q(*state) == target')
                    out[state] = dict(state=state, rank=rr, ell=ell, root=root)
            ell += 1
            value = 2**ell * root + 1
    return (list(out.values()), trials)


def one_burst_repair(row):
    states = sorted({h['state'] for h in row['heads']})
    partners = {}
    total = 0
    for state in states:
        incoming, trials = complete_incoming(state, row['R'] - 1)
        total += trials
        for p in incoming:
            partners[p['state']] = dict(p, intermediate=state)
    found = sorted(partners.values(), key=lambda r: r['rank'])
    for partner in found:
        head = partner['rank'] - 1
        target = partner['intermediate']
        partner['source_Q'] = q_clock(row['n'], target)
        partner['partner_Q'] = q_clock(head, target)
        require(
            partner['source_Q'] >= 1 and partner['partner_Q'] == 1,
            "partner['source_Q'] >= 1 and partner['partner_Q'] == 1",
        )
    return dict(
        p=row['p'],
        K=row['K'],
        n_bits=row['n'].bit_length(),
        states=len(states),
        trials=total,
        partner_count=len(found),
        partners=found[:3],
    )


def affine(word_text):
    a = b = 0
    for t, char in enumerate(word_text):
        if char == 'O':
            a += 1
            b = 3 * b + 2**t
    return (a, b, len(word_text))


def source_progression(n, step, through):
    """Exact full-progression no-descent check, not a sample of lifts.

    State and normalized rank are affine if the step has valuation above
    the seed's d and s. Compare the rank at the seed and its slope with
    the unchanged original R. All inequalities use integers/Fractions.
    """
    x, delta = (n, step)
    minimum = rank(n)
    minimum_slope = F(1000000)
    for t in range(through + 1):
        d = v2(x)
        odd = x // 2**d
        s = v3(odd + 1)
        require(v2(delta) > d, 'v2(delta) > d; ' + str(('binary progression', t)))
        require(v3(delta) > s, 'v3(delta) > s; ' + str(('ternary progression', t)))
        rr = rank(x)
        slope = F(2, 3) ** s * F(delta, 2**d * step)
        require(
            rr >= n + 1 and slope >= 1,
            'rr >= n + 1 and slope >= 1; ' + str(('rank slope', t, rr, n + 1, slope)),
        )
        minimum = min(minimum, rr)
        minimum_slope = min(minimum_slope, slope)
        if t < through:
            delta = (3 * delta if x % 2 else delta) // 2
            x = T(x)
    return dict(
        minimum_rank=minimum,
        minimum_rank_slope=str(minimum_slope),
        clocks_checked=through + 1,
    )


def shadow_window(p, q):
    M = max(15, 3 * q + 2)
    code = 'D' + 'P' * p
    n = original(code, -5, M)
    row = replay(n, code)
    z = row['z']
    t0 = z + 5
    require(v2(t0) >= M and v3(t0) == 0, 'v2(t0) >= M and v3(t0) == 0')
    require(v3(z + 1) == 1 and v3(z + 7) == 3, 'v3(z + 1) == 1 and v3(z + 7) == 3')
    xs, ys = ([], [])
    x, y = (z, z + 6)
    for i in range(q + 1):
        require(x == F(9, 8) ** i * t0 - 5, 'x == F(9, 8) ** i * t0 - 5')
        require(y == F(3, 4) ** i * t0 + 1, 'y == F(3, 4) ** i * t0 + 1')
        require(
            rank(x) == (F(2, 3) * (t0 - 4) if i == 0 else F(9, 8) ** i * t0 - 4),
            'rank(x) == (F(2, 3) * (t0 - 4) if i == 0 else F(9, 8) ** i * t0 - 4)',
        )
        require(
            rank(y) == (F(8, 27) * (t0 + 2) if i == 0 else F(3, 4) ** i * t0 + 2),
            'rank(y) == (F(8, 27) * (t0 + 2) if i == 0 else F(3, 4) ** i * t0 + 2)',
        )
        xs.append(pi(x))
        ys.append(pi(y))
        if i < q:
            xx, yy = (word(x, 3), word(y, 2))
            require(
                xx[0] == 'OOE' and yy[0] == 'OE', "xx[0] == 'OOE' and yy[0] == 'OE'"
            )
            require(Q(*pi(x)) == pi(xx[3]), 'Q(*pi(x)) == pi(xx[3])')
            require(Q(*pi(y)) == pi(yy[3]), 'Q(*pi(y)) == pi(yy[3])')
            x, y = (xx[3], yy[3])
    require(not set(xs).intersection(ys), 'not set(xs).intersection(ys)')
    require(
        all((rank_value[0] >= 1 for rank_value in xs)),
        'all((rank_value[0] >= 1 for rank_value in xs))',
    )
    require(
        min((2**j * v for j, v in xs)) >= n + 1,
        'min((2 ** j * v for j, v in xs)) >= n + 1',
    )
    source0 = q_clock(n, pi(z))
    companion0 = q_clock((3 * n + 11) // 4, pi(z + 6))
    require(
        (source0, companion0) == (19 + 2 * p, 13 + 2 * p),
        '(source0, companion0) == (19 + 2 * p, 13 + 2 * p)',
    )
    return dict(
        p=p,
        q=q,
        M=M,
        n=str(n),
        m=str((3 * n + 11) // 4),
        z=str(z),
        source_literal=row['source_clock'] + 3 * q,
        companion_literal=row['companion_clock'] + 2 * q,
        source_Q=source0 + q,
        companion_Q=companion0 + q,
        source_rank_over_original=str(F(rank(x), n + 1)),
        companion_rank_over_original=str(F(rank(y), n + 1)),
        no_quotient_meeting=True,
    )


def shadow_then_climb(p, q, K):
    """Exact all-parameter constructor: DP^p, q OOE's, then K odd steps.

    Terminal P exit is z=2^(3q+2)u-5, u=(1+2^(K-2)v)/3^(2q).
    The displayed congruence for v retains the entire original ternary
    class, not just z=-61 mod 3^(7p).
    """
    code = 'D' + 'P' * p
    W = word(N0, 53)[0] + ''.join((RET[c]['U'] for c in code))
    a, b, L = affine(W)
    modulus = 3 ** (a + 2 * q + 1)
    numerator = 3 ** (2 * q) * (5 * 2**L + b) - 2 ** (L + 3 * q + 2)
    v = numerator * pow(2, -(L + 3 * q + K), modulus) % modulus
    if v % 2 == 0:
        v += modulus
    if v == 0:
        v += 2 * modulus
    u, rem = divmod(1 + 2 ** (K - 2) * v, 3 ** (2 * q))
    require(
        rem == 0 and u % 2 and u % 3 and v % 2 and v % 3,
        'rem == 0 and u % 2 and u % 3 and v % 2 and v % 3',
    )
    z = 2 ** (3 * q + 2) * u - 5
    n, rem = divmod(2**L * z - b, 3**a)
    require(
        rem == 0 and n >= N0 and ((n - N0) % PERIOD == 0),
        'rem == 0 and n >= N0 and ((n - N0) % PERIOD == 0)',
    )
    row = replay(n, code)
    require(
        row['z'] == z and row['minimum_rank'] == n + 1,
        "row['z'] == z and row['minimum_rank'] == n + 1",
    )
    require(
        v3(z + 61) == 7 * p and v2(z + 5) == 3 * q + 2,
        'v3(z + 61) == 7 * p and v2(z + 5) == 3 * q + 2',
    )
    x, y = (z, z + 6)
    for _ in range(q):
        xx, yy = (word(x, 3), word(y, 2))
        require(xx[0] == 'OOE' and yy[0] == 'OE', "xx[0] == 'OOE' and yy[0] == 'OE'")
        x, y = (xx[3], yy[3])
    require(
        x == 4 * 3 ** (2 * q) * u - 5 == 2**K * v - 1,
        'x == 4 * 3 ** (2 * q) * u - 5 == 2 ** K * v - 1',
    )
    require(y == 2 ** (q + 2) * 3**q * u + 1, 'y == 2 ** (q + 2) * 3 ** q * u + 1')
    require(F(x + 5, y - 1) == F(3, 2) ** q, 'F(x + 5, y - 1) == F(3, 2) ** q')
    require(v2(x + 1) == K and v3(x + 1) == 0, 'v2(x + 1) == K and v3(x + 1) == 0')
    require(rank(x) >= n + 1, 'rank(x) >= n + 1')
    source_Q = q_clock(n, pi(x))
    companion_Q = q_clock((3 * n + 11) // 4, pi(y))
    require(
        (source_Q, companion_Q) == (19 + 2 * p + q, 13 + 2 * p + q),
        '(source_Q, companion_Q) == (19 + 2 * p + q, 13 + 2 * p + q)',
    )
    X = x
    for _ in range(K):
        require(X % 2 and pi(X) == pi(x), 'X % 2 and pi(X) == pi(x)')
        X = T(X)
    require(X == 3**K * v - 1 and X % 2 == 0, 'X == 3 ** K * v - 1 and X % 2 == 0')
    step = 3 * 2 ** (L + 3 * q + K + 1)
    progression = source_progression(n, step, L + 3 * q + K - 1)
    return dict(
        p=p,
        q=q,
        K=K,
        n=str(n),
        m=str((3 * n + 11) // 4),
        n_bits=n.bit_length(),
        v=str(v),
        v_modulus=str(modulus),
        u=str(u),
        z=str(z),
        X=str(x),
        Y=str(y),
        source_literal=L + 3 * q,
        companion_literal=L - 2 + 2 * q,
        source_Q=source_Q,
        companion_Q=companion_Q,
        source_rank_over_original=str(F(rank(x), n + 1)),
        companion_rank_over_original=str(F(rank(y), n + 1)),
        next_source_endpoint=str(X // 2 ** v2(X)),
        next_endpoint_halvings=v2(X),
        progression_step=str(step),
        progression=progression,
    )


def boundary_source(p, q, r):
    """Complete three-exit parameterization at exhaustion of the 5 shadow."""
    code = 'D' + 'P' * p
    W = word(N0, 53)[0] + ''.join((RET[c]['U'] for c in code))
    a, b, L = affine(W)
    modulus = 3 ** (a + 1)
    M = 3 * q + r
    u = (b + 5 * 2**L) * pow(2, -(L + M), modulus) % modulus
    if u % 2 == 0:
        u += modulus
    z = 2**M * u - 5
    n, rem = divmod(2**L * z - b, 3**a)
    require(
        rem == 0 and n >= N0 and ((n - N0) % PERIOD == 0),
        'rem == 0 and n >= N0 and ((n - N0) % PERIOD == 0)',
    )
    row = replay(n, code)
    require(
        row['z'] == z and row['minimum_rank'] == n + 1,
        "row['z'] == z and row['minimum_rank'] == n + 1",
    )
    require(
        v2(z + 5) == M and v3(z + 61) == 7 * p and u % 3,
        'v2(z + 5) == M and v3(z + 61) == 7 * p and u % 3',
    )
    x, y = (word(z, 3 * q)[3], word(z + 6, 2 * q)[3])
    require(x == 2**r * 3 ** (2 * q) * u - 5, 'x == 2 ** r * 3 ** (2 * q) * u - 5')
    require(y == 2 ** (q + r) * 3**q * u + 1, 'y == 2 ** (q + r) * 3 ** q * u + 1')
    require(v3(x + 1) == 0, 'v3(x + 1) == 0')
    if r == 1:
        require(v2(x + 1) == 1, 'v2(x + 1) == 1')
        target = 3 ** (2 * q + 1) * u - 7
    elif r == 2:
        J = 2 + v2(3 ** (2 * q) * u - 1)
        target = 3**J * ((3 ** (2 * q) * u - 1) // 2 ** (J - 2)) - 1
    else:
        require(v2(x + 1) == 2, 'v2(x + 1) == 2')
        target = 3 ** (2 * q + 2) * u - 5
    require(
        Q(*pi(x)) == pi(target // 2 ** v2(target)),
        'Q(*pi(x)) == pi(target // 2 ** v2(target))',
    )
    require(q_clock(n, pi(x)) == 19 + 2 * p + q, 'q_clock(n, pi(x)) == 19 + 2 * p + q')
    R = n + 1
    yD = word(n, 67)[3]
    require(6 * R < yD + 61 < 7 * R, '6 * R < yD + 61 < 7 * R')
    require(2 ** (11 * p) < R, '2 ** (11 * p) < R')
    cost = 19 + 2 * p + q
    require(2 ** (25 * (cost - 20)) < R**13, '2 ** (25 * (cost - 20)) < R ** 13')
    rr = v2(x + 5)
    qq, rem = divmod(v3(x + 5), 2)
    require(rem == 0 and (rr, qq) == (r, q), 'rem == 0 and (rr, qq) == (r, q)')
    uu = (x + 5) // (2**rr * 3 ** (2 * qq))
    zz = 2 ** (3 * qq + rr) * uu - 5
    pp, rem = divmod(v3(zz + 61), 7)
    require(
        rem == 0 and (pp, uu, zz) == (p, u, z), 'rem == 0 and (pp, uu, zz) == (p, u, z)'
    )
    W2 = word(N0, 53)[0] + RET['D']['U'] + RET['P']['U'] * pp
    aa, bb, LL = affine(W2)
    nn, rem = divmod(2**LL * zz - bb, 3**aa)
    require(rem == 0 and nn == n, 'rem == 0 and nn == n')
    if r == 1:
        require(pi(n)[0] == 2 and pi(x)[0] == 1, 'pi(n)[0] == 2 and pi(x)[0] == 1')
        ratio = 2 * F(rank(x), R) ** 2
        require(ratio > 50 * F(9, 8) ** (2 * q), 'ratio > 50 * F(9, 8) ** (2 * q)')
    else:
        ratio = None
    return dict(
        p=p,
        q=q,
        r=r,
        n=str(n),
        u=str(u),
        z=str(z),
        X=str(x),
        Y=str(y),
        original_rank=str(R),
        boundary_rank=str(rank(x)),
        prefix_Q_cost=cost,
        original_to_boundary_weight_ratio=str(ratio),
        original_bits=n.bit_length(),
        source_literal=L + 3 * q,
        companion_literal=L - 2 + 2 * q,
        next_source_Q=list(Q(*pi(x))),
    )


def run_suite():
    alpha = F(3**44, 2**67)
    z_base = word(N0, 53)[3]
    y_plus_base = F(6561 * z_base + 11185, 2**14) + 61
    require(6 < alpha < 7, '6 < alpha < 7')
    require(
        6 * (N0 + 1) < y_plus_base < 7 * (N0 + 1),
        '6 * (N0 + 1) < y_plus_base < 7 * (N0 + 1)',
    )
    rows = [saturation(p, K) for p in (1, 2, 14, 40) for K in (15, 40, 80)]
    repairs = [
        one_burst_repair(r) for r in rows if r['p'] in (1, 2, 14) and r['K'] in (15, 40)
    ]
    for row in rows:
        del row['heads']
        for key in ('n', 'm', 'R', 'z', 'y', 'smallest_head_rank'):
            row[key] = str(row[key])
    windows = [shadow_window(p, q) for p in (1, 14) for q in (5, 20, 100)]
    nested = [
        shadow_then_climb(p, q, K)
        for p, q, K in (
            (1, 1, 4),
            (1, 8, 40),
            (1, 40, 80),
            (14, 1, 15),
            (14, 20, 40),
            (14, 100, 80),
        )
    ]
    boundaries = [
        boundary_source(p, q, r)
        for p in (1, 14)
        for q in (5, 20, 100)
        for r in (1, 2, 3)
    ]
    require(3**700 < 2**1111, '3 ** 700 < 2 ** 1111')
    result = dict(
        cycle_head_saturation=rows,
        one_burst_repair=repairs,
        quotient_shadow_windows=windows,
        shadow_then_climb=nested,
        complete_boundary_parameterization=boundaries,
    )
    return result
