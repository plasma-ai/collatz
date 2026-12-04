"""Exact finite certificate after the published Matveev Theorem 2.1 reduction, block-exchange tests, and all native and rational controls."""

from fractions import Fraction as F
from itertools import product
from math import gcd


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def log_small(x, terms=120):
    check(1 <= x <= 2, 'log series range')
    z = (x - 1) / (x + 1)
    power, zz, total = (z, z * z, F(0))
    for i in range(terms):
        total += power / (2 * i + 1)
        power *= zz
    return (2 * total, 2 * total + 2 * power / ((2 * terms + 1) * (1 - zz)))


def conductor_certificate():
    log2 = log_small(F(2))
    log15 = log_small(F(3, 2))
    log3 = tuple((log2[i] + log15[i] for i in (0, 1)))
    theta = (log3[0] / log2[1], log3[1] / log2[0])
    check(F(1, 2) < log2[0] < log2[1] < 1, 'log2 estimates')
    check(1 < log3[0] < log3[1] < 2, 'log3 estimates')
    constant = 387072 * 27 * 22 * 2 * 2
    check(constant < 10**9, 'Theorem 2.1 specialization')
    K = 10**12
    check(
        2 * K < 2**41 and F(K - 1, 2) > 42 * 10**9,
        'all k>=K impossible by increasing log-bound difference',
    )
    check(F(1, 2) - F(10**9, K) > 0, 'derivative after K')
    p, q = 8573543875303, 5409303924479
    error = max(abs(theta[0] - F(p, q)), abs(theta[1] - F(p, q)))
    check(K * error < F(1, 2 * q), 'exact rational reduction certificate')
    check(gcd(p, q) == 1 and q > K, 'nonzero Aq-kp for 1<=k<K')
    N = 2
    while F(1, 2 ** (N - 1)) >= F(1, 4 * q):
        N += 1
    finite = []
    for k in range(2, N):
        z = 3**k
        A = z.bit_length()
        D, threshold = (2**A - z, 2 ** (A - k))
        check(D > threshold, 'small-k conductor gap')
        finite.append({'k': k, 'A': A, 'D': D, 'threshold': threshold})
    return {
        'external_premise': 'Matveev 2000 Theorem 2.1',
        'constant_upper': constant,
        'k_strict_upper': K,
        'p': p,
        'q': q,
        'theta_interval': list(map(str, theta)),
        'error_upper': str(error),
        'reduction_threshold': N,
        'finite_checks': finite,
    }


def numerator(w, m=3):
    C, E = (0, 0)
    for a in w:
        C = m * C + 2**E
        E += a
    return C


def conductor(w, m=3):
    return 2 ** sum(w) - m ** len(w)


def primitive(w):
    return all(
        (w != w[:d] * (len(w) // d) for d in range(1, len(w)) if len(w) % d == 0)
    )


def is_rotation(w, v):
    return any((v == w[i:] + w[:i] for i in range(len(w))))


def states(w, m=3, offset=1):
    D = conductor(w, m)
    ns = [F(offset * numerator(w[i:] + w[:i], m), D) for i in range(len(w))]
    for i, a in enumerate(w):
        check(
            m * ns[i] + offset == 2**a * ns[(i + 1) % len(w)], 'every cyclic endpoint'
        )
    return ns


def block_tests():
    checked, paid, witnesses = (0, 0, [])
    for k in range(3, 9):
        for w in product((1, 2, 3), repeat=k):
            D = conductor(w)
            if D <= 0:
                continue
            C = numerator(w)
            for p in range(1, k - 1):
                for q in range(1, k - p):
                    u, v, tail = (w[:p], w[p : p + q], w[p + q :])
                    other = v + u + tail
                    delta = conductor(v) * numerator(u) - conductor(u) * numerator(v)
                    diff = 3 ** len(tail) * delta
                    check(numerator(other) - C == diff, 'block-swap identity')
                    checked += 1
                    if delta and delta % D == 0:
                        paid += 1
                        if (
                            len(witnesses) < 4
                            and diff < 0
                            and primitive(w)
                            and (not is_rotation(w, other))
                        ):
                            old_states, new_states = (states(w), states(other))
                            witnesses.append(
                                {
                                    'word': w,
                                    'target_word': other,
                                    'block_lengths': (p, q),
                                    'D': D,
                                    'C': C,
                                    'target_C': numerator(other),
                                    'delta': delta,
                                    'difference': diff,
                                    'source_integer': C % D == 0,
                                    'source_fraction': str(F(C, D)),
                                    'target_fraction': str(F(numerator(other), D)),
                                    'source_minimum': str(min(old_states)),
                                    'target_minimum': str(min(new_states)),
                                    'strict_minimum_drop': min(new_states)
                                    < min(old_states),
                                    'source_states': list(map(str, old_states)),
                                    'target_states': list(map(str, new_states)),
                                }
                            )
    check(witnesses, 'nonzero nonrotational paid block moves exist as rational words')
    controls = []
    for m, offset, w, i in (
        (3, -1, (1, 2), 0),
        (5, 1, (1, 1, 5), 1),
        (3, 5, (1, 1, 3), 1),
    ):
        target = list(w)
        target[i], target[i + 1] = (target[i + 1], target[i])
        target = tuple(target)
        D = conductor(w, m)
        old, new = (F(offset * numerator(w, m), D), F(offset * numerator(target, m), D))
        check(
            old.denominator == new.denominator == 1,
            'native or exact-offset paid control',
        )
        controls.append(
            {
                'm': m,
                'offset': offset,
                'word': w,
                'target_word': target,
                'D': D,
                'source': str(old),
                'target': str(new),
            }
        )
    full_controls = []
    for m, offset, expected in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
        (3, 1, (F(5, 7), F(11, 7))),
        (3, 1, (F(19, 5), F(31, 5), F(49, 5))),
    ):
        word = []
        for i, n in enumerate(expected):
            quotient = F(m * n + offset) / expected[(i + 1) % len(expected)]
            check(
                quotient.denominator == 1 and quotient >= 2,
                'exact positive exponent in full control',
            )
            a = quotient.numerator.bit_length() - 1
            check(quotient == 2**a, 'exact power of two')
            word.append(a)
        word = tuple(word)
        check(
            states(word, m, offset) == list(map(F, expected)),
            'full native/rational control',
        )
        denominator = max((F(n).denominator for n in expected))
        check(
            states(word, m, offset * denominator)
            == [denominator * n for n in expected],
            'literal offset clearing',
        )
        full_controls.append(
            {
                'm': m,
                'offset': offset,
                'word': word,
                'D': conductor(word, m),
                'states': list(map(str, expected)),
                'cleared_offset': offset * denominator,
            }
        )
    return {
        'count': checked,
        'paid_moves': paid,
        'witnesses': witnesses,
        'controls': controls,
        'full_controls': full_controls,
    }
