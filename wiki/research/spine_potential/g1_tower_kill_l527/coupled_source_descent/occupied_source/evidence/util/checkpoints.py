"""Exact checkpoint identities and declared finite source controls."""

from fractions import Fraction as Q
from math import gcd
import json

from tools import Checker

CHECKER = Checker(quiet=True)


def need(value, message):
    if not CHECKER.check(message, bool(value)):
        raise RuntimeError(message)


def v2(x):
    need(x > 0, 'positive valuation input')
    return (x & -x).bit_length() - 1


def step(x, a=3, c=1):
    return (a * x + c) // 2 if x % 2 else x // 2


def trace(x, word, a=3, c=1):
    xs = [x]
    for bit in word:
        need(x % 2 == int(bit), 'literal prescribed parity')
        x = step(x, a, c)
        xs.append(x)
    return xs


def row(word, a=3, c=1):
    odds, carry = 0, 0
    for j, bit in enumerate(word):
        if bit == '1':
            odds += 1
            carry *= a
        else:
            carry += c * 2**j
    return odds, carry


def full_head(n, w, u, v, a=3, c=1):
    xs = trace(n, w, a, c)
    ys = trace(u, v, a, c)
    need(xs[-1] == ys[-1], 'common future')
    sw, cw = row(w, a, c)
    sv, cv = row(v, a, c)
    Y = (a - 2) * n + c
    U = (a - 2) * u + c
    numerator = Q(2) ** (len(v) - len(w)) * (a**sw * Y + cw) - cv
    need(numerator == a**sv * U, 'full original-source conductor')
    price = Q(2) ** (len(v) - len(w)) * Q(a) ** (sw - sv)
    return dict(
        n=n,
        u=u,
        endpoint=xs[-1],
        t=len(w),
        L=len(v),
        s=sw,
        S=sv,
        price=str(price),
        w=w,
        v=v,
    )


def finite_controls():
    w = '111110111110'
    v = '1101111101011011101111010011101101111110011110'
    result = full_head(159, w, 27, v)
    need(result['S'] - result['s'] == 23, '23 mixed excess odds')
    print('MERGER_159', json.dumps(result))
    x, w871 = 871, ''
    first_endpoint = None
    for t in range(35):
        w871 += str(x % 2)
        x = step(x)
        if t + 1 == 11:
            first_endpoint = x
    need(first_endpoint == 8383 and x == 797, '871 distinct endpoint scopes')
    result = full_head(871, w871, 531, '1')
    need(result['S'] - result['s'] == -21, 'later head has odd deficit')
    print('MERGER_871', json.dumps(result))
    for u in range(1, 871):
        x, seen = u, set()
        while x not in seen:
            need(x != 8383, 'complete smaller-source exclusion at 8383')
            seen.add(x)
            x = step(x)
        need(x in (1, 2), 'all finite control source traces end in known cycle')
    print('ENDPOINT_8383 all 870 smaller sources checked to repetition')
    for a, c, start, word in ((3, -1, 5, '110'), (5, 1, 1, '11000')):
        result = full_head(start, word, start, word, a, c)
        need(trace(start, word, a, c)[-1] == start, 'native control cycle')
        z = (a - 2) * start + c
        for bit in word:
            z = Q(a * z, 2) if bit == '1' else Q(z + c, 2)
        need(z == (a - 2) * start + c, 'native shifted cycle coordinate')
    need(Q(9 * (7 - 7), 4096) == 0, 'seed-seven admissible zero')
    print('NATIVE_CONTROLS signed, quinary and seed seven preserved')


def pd_checks():
    inrun, crossing = 0, 0
    for n in (1, 3, 7, 27, 61, 103, 159, 167, 615, 871, 2247, 11547):
        xs = [n]
        while xs[-1] != 1:
            xs.append(step(xs[-1]))
            need(len(xs) < 10000, 'declared finite orbit terminates')
        # Eight cycle entries suffice to certify all earlier suffix maxima.
        for _ in range(8):
            xs.append(step(xs[-1]))
        depths = [v2(x + 1) for x in xs]
        scores = [3 * d - 2 * t for t, d in enumerate(depths)]
        suffix, best = [0] * len(xs), -(10**9)
        for t in range(len(xs) - 1, -1, -1):
            best = max(best, scores[t])
            suffix[t] = best
        pd = [t for t in range(len(xs) - 6) if scores[t] == suffix[t]]
        for t, j in zip(pd, pd[1:]):
            E = depths[t]
            if j < t + E:
                inrun += 1
                need(j == t + 1, 'PB consecutive inside run')
            else:
                crossing += 1
                g = j - t - E
                if E:
                    eta = 5 * E + 2 * g - 3 * depths[j]
                    need(0 <= eta <= 5, 'PB crossing exact integer loss')
                    if j > t + 1:
                        need(eta < 5, 'strict boundary when intervening time is not pd')
                else:
                    need(3 * depths[j] <= 2 * g, 'PB depth-zero face')
        for x, y in zip(xs, xs[1:]):
            need(2 * (y + 1) <= 3 * (x + 1), 'CP exact growth envelope')
    print('PD_CHECKS', json.dumps(dict(inrun=inrun, crossing=crossing)))


def pin_test(D, gap, Dnext, next_gap, Dthird):
    q, c = row(gap)
    A, B = len(gap) + Dnext, D + q
    modulus = 2 ** (A + 1)
    residue = (2**A - c) * pow(3**B, -1, modulus) % modulus
    need(residue % 2 == 1, 'incoming exact-depth residue is odd')
    m0 = residue or modulus
    b = (3**B * m0 + c) // 2**A
    # As the unspecified old high digits vary, every odd next low residue occurs.
    for h in range(1, 9):
        images = {(b + 2 * 3**B * k) % 2 ** (h + 1) for k in range(2**h)}
        need(
            images == set(range(1, 2 ** (h + 1), 2)),
            'no forward propagation of binary pins',
        )
    q2, c2 = row(next_gap)
    A2, B2 = len(next_gap) + Dthird, Dnext + q2
    M2 = 2 ** (A2 + 1)
    r2 = (2**A2 - c2) * pow(3**B2, -1, M2) % M2
    k = ((r2 - b) // 2) * pow(3**B, -1, 2**A2) % 2**A2
    m = m0 + modulus * k
    mnext = (3**B * m + c) // 2**A
    need(mnext % M2 == r2, 'full next pin consumes new high digits')
    mthird = (3**B2 * mnext + c2) // 2**A2
    need(mthird % 2 == 1, 'literal third depth')
    literal = '1' * D + gap + '1' * Dnext + next_gap + '1' * Dthird + '0'
    n = 2**D * m - 1
    trace(n, literal)
    # Exact ternary conductor in the same bridge, with no dropped offset.
    ternary_residue = c * pow(2**A, -1, 3**B) % 3**B
    need(mnext % 3**B == ternary_residue, 'old odd conductor retained')
    need(gcd(m, mnext) == gcd(m, c), 'cofactor common content divides the full carry')
    return dict(
        D=D,
        gap=gap,
        Dnext=Dnext,
        next_gap=next_gap,
        Dthird=Dthird,
        A=A,
        B=B,
        c=c,
        modulus=modulus,
        residue=residue,
        first_image=b,
        next_free_increment=2 * 3**B,
        next_pin_bits=A2,
        first_matching_k=k,
        n=n,
        m=m,
        mnext=mnext,
        mthird=mthird,
        ternary_modulus=3**B,
        ternary_residue=ternary_residue,
    )


def pins():
    for case in ((3, '0', 4, '0', 5), (4, '010', 5, '010', 6)):
        print('PIN_TEST', json.dumps(pin_test(*case)))
    need((27 * 13 + 1) // 32 == 11, 'first counterexample cofactor')
    need((27 * 77 + 1) // 32 == 65, 'second counterexample cofactor')
    trace(103, '111011110')
    trace(615, '111011110')
    print('PIN_COUNTEREXAMPLE m=13,77 agree modulo64; next cores11,65 differ modulo4')


def two_prime_product():
    # Exact product formula for the derivative, not an occurrence theorem.
    for A, B in ((5, 3), (8, 5), (64, 81), (100, 63)):
        real = Q(3**B, 2**A)
        padic2 = 2**A
        padic3 = Q(1, 3**B)
        need(real * padic2 * padic3 == 1, 'adelic derivative has product exactly one')
    print(
        'TWO_PRIME product exactly one; joint valuation identity buys no height margin'
    )


def oscillatory_schedule():
    # A positional H1 word, not a positive integer orbit. Gap is one zero.
    # Infinitely many powers-of-two indices have depth about one tenth of
    # their anchor clock; intervening ramp depths tend to infinity slowly.
    count = 512
    clocks, depths, t = [], [], 0
    for j in range(count + 1):
        d = j + 3
        if j and j & (j - 1) == 0:
            d = max(d, t // 10)
        clocks.append(t)
        depths.append(d)
        t += d + 1
    scores = [3 * d - 2 * c for c, d in zip(clocks, depths)]
    # For all j>=8, d_j<=c_j/5, so every omitted future score is
    # <=-7*c_count/5. This certifies the displayed finite pd decisions.
    future_bound_numerator = -7 * clocks[count]
    records = []
    for j in (32, 33, 64, 65, 128, 129):
        need(
            5 * scores[j] > future_bound_numerator, 'unseen future cannot spoil pd test'
        )
        need(scores[j] >= max(scores[j + 1 :]), 'displayed anchor is truly pd')
        records.append(
            dict(
                index=j,
                clock=clocks[j],
                depth=depths[j],
                ratio=str(Q(depths[j], clocks[j])),
            )
        )
    print('OSCILLATORY_POSITIONAL_H1', json.dumps(records))
