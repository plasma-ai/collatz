"""Exact repeated itineraries, quadratic units, norm ideals, and cyclic defects. Finite tests accompany the proofs; they do not classify cycles."""

from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
import gmpy2
from sympy import factorint


def full_index_one(n):
    """Full index of the trace Y=6n+1 is 1 (integer-coefficient units)."""
    Y = 6 * n + 1
    if gmpy2.is_square(3 * n + 1):
        return False
    p = 3
    while 1 << p < 2 * Y:
        if gmpy2.is_prime(p):
            lo, hi = (2, int(gmpy2.iroot(2 * Y, p)[0]) // 2 + 2)
            while lo <= hi:
                V = (lo + hi) // 2
                a, b = (1, V)
                for _ in range(p - 1):
                    a, b = (b, 2 * V * b - a)
                    if b > Y:
                        break
                if b == Y:
                    return False
                if b < Y:
                    lo = V + 1
                else:
                    hi = V - 1
        p += 1
    return True


def segment(n0, steps, mult=3):
    out, n = ([n0], n0)
    exps = []
    for _ in range(steps):
        m = mult * n + 1
        a = (m & -m).bit_length() - 1
        exps.append(a)
        n = m >> a
        out.append(n)
    return (out, exps)


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def closure_coordinates():
    """Check the explicit quotient in Z[theta], theta**k=2, on its controls."""
    results = []
    cases = (
        (3, (2,), (1,)),
        (5, (1, 1, 5), (332, 264, 208)),
        (5, (1, 3, 3), (432, 344, 272)),
    )
    for m, word, expected in cases:
        _, _, states = word_data(word, m)
        k, A = len(word), sum(word)
        check(gcd(k, A) == 1, 'distinct power-basis positions')
        Fw, Gw = [F(0)] * k, [F(0)] * k
        for i, n in enumerate(states):
            exponent = A * (k - 1 - i) + k * sum(word[:i])
            q, r = divmod(exponent, k)
            Fw[r] += 2**q
            Gw[r] += n * 2**q
        product_coefficients = [-m * z for z in Gw]
        for i, value in enumerate(Gw):
            q, r = divmod(i + A, k)
            product_coefficients[r] += value * 2**q
        check(product_coefficients == Fw, 'explicit power-ring cofactor identity')
        check(Gw == list(expected), 'retained exact cofactor coordinates')
        results.append({'multiplier': m, 'word': word, 'cofactor': list(map(str, Gw))})
    previous, middle, following, incoming, outgoing = 7, 11, 17, 2, 2
    x, y = 3 * incoming * middle, 3 * incoming
    delta = 3 * outgoing * previous * middle * following
    check(delta * y * y == x * (x + incoming) * (x - 3), 'actual ordinary triple twist')
    check((delta, x, y) == (7854, 66, 6), 'baseline twist of the ordinary triple')
    return results


def word_data(w, m=3, offset=1):
    k, A = (len(w), sum(w))
    D = 2**A - m**k
    C = sum((m ** (k - 1 - i) * 2 ** sum(w[:i]) for i in range(k)))
    states = []
    for i in range(k):
        z = w[i:] + w[:i]
        Ci = sum((m ** (k - 1 - j) * 2 ** sum(z[:j]) for j in range(k)))
        states.append(F(offset * Ci, D))
    for i, n in enumerate(states):
        check(m * n + offset == 2 ** w[i] * states[(i + 1) % k], 'literal cyclic rows')
    return (C, D, states)


def squarefree_part(z):
    d, a = (1, 1)
    for p, e in factorint(z).items():
        d *= int(p) ** (e % 2)
        a *= int(p) ** (e // 2)
    check(a * a * d == z, 'squarefree extraction')
    return (d, a)


def least_pell(d):
    a0 = isqrt(d)
    check(a0 * a0 != d, 'Pell field is quadratic')
    b, den, a = (0, 1, a0)
    p0, p1, q0, q1 = (1, a, 0, 1)
    while p1 * p1 - d * q1 * q1 != 1:
        b = den * a - b
        den = (d - b * b) // den
        a = (a0 + b) // den
        p0, p1 = (p1, a * p1 + p0)
        q0, q1 = (q1, a * q1 + q0)
    return (p1, q1)


def full_index(trace):
    d, v = squarefree_part(trace * trace - 1)
    x, y = least_pell(d)
    X, Y, j = (x, y, 1)
    while X < trace:
        X, Y = (X * x + d * Y * y, X * y + Y * x)
        j += 1
    check((X, Y) == (trace, v), 'full unit exponent recovered')
    return (j, d, v)


def radical_mul(a, b):
    out = {}
    for d, v in a.items():
        for e, w in b.items():
            h = gcd(d, e)
            f = d * e // (h * h)
            out[f] = out.get(f, 0) + h * v * w
    return {d: v for d, v in out.items() if v}


def monomial_tests():
    out = []
    controls = [
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
        (3, 1, (7, 11, 17)),
    ]
    for m, sign, ns in controls:
        units, fields, indices = ([], [], [])
        for n in ns:
            trace = 2 * m * n + sign
            j, d, v = full_index(trace)
            fields.append(d)
            indices.append(j)
            units.append({1: trace, d: v})
        check(all((j == 1 for j in indices)), 'fundamental control units')
        check(
            len(set(fields)) == len(fields),
            'distinct fields on simple fundamental path',
        )
        z = {1: 1}
        for u in units:
            z = radical_mul(z, u)
        check(len(z) > 2, 'whole product is not quadratic')
        pair_count = 0
        for i in range(len(units)):
            for j in range(i):
                for sign_i, sign_j in product((-1, 1), repeat=2):
                    u = dict(units[i])
                    v = dict(units[j])
                    u[fields[i]] *= sign_i
                    v[fields[j]] *= sign_j
                    check(
                        len(radical_mul(u, v)) == 4,
                        'mixed pair does not produce quadratic unit',
                    )
                    pair_count += 1
        out.append(
            {
                'multiplier': m,
                'offset': sign,
                'states': ns,
                'fields': fields,
                'full_indices': indices,
                'product_support_size': len(z),
                'mixed_pair_checks': pair_count,
            }
        )
    return out


def approximants():
    tested, max_q = (0, 0)
    samples = []
    for k in range(1, 5):
        for w in product(range(1, 4), repeat=k):
            C, D, _ = word_data(w)
            R = 3
            M = 2 ** (R * sum(w) + 1)
            x = C * pow(D, -1, M) % M
            for q in range(100):
                n = x + M * q
                if n <= 1 or n % 3 == 0:
                    continue
                ns, exps = segment(n, R * k)
                check(exps == list(w) * R, 'exact repeated itinerary')
                check((D * n - C) % M == 0, 'exact return congruence')
                if all((full_index_one(z) for z in ns[:-1])):
                    break
            else:
                raise ArithmeticError('finite approximant first test not found')
            max_q = max(max_q, q)
            tested += 1
            if w in ((2,), (1, 3), (1, 1, 3), (1, 2, 2, 2)):
                samples.append({'word': w, 'repeats': R, 'n0': n, 'q': q})
    for n in range(1, 160, 2):
        check(
            full_index_one(n) == (full_index(6 * n + 1)[0] == 1),
            'independent continued-fraction index check',
        )
    return {
        'words_checked': tested,
        'max_q': max_q,
        'independent_index_checks': 80,
        'samples': samples,
    }


def ideal_tests():
    raw_word = (1, 2, 3, 2)
    C, D, states = word_data(raw_word)
    h = gcd(C, D)
    d, s = squarefree_part(3 * C * (3 * C + D))
    check((C, D, h, d) == (133, 175, 7, 4674), 'raw split witness')
    check(pow(d, 3, 7) == 6, 'seven is inert, not split')
    reduced_C, reduced_D = (C // h, D // h)
    check((reduced_C, reduced_D) == (19, 25), 'reduced denominator')
    check((6 * C + D) ** 2 - 4 * d * s * s == D * D, 'raw norm identity')
    w = (1, 2, 2, 2)
    C2, D2, ns = word_data(w)
    d2, s2 = squarefree_part(3 * C2 * (3 * C2 + D2))
    x, y = (521, -8)
    check((C2, D2, d2, s2) == (101, 47, 4242, 5), 'principal witness')
    check(x * x - d2 * y * y == -D2, 'generator of a norm-47 prime ideal')
    u, v = (x * x + d2 * y * y, 2 * x * y)
    a, b = (6 * C2 + D2, 2 * s2)
    unit_x, unit_y = (F(a * u - b * v * d2, D2 * D2), F(b * u - a * v, D2 * D2))
    check(
        unit_x.denominator == unit_y.denominator == 1,
        'principal square quotient integral',
    )
    check(unit_x * unit_x - d2 * unit_y * unit_y == 1, 'quotient is a norm-one unit')
    check(
        all((n > 1 and n.denominator == 47 for n in ns)), 'nonordinary cycle above one'
    )
    check(F(2 * a, D2).denominator != 1, 'gamma/D is not an algebraic integer')
    count = 0
    for k in range(1, 5):
        for word in product(range(1, 5), repeat=k):
            C0, D0, _ = word_data(word)
            if D0 <= 0:
                continue
            h0 = gcd(C0, D0)
            c0, d0 = (C0 // h0, D0 // h0)
            R0 = 3 * c0 * (3 * c0 + d0)
            for p in factorint(d0):
                check(
                    R0 % p != 0 and pow(R0, (p - 1) // 2, p) == 1,
                    'every reduced-denominator prime splits',
                )
                count += 1
    return {
        'raw_splitting_false': {
            'word': raw_word,
            'C': C,
            'D': D,
            'field': d,
            'inert_prime': 7,
            'reduced_C': reduced_C,
            'reduced_D': reduced_D,
        },
        'principal_does_not_force_integrality': {
            'word': w,
            'states': list(map(str, ns)),
            'C': C2,
            'D': D2,
            'field': d2,
            'gamma': [a, b],
            'ideal_generator': [x, y],
            'gamma_over_generator_squared': [int(unit_x), int(unit_y)],
        },
        'reduced_denominator_prime_checks': count,
    }


def holonomy_and_descent():
    rows = []
    cases = [
        (3, 1, (2,)),
        (3, -1, (1, 2)),
        (3, -1, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, (1, 1, 5)),
        (5, 1, (1, 3, 3)),
        (3, 1, (1, 3)),
        (3, 1, (1, 1, 3)),
    ]
    for m, offset, w in cases:
        C, D, ns = word_data(w, m, offset)
        lam = [m ** (len(w) - 1 - i) * 2 ** sum(w[:i]) for i in range(len(w))]
        coeff = [
            lam[(i - 1) % len(w)] * 2 ** w[(i - 1) % len(w)] - m * lam[i]
            for i in range(len(w))
        ]
        check(coeff == [D] + [0] * (len(w) - 1), 'quadratic form holonomy')
        check(offset * C == D * ns[0], 'cycle equation with actual offset')
        rows.append({'m': m, 'offset': offset, 'word': w, 'states': list(map(str, ns))})
    checked = 0
    for k in range(2, 6):
        for w in product(range(1, 4), repeat=k):
            C, D, _ = word_data(w)
            for i in range(k - 1):
                v = list(w)
                v[i], v[i + 1] = (v[i + 1], v[i])
                Cp, Dp, _ = word_data(tuple(v))
                diff = 3 ** (k - 2 - i) * 2 ** sum(w[:i]) * (2 ** w[i + 1] - 2 ** w[i])
                check(Dp == D and Cp - C == diff, 'adjacent swap defect')
                checked += 1
    C, D, ns = word_data((1, 1, 3), 3, 5)
    Cp, Dp, nsp = word_data((1, 3, 1), 3, 5)
    check(
        ns == [19, 31, 49] and nsp == [31, 49, 19],
        'rotation can pay conductor without descent',
    )
    C5, D5, ns5 = word_data((1, 1, 5), 5, 1)
    C5p, D5p, ns5p = word_data((1, 5, 1), 5, 1)
    check(
        (D5, D5p) == (3, 3) and (C5p - C5) % D5 == 0,
        'native multiplier-five swap pays entire conductor',
    )
    check(min(ns5) == min(ns5p) == 13, 'paid swap need not decrease cycle minimum')
    return {
        'controls': rows,
        'swap_identities': checked,
        'paid_swap_no_strict_descent': {
            'offset': 5,
            'source': list(map(str, ns)),
            'target': list(map(str, nsp)),
        },
        'native_paid_swap_no_strict_descent': {
            'multiplier': 5,
            'offset': 1,
            'source': list(map(str, ns5)),
            'target': list(map(str, ns5p)),
        },
    }
