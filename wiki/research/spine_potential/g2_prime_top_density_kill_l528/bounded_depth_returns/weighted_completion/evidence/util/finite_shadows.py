"""Exact first tests for the finite-shadow repair; no asymptotic inference.

All trajectories used for global pd labels are run to the 1,2 cycle.
Rational-cycle lifts have different positive seeds as the word length grows.
No subprocess, unbounded trajectory, or external source is used.
"""

from __future__ import annotations

import random
from fractions import Fraction as F
from math import gcd, log2


def need(ok, msg):
    if not ok:
        raise AssertionError(msg)


def v2(n):
    need(n != 0, 'finite valuation')
    return (abs(n) & -abs(n)).bit_length() - 1


def complete(x0):
    xs = [x0]
    for _ in range(100000):
        if xs[-1] == 1:
            break
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x % 2 else x // 2)
    need(xs[-1] == 1, 'completed trajectory for global pd labels')
    xs += [2, 1, 2, 1, 2, 1]
    z = [x + 1 for x in xs]
    O, E, ell = ([0], [0], [])
    for t, x in enumerate(xs[:-1]):
        O.append(O[-1] + x % 2)
        E.append(3 * E[-1] if x % 2 else E[-1] + 2**t)
    a = 0
    for t in range(len(z)):
        need(2**t * z[t] == 3 ** O[t] * z[0] + E[t], 'complete original prefix')
        w = 3 ** O[t] + E[t]
        while 3 ** (a + 1) * 2**t <= w:
            a += 1
        while a and 3**a * 2**t > w:
            a -= 1
        ell.append(a)
    scores = [3 * v2(q) - 2 * t for t, q in enumerate(z)]
    best = -(10**20)
    pd = set()
    for t in range(len(z) - 1, -1, -1):
        if scores[t] >= best:
            pd.add(t)
            best = scores[t]
    return dict(xs=xs, z=z, O=O, E=E, ell=ell, pd=pd)


def tail(ob, t, N):
    return F(3 ** ob['O'][t], 2**t) * (
        F(ob['E'][N], 3 ** ob['O'][N]) - F(ob['E'][t], 3 ** ob['O'][t])
    )


def transport(word):
    p, e = (1, 0)
    for t, odd in enumerate(word):
        if odd:
            p *= 3
            e *= 3
        else:
            e += 2**t
    return (p, 2 ** len(word), e)


def phase_centers(word, a, b):
    q = -F(a, b)
    out = []
    for e in word:
        need(q.denominator % 2 == 1, 'odd denominator')
        odd = (q.numerator - q.denominator) % 2
        need(odd == e, 'rational center has claimed original branch')
        out.append(-q)
        q = (3 * q if e else q + 1) / 2
    need(q == -F(a, b), 'rational cycle closes')
    return out


def rational_lift(word_text, repeats):
    word = [int(c) for c in word_text]
    p, q, e = transport(word)
    need(p > q and e > 0, 'expanding block with positive deposit')
    d = gcd(e, p - q)
    a, b = (e // d, (p - q) // d)
    centers = phase_centers(word, a, b)
    L = repeats * len(word)
    z0 = -a * pow(b, -1, 2**L) % 2**L
    if z0 < 2:
        z0 += 2**L
    C = (b * z0 + a) // 2**L
    need(b * z0 + a == C * 2**L, 'full primitive center pair')
    ob = complete(z0 - 1)
    need(len(ob['z']) > L, 'specified prefix exists')
    for t in range(L):
        need(ob['xs'][t] % 2 == word[t % len(word)], 'positive prefix realization')
        c = centers[t % len(word)]
        need(
            F(ob['z'][t]) + c == F(C * 2 ** (L - t) * 3 ** ob['O'][t], b),
            'rational-center exact conjugacy',
        )
    records = []
    for h in (0, 3, 6):
        counts = dict(
            refinement=h,
            tested=0,
            pd=0,
            shallow_pd=0,
            events=0,
            first_time=None,
            last_time=None,
            min_relative_margin=None,
        )
        margins = []
        for t in range(L):
            J = ob['ell'][t] - h
            c = centers[t % len(word)]
            if J < 1 or c.numerator >= 3**J:
                continue
            M = 3**J
            f = tail(ob, t, L)
            r = ob['z'][t] % M
            need(0 <= f < c, 'finite-horizon tail below negative center')
            need(
                (b * ob['z'][t] + c.numerator) % M == 0,
                '3-adic negative center congruence',
            )
            k = (b * r + c.numerator) // M
            need(b * r + c.numerator == k * M, 'center residue cell')
            if b > 1:
                need(1 <= k <= b - 1, 'nonintegral center misses boundary cell')
                need(F(M - r) - f > F(M, b), 'uniform fractional boundary margin')
            else:
                need(k == 1, 'integral center is a boundary cell')
            need(r + f < M, 'finite-horizon bank is event free')
            counts['tested'] += 1
            counts['pd'] += int(t in ob['pd'])
            counts['shallow_pd'] += int(t in ob['pd'] and v2(ob['z'][t]) <= 2)
            counts['first_time'] = (
                t if counts['first_time'] is None else counts['first_time']
            )
            counts['last_time'] = t
            margins.append((F(M - r) - f) / M)
        if margins:
            counts['min_relative_margin'] = str(min(margins))
        records.append(counts)
    prec = v2(b * z0 + a)
    sig = prec - log2(a + b)
    need(2**prec <= z0 * (a + b), 'same-index positive-seed ceiling')
    return dict(
        word=word_text,
        repeats=repeats,
        prefix_length=L,
        seed=str(z0 - 1),
        seed_bits=z0.bit_length(),
        primitive_pair=[b, a],
        center=str(-F(a, b)),
        multiplier_C=C,
        certificate_precision=prec,
        certificate_surplus=sig,
        deficit_to_seed_log=log2(z0) - sig,
        whole_orbit_steps=len(ob['xs']) - 7,
        max_prefix_level=max(ob['ell'][:L]),
        records=records,
    )


def horizon_switch():
    ob = complete(5)
    vals = []
    for N in (2, 3):
        f = tail(ob, 0, N)
        vals.append(
            dict(
                horizon=N,
                actual_quotient=ob['z'][0],
                tail=str(f),
                shadow_quotient=(F(ob['z'][0]) + f).__floor__(),
                event=f >= 1,
            )
        )
    need(
        not vals[0]['event'] and vals[1]['event'],
        'horizon changes event label, not datum',
    )
    ob = complete(1980976057694848447)
    W = sorted({t + s for t in range(374, 384) for s in range(6)})
    h = 6

    def ev(N):
        return [
            j
            for j in W
            if ob['z'][j] % 3 ** (ob['ell'][j] - h) + tail(ob, j, N)
            >= 3 ** (ob['ell'][j] - h)
        ]

    need(not ev(max(W)), 'retained bank clean at minimal horizon')
    first = next(N for N in range(max(W) + 1, len(ob['z'])) if ev(N))
    return dict(
        small=vals,
        retained=dict(
            times=W,
            refinement=h,
            minimal_horizon=max(W),
            first_event_horizon=first,
            first_events=ev(first),
        ),
    )


def controls():
    x, xp = (1, 3)
    need(2 * (xp + 1) != 5 * (x + 1), 'naive quinary coordinate fails')
    need(2 * (3 * xp + 1) == 5 * (3 * x + 1), 'Z=3x+1 repairs quinary odd branch')
    x, xp = (6, 3)
    need(2 * (3 * xp + 1) == 3 * x + 1 + 1, 'quinary even branch')
    z, f_finite, M = (-4, F(4, 9), 27)
    need(z % M + f_finite < M, 'negative -5 cycle finite horizon 3 is clean')
    need(z % M + 4 == M, 'negative -5 cycle infinite horizon is an event')
    need(0 % M + 0 < M, 'negative -1 fixed point is not an event')
    value, P, E = (4, 1, 0)
    for t in range(1, 81):
        digit = -243 * value % 128
        value = (243 * value + digit) // 128
        P, E = (243 * P, 243 * E + 128 ** (t - 1) * digit)
        B = E - 128**t * value
        g = gcd(P, B)
        need((P // g, B // g) == (1, -4), 'full-digit primitive zero line')
        need(P * 4 + B == 0, 'zero evaluation cannot be consumed')
    P, Q, e0, e1 = (243, 128, 172, 136)
    E2 = P * e0 + Q * e1
    z0 = -E2 * pow(P * P, -1, Q * Q) % (Q * Q)
    z1, z2 = ((P * z0 + e0) // Q, (P * P * z0 + E2) // (Q * Q))
    need(
        Q * z1 == P * z0 + e0 and Q * z2 == P * z1 + e1,
        'two legal integral macro transports',
    )
    gamma = (P, -P - Q, Q)
    A = gamma[0] * Q * Q + gamma[1] * P * Q + gamma[2] * P * P
    B = gamma[1] * e0 * Q + gamma[2] * E2
    N = gamma[0] * z0 + gamma[1] * z1 + gamma[2] * z2
    need(A == 0 and e1 - e0 == N and (B == Q * Q * N), 'entire source filter')
    g = gcd(A, B)
    need((A // g, B // g) == (0, -1), 'source filter loses every precision bit')
    count = 0
    for z0 in (2, 6, 28, 123):
        for A in range(-8, 9):
            for B in range(-8, 9):
                V = A * z0 + B
                if not V:
                    continue
                g = gcd(A, B)
                a, b = (A // g, B // g)
                need(
                    2 ** v2(a * z0 + b) <= z0 * (abs(a) + abs(b)),
                    'universal, not shadow-specific consumer',
                )
                count += 1
    return dict(
        universal_consumer_cases=count,
        full_digit_zero_line_cases=80,
        source_filter_primitive=[0, -1],
        quinary_coordinate='Z=3x+1, Z == 1 mod 3',
        negative_cycle_finite_clean=True,
        negative_one_no_event=True,
    )


def binary_controls():
    from flint import fmpz_mat

    base = [1, 0, 1, 0, 0, 0]
    cyclic = [[base[(i + j) % 6] for j in range(6)] for i in range(6)]
    det = abs(int(fmpz_mat(cyclic).det()))
    H = fmpz_mat(cyclic + [[1] * 6]).hnf()
    idx = 1
    for i in range(6):
        idx *= abs(int(H[i, i]))
    need(
        det == 4 and idx == 2,
        'cyclic determinant and augmented target index are different',
    )
    need(
        all(
            -cyclic[0][j] - cyclic[2][j] + cyclic[4][j] + 2 * (j == 0) == 0
            for j in range(6)
        ),
        'least target multiplier two is attained',
    )
    period = None
    for mask in range(1, 32, 2):
        state, seen, word = (1, set(), [])
        while state not in seen:
            seen.add(state)
            word.append(state & 1)
            state = state >> 1 | (state & mask).bit_count() % 2 << 4
        if len(word) == 31 and state == 1:
            period = word
            break
    need(period is not None, 'retained order-five maximal period')
    rows = [[period[(i + j) % 31] for j in range(31)] for i in range(31)]
    need(
        all(
            sum((x * y for x, y in zip(rows[i], rows[j]))) == 8 * (1 + (i == j))
            for i in range(31)
            for j in range(31)
        ),
        'cyclic correlation 8(I+J)',
    )
    weights = [-r[0] for r in rows]
    need(
        all(
            sum((c * r[j] for c, r in zip(weights, rows))) + 8 * (j == 0) == -8
            for j in range(31)
        ),
        'least target multiplier eight is attained',
    )
    bits = [period[i % 31] for i in range(156)]
    rng = random.Random(415400 + 100 * 48 + 5)
    for i in range(144, 156):
        bits[i] = rng.randrange(2)
    old = [bits[i : i + 48] for i in range(97)]
    need(fmpz_mat(old + [[1] * 48]).rank() == 31, 'retained rank-31 span')
    need(
        all(r[6] == r[37] for r in old) and bits[108 + 6] != bits[108 + 37],
        'no nonzero target multiplier can repair the rank-31 rational defect',
    )
    return dict(
        cyclic_determinant=det,
        augmented_index=idx,
        cyclic_31_target=8,
        rank31_target_outside_span=True,
    )


def run():
    out = dict(
        horizon=horizon_switch(),
        controls=controls(),
        binary_controls=binary_controls(),
        rational_lifts=[],
    )
    for word, rr in [
        ('111100', (32, 64, 128)),
        ('1101110', (16, 32, 64)),
        ('1110110', (16, 32, 64)),
        ('110', (16, 32, 64)),
    ]:
        for r in rr:
            rec = rational_lift(word, r)
            out['rational_lifts'].append(rec)
    return out
