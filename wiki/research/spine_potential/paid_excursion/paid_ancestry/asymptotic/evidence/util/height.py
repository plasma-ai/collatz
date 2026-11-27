"""Exact finite dual-height, width, and relaxed-shadow constructions.

All infinite statements are in the corresponding claim proofs. These
functions check finite instances and fail explicitly under python -O.
"""

from fractions import Fraction as F
from itertools import product
COUNT = 0


def need(ok, message):
    global COUNT
    COUNT += 1
    if not ok:
        raise RuntimeError(message)


def vp(n, p):
    n = abs(n)
    if not n:
        raise ValueError('valuation of zero')
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def trace(m, horizon, multiplier=3, sign=1):
    xs, ls, os = [m], [F(1)], [0]
    sigma = None
    for u in range(horizon):
        odd = xs[-1] % 2
        xs.append((multiplier * xs[-1] + sign) // 2 if odd else xs[-1] // 2)
        os.append(os[-1] + odd)
        ls.append(F(multiplier ** os[-1], 2 ** (u + 1)))
        if sigma is None and ls[-1] < 1:
            sigma = u + 1
    return xs, ls, os, sigma


def primitive_count(ls, end):
    best = None
    count = 0
    for u in range(end, 0, -1):
        if best is None or ls[u] < best:
            best = ls[u]
            count += 1
    return count


def finite_shadow(case):
    m, horizon = case['m'], case['H']
    xs, ls, os, sigma = trace(m, horizon)
    live_end = min(horizon, sigma - 1 if sigma is not None else horizon)
    aligned = [u for u in range(live_end + 1) if u % 4 == 0]
    optimum = max(ls[u] / (u + 1) for u in aligned)
    need(str(optimum) == case['optimum'], ('original optimum', m, horizon))
    # An odd terminal guarantees that all native halving runs in the prefix
    # have completed. The following all-odd symbolic tail has theta=1.
    end = max(u for u in range(live_end + 1) if xs[u] % 2)
    gamma = F(xs[end] + 1) / ls[end]
    theta = [gamma * ls[u] - xs[u] for u in range(end + 1)]
    need(theta[-1] == 1 and min(theta) >= 1, ('positive shadow', m, horizon))
    first_odd = next(u for u in range(end + 1) if xs[u] % 2)
    products = []
    for u in range(end + 1):
        if u < end:
            expected = (3 * theta[u] - 1) / 2 if xs[u] % 2 else theta[u] / 2
            need(theta[u + 1] == expected, ('dual branch', m, u))
        a, b = 2 ** u * xs[u], 3 ** os[u]
        adelic = abs(F(a) - gamma * b) * b / (
            2 ** (vp(a, 2) + vp(b, 2)) * 3 ** (vp(a, 3) + vp(b, 3)))
        closed = theta[u] / (2 ** vp(xs[u], 2) * 3 ** vp(xs[u], 3))
        need(adelic == closed, ('full product', m, u))
        if u > first_odd:
            need(xs[u] % 3 != 0 and closed >= 1, ('native product floor', m, u))
            products.append(closed)
    # The symbolic tail is emphatically not an infinite native continuation.
    r = vp(xs[end] + 1, 2)
    last_native = F(3, 2) ** r * (xs[end] + 1) - 1
    wrong_next = (3 * last_native + 1) / 2
    need(last_native.denominator == 1 and last_native % 2 == 0,
         ('last all-odd native state', m, horizon))
    need(wrong_next.denominator == 2, ('guard failure is retained', m, horizon))
    return dict(m=m, H=horizon, live_end=live_end, terminal_odd=end,
                optimum=str(optimum), gamma=str(gamma),
                shadow_max=str(max(theta)), product_min=str(min(products)) if products else None,
                all_odd_native_length=r, first_wrong_input_time=end + r)


def stress(m):
    x, p, q, odd = m, 1, 1, 0
    xs, ls = [x], [F(1)]
    maxbits = x.bit_length()
    for t in range(1, 6001):
        if x % 2:
            x = (3 * x + 1) // 2
            p *= 3
            odd += 1
        else:
            x //= 2
        q *= 2
        xs.append(x)
        ls.append(F(p, q))
        maxbits = max(maxbits, x.bit_length())
        if p < q:
            break
    else:
        raise RuntimeError(('stress cap', m))
    rank_ratios = [(F(8, 5) ** primitive_count(ls, u) / (xs[u] + 1), u)
                   for u in range(t)]
    ratio, at = max(rank_ratios)
    return dict(m=m, sigma=t, max_state_bits=maxbits, own_rank_price_ratio=str(ratio), at=at)


def least_carry_source(p, q, digits):
    # q^L v_L = p^L v_0 + B, with full prescribed carry and no source reset.
    P, Q, B = 1, 1, 0
    for e in digits:
        B = p * B + e * Q
        P *= p
        Q *= q
    v = (-B * pow(P, -1, Q)) % Q
    if not v:
        v = Q
    states = [v]
    for e in digits:
        need((p * states[-1] + e) % q == 0, ('carry admission', p, q, e))
        states.append((p * states[-1] + e) // q)
        need(states[-1] > states[-2], ('positive ceiling growth', p, q))
    return states


def parity_block(x, word):
    for b in word:
        need(x % 2 == int(b), ('literal native block', word, x))
        x = (3 * x + 1) // 2 if b == '1' else x // 2
    return x


def width_tests(p, q, length):
    d = p - q
    # This contains both forced near-extrema of the signed torus arc.
    k = length
    digits = [0] + [1] * k + [1] + [0] * k
    states = least_carry_source(p, q, digits)
    tails = [F(0)] * (len(digits) + 1)
    for i in range(len(digits) - 1, -1, -1):
        tails[i] = (digits[i] + q * tails[i + 1]) / p
    xi = states[0] + tails[0]
    signed = [(d * tails[i] - digits[i]) / q for i in range(len(digits))]
    for i in range(len(digits)):
        need(-F(1, p) <= signed[i] <= F(1, p), ('signed arc', p, i))
        v = F(d, q) * xi * F(p, q) ** i
        need((v - signed[i]).denominator == 1, ('actual torus identity', p, i))
    separation_lower = F(2, p) * (1 - F(q, p) ** k)
    need(signed[0] - signed[k + 1] >= separation_lower,
         ('two extrema in same source', p, q, k))
    # d*S_tail in [0,1] allows both intervals, uniformly over every possible
    # future restricted tail. For k large they cannot fit an arc of width 1/p.
    if 2 * q ** k < p ** k:
        need(separation_lower > F(1, p), ('no finite width halving', p, q, k))
    if (p, q) == (9, 8):
        native = 2 * states[0] - 5
        for i, e in enumerate(digits):
            native = parity_block(native, '110' if e == 0 else '101')
            need(native == 2 * states[i + 1] - 5, ('9/8 native endpoint', i))
    elif (p, q) == (2187, 2048):
        native = 128 * states[0] - 17
        for i, e in enumerate(digits):
            native = parity_block(native, '11110111000' if e == 0 else '11110110100')
            need(native == 128 * states[i + 1] - 17, ('2187/2048 native endpoint', i))
    return dict(p=p, q=q, k=k, source=str(states[0]), source_bits=states[0].bit_length(),
                length=len(digits), positive_extreme=str(signed[0]),
                negative_extreme=str(signed[k + 1]),
                separation_lower=str(separation_lower),
                exceeds_one_over_p=separation_lower > F(1, p))


def all_short_patterns(p, q, cap=8):
    total = 0
    for k in range(1, cap + 1):
        residues = set()
        for digits in product((0, 1), repeat=k):
            states = least_carry_source(p, q, digits)
            residues.add(states[0] % (q ** k))
            total += 1
        need(len(residues) == 2 ** k, ('all finite carry patterns', p, q, k))
    return dict(p=p, q=q, max_length=cap, patterns=total)


def universal_width_countercontrol():
    # The complete positive ceiling orbit for 3/2 always has digits 0 or 1.
    # Bounds on its real tail, rather than numerical guesses for the limit.
    v, states, digits = 1, [1], []
    for _ in range(160):
        nxt = (3 * v + 1) // 2
        e = 2 * nxt - 3 * v
        need(e in (0, 1), 'full 3/2 ceiling alphabet')
        digits.append(e)
        states.append(nxt)
        v = nxt
    lo = F(states[-1]) * F(2, 3) ** len(digits)
    hi = F(states[-1] + 1) * F(2, 3) ** len(digits)
    return dict(p=3, q=2, v0=1, first_states=states[:12],
                xi_lower=str(lo), xi_upper=str(hi),
                symbolic_arc='[-1/3,1/3] modulo 1, all times')


def ge_width_tests(k):
    p, q, d = 243, 128, 115
    digits = [0] + [1] * k + [1] + [0] * k
    states = least_carry_source(p, q, [-8-e for e in digits])
    tails = [F(0)] * (len(digits) + 1)
    for i in range(len(digits) - 1, -1, -1):
        tails[i] = (digits[i] + q * tails[i + 1]) / p
    xi = states[0] - F(8, d) - tails[0]
    signed = [(digits[i] - d * tails[i]) / q for i in range(len(digits))]
    native = 36 * states[0] - 5
    shifted_products = []
    for i, e in enumerate(digits):
        need(-F(1, p) <= signed[i] <= F(1, p), ('GE signed arc', i))
        power = F(d, q) * xi * F(p, q) ** i
        need((power - signed[i]).denominator == 1, ('GE torus identity', i))
        theta = 5 - 36 * (F(8, d) + tails[i])
        need(native + theta == 36 * xi * F(p, q) ** i, ('GE dual identity', i))
        shifted = (theta - 1) / (2 ** vp(native + 1, 2) * 3 ** vp(native + 1, 3))
        need(F(17, 115) <= shifted <= F(43, 115), ('GE shifted product floor', i))
        shifted_products.append(shifted)
        native = parity_block(native, '1101110' if e == 0 else '1110110')
        need(native == 36 * states[i + 1] - 5, ('GE native endpoint', i))
    separation = signed[k + 1] - signed[0]
    lower = F(2, p) * (1 - F(q, p) ** k)
    need(separation >= lower > F(1, p), ('GE no finite width halving', k))
    return dict(p=p, q=q, k=k, source=str(36 * states[0] - 5),
                source_bits=(36 * states[0] - 5).bit_length(),
                separation_lower=str(lower), shifted_product_min=str(min(shifted_products)))


def five_control(m, horizon=48):
    xs, ls, os, _ = trace(m, horizon, multiplier=5)
    end = max(u for u in range(horizon + 1) if xs[u] % 2)
    gamma = (xs[end] + F(1, 3)) / ls[end]
    theta = [gamma * ls[u] - xs[u] for u in range(end + 1)]
    need(min(theta) >= F(1, 3), ('native five lower shadow', m))
    products = []
    for u in range(1, end + 1):
        closed = theta[u] / (2 ** vp(xs[u], 2) * 5 ** vp(xs[u], 5))
        need(xs[u] % 5 != 0 and closed >= F(1, 3), ('native five full product', m, u))
        products.append(closed)
    return dict(m=m, horizon=end, shadow_floor='1/3', product_min=str(min(products)))


def relaxed_unbounded_shadow(stages=10):
    # Prescribed branches. Deliberately does not pass the native parity guard
    # at fixed original 27. The finite-Gamma proof is in L9028.
    global_l = F(1)
    total_shift = F(28)
    rows = []
    time = 0
    x = F(27)
    states = [x]
    for j in range(1, stages + 1):
        for _ in range(4 * j):
            global_l *= F(3, 2)
            x = (3 * x + 1) / 2
            states.append(x)
            time += 1
        base = global_l
        local_l = F(1)
        zeros, tail_lower = 0, F(0)
        for _ in range(2 ** j):
            need(1 <= local_l < 3, ('balanced strip', j))
            if local_l < 2:
                local_l *= F(3, 2)
                x = (3 * x + 1) / 2
            else:
                tail_lower += 1 / local_l
                total_shift += 1 / (base * local_l)
                zeros += 1
                local_l /= 2
                x /= 2
            time += 1
            states.append(x)
        global_l = base * local_l
        need((x + 1) / global_l == total_shift, ('relaxed full carry', j))
        need(3 * zeros > 2 ** j - 3, ('many even letters', j))
        need(1 + tail_lower >= 1 + F(zeros, 3), ('unbounded shadow lower', j))
        rows.append(dict(stage=j, length=2 ** j, zeros=zeros,
                         theta_lower=str(1 + tail_lower),
                         coarse_lower=str(1 + F(zeros, 3)),
                         time=time, lambda_floor_bits=base.numerator.bit_length() - base.denominator.bit_length()))
    need((F(3, 2) ** 2 * 28 - 1) == 62, 'native guard fails before third odd')
    need(all(states[u].denominator == 2 ** (u - 2) for u in range(3, len(states))),
         'strictly growing denominators after the first wrong branch')
    need(len(set(states)) == len(states), 'relaxed states are distinct')
    for count, value in enumerate(sorted(states), start=1):
        need(count * count <= 36 * value, ('finite sqrt census', count))
    majorant = F(32, 81) / (1 - F(512, 6561))
    need(total_shift - 28 <= majorant < 1, 'infinite geometric carry majorant')
    return dict(stages=rows, fixed_positive_original=27, first_wrong_input_time=2,
                states=len(states), census='N(X) <= 6 sqrt(X) for X>=27; 0 below27',
                gamma_increment_majorant=str(majorant),
                finite_gamma_upper='28 + sum_(j>=1) 2^j/(3/2)^(2j(j+1)) < 29')


def ge_shifted_product():
    # Hypothetical infinite native GE at a normalized block boundary:
    # x=36v-5, S in [8/115,9/115], theta=5-36S.
    # v=88 or19 mod128; v2(x+1) is respectively2 or3, v3(x+1)=0.
    lo, hi = F(136, 115), F(172, 115)  # theta-1
    for v, a in [(88, 2), (19, 3)]:
        x = 36 * v - 5
        need(vp(x + 1, 2) == a and vp(x + 1, 3) == 0, ('GE valuations', v))
    need(lo / 8 == F(17, 115) and hi / 4 == F(43, 115), 'GE product bounds')
    return dict(shifted_product_lower='17/115', shifted_product_upper='43/115')
