"""Exact paired rational cycles from disjoint periodic translation masks."""

from fractions import Fraction
from math import gcd, lcm, prod

PS = (16, 32, 64)
QS = (9, 27, 81)
CS = (0, 1, 5)
ODD_WORDS = ((2, 2), (1, 2, 2), (1, 1, 2, 2))


def require(predicate, message):
    if not predicate:
        raise ValueError(message)


def affine(word):
    p = q = 1
    tau = 0
    for block in word:
        p, q, tau = p * PS[block], q * QS[block], QS[block] * tau + CS[block] * p
    return p, q, tau


def primitive(word):
    n = len(word)
    return all(word != word[j:] + word[:j] for j in range(1, n) if n % j == 0)


def tall_macros():
    u = (2, 1) * 17 + (1,) * 7
    v = list(u)
    v[16], v[17] = v[17], v[16]
    return u, tuple(v)


def prefix_interval(word, low, high):
    lo, hi = low, high
    for block in word:
        low = (QS[block] * low + CS[block]) / PS[block]
        high = (QS[block] * high + CS[block]) / PS[block]
        lo, hi = min(lo, low), max(hi, high)
    return lo, hi


def construct(u, v, periods, native_replay):
    k = len(periods)
    require(k >= 2 and len(set(periods)) == k, 'distinct component periods')
    require(all(p > 1 and gcd(p, k) == 1 for p in periods), 'component domain')
    require(all(gcd(p, q) == 1 for j, p in enumerate(periods) for q in periods[j + 1:]),
            'pairwise coprimality')
    require(len(u) == len(v) and sorted(u) == sorted(v), 'macro counts')
    p, q, c = affine(u)
    pv, qv, cv = affine(v)
    require((pv, qv) == (p, q) and p > q and cv != c and min(c, cv) > 0,
            'distinct positive contracting macros')
    n = k * prod(periods)
    masks = [k * x for x in periods]
    bits = [sum(i % modulus == j for j, modulus in enumerate(masks)) for i in range(n)]
    require(set(bits) <= {0, 1} and primitive(bits), 'binary primitive mask')
    word = tuple(x for bit in bits for x in (v if bit else u))
    require(primitive(word), 'primitive block word')

    conductors = [p**m - q**m for m in masks]
    z = Fraction(c, p - q)
    for j, (m, conductor) in enumerate(zip(masks, conductors, strict=True)):
        z += Fraction((cv - c) * q**(m - 1 - j) * p**j, conductor)
    a, d = z.numerator, z.denominator
    conductor_lcm = lcm(*conductors)
    require(d > 1 and gcd(d, 6) == 1 and conductor_lcm % d == 0,
            'reduced common denominator')
    common_conductor = p**k - q**k
    require(conductor_lcm // d <= common_conductor * abs(cv - c),
            'residual cancellation bound')
    fixed = sorted((Fraction(c, p - q), Fraction(cv, p - q)))
    bounds = [prefix_interval(w, *fixed) for w in (u, v)]
    lo, hi = min(t[0] for t in bounds), max(t[1] for t in bounds)
    require(lo > 0 and fixed[0] <= z <= fixed[1], 'positive invariant interval')

    current = amin = amax = a
    block_checks = odd_checks = 0
    for bit in bits:
        macro = v if bit else u
        translation = cv if bit else c
        numerator = q * current + translation * d
        require(numerator % p == 0, 'macro integrality')
        following = numerator // p
        if native_replay:
            state = current
            for block in macro:
                numerator = QS[block] * state + CS[block] * d
                require(numerator % PS[block] == 0, 'block integrality')
                next_state = numerator // PS[block]
                x = 18 * state + d
                require(x % 2 == 1, 'odd numerator at block boundary')
                for exponent in ODD_WORDS[block]:
                    raw = 3 * x + d
                    require(raw % (1 << (exponent + 1)) == (1 << exponent),
                            'exact native odd exponent')
                    x = raw >> exponent
                    odd_checks += 1
                require(x == 18 * next_state + d, 'native-to-block identity')
                state = next_state
                amin, amax = min(amin, state), max(amax, state)
                block_checks += 1
            require(state == following, 'macro composition')
        else:
            amin, amax = min(amin, following), max(amax, following)
        current = following
    require(current == a, 'exact periodic return')
    require(Fraction(amin, d) >= lo and Fraction(amax, d) <= hi, 'all-phase bounds')
    r = n * u.count(2)
    y_bound = 17 * a + 5 * d
    require((5 * d)**2 < (1 << r), 'denominator counterexample')
    require(y_bound**2 < (1 << r), 'rational-height counterexample')
    if len(u) == 41:
        require(lo > 14 and hi < 58, 'guarded real height')
        require(0 < cv - c < p and d > len(word)**20,
                'polynomial denominator bound on the guarded family')
    # A first test only of a weaker, unproved proposed replacement.
    polynomial_test = None
    if len(word) >= 2048 and native_replay:
        polynomial_test = 17 * amin + 5 * d >= len(word)**20
    return {
        'component_periods': periods, 'macro_period': n, 'blocks': len(word),
        'expansions': r, 'denominator_bits': d.bit_length(),
        'root_Y_bits': y_bound.bit_length(), 'block_checks': block_checks,
        'odd_checks': odd_checks, 'primitive': True,
        'exact_lower_bound': str(lo), 'exact_upper_bound': str(hi),
        'denominator_bound_bits': conductor_lcm.bit_length(),
        'guard_above_eleven': lo > 11,
        'polynomial_height_first_test': polynomial_test,
    }
