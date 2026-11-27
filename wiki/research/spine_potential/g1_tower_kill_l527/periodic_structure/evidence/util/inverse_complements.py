"""Exact first tests of inverse lifts and the fresh-complement decoder.

Exact finite author evidence; no absence conclusion beyond each stated domain.
All obligations remain active under Python optimization.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path

from checks import check
from run_cofactors import decode_numerator, v2, word_data

ROOT = Path(__file__).resolve().parents[1]


def order(a, modulus):
    if modulus == 1:
        return 1
    check(gcd(a, modulus) == 1, 'gcd(a, modulus) == 1')
    power, r = (a % modulus, 1)
    while power != 1:
        power = power * a % modulus
        r += 1
        check(r < modulus, 'r < modulus')
    return r


def extrema(Q, h, u, N):
    A = 1 << h
    H = 1 << N - h * u
    P = lambda k: (Q**k - A**k) // (Q - A)
    return (P(u), Q ** (u - 1) + A * H * P(u - 1))


def inverse_source(Q, h, u, E, sign=1):
    """Least positive exact one-run source, in its full 2-adic residue class.

    z has Q^u z = sign+2^E mod 2^(E+1) and A^u z = sign mod Q-A.
    Every other positive source has z increased by 2*(Q-A)*2^E.
    """
    A, B, H, Y = (1 << h, Q - (1 << h), 1 << E, Q**u)
    check(Q > A and E >= 1, 'Q > A and E >= 1')
    z2 = pow(Y, -1, 2 * H) * (sign + H) % (2 * H)
    zb = sign * pow(A**u, -1, B) % B if B > 1 else 0
    lift = (zb - z2) * pow(2 * H, -1, B) % B if B > 1 else 0
    z = z2 + 2 * H * lift
    m = (A**u * z - sign) // B
    n = (Y * z - sign) // (B * H)
    check(
        A**u * z == B * m + sign and Y * z - sign == B * H * n,
        'A ** u * z == B * m + sign and Y * z - sign == B * H * n',
    )
    check(
        m > 0 and n > 0 and (m % 2 == n % 2 == 1),
        'm > 0 and n > 0 and (m % 2 == n % 2 == 1)',
    )
    check(v2(Y * z - sign) == E, 'v2(Y * z - sign) == E')
    return (z, m, n)


def inverse_complement(Q, h, u, N, verify_direct=False, sign=1):
    A, Y, X = (1 << h, Q**u, 1 << N)
    E, g = (N - h * u, X - Y)
    check(E >= 1 and sign * g > 0, 'E >= 1 and sign * g > 0')
    H = 1 << E
    z0, m0, n0 = inverse_source(Q, h, u, E, sign)
    lo, hi = extrema(Q, h, u, N)
    M = X + Y
    cmax = (hi - lo) // M
    c0 = sign * (m0 - n0)
    modulus = abs(g)
    kmin = max(0, -(c0 // (2 * modulus)))
    kmax = (cmax - c0) // (2 * modulus)
    residue = -lo * pow(X, -1, modulus) % modulus if modulus > 1 else 0
    first = residue if residue % 2 == 0 else residue + modulus
    c_values = list(range(first, cmax + 1, 2 * modulus))
    check(len(c_values) <= 1000, 'len(c_values) <= 1000')
    check(
        c_values == [c0 + 2 * modulus * k for k in range(kmin, kmax + 1)],
        'c_values == [c0 + 2 * modulus * k for k in range(kmin, kmax + 1)]',
    )
    hits = []
    for c in c_values:
        other = decode_numerator(Q, lo + c * M, u, N, h)
        if other is not None:
            hits.append({'c': str(c), 'other': other})
    zmax = F((H - 1) * Q ** (u - 1) * (Q + A * H), modulus * M)
    loose = F(Q, A) ** (2 * u - 1)
    check(zmax < loose, 'zmax < loose')
    if verify_direct:
        w = (h,) * (u - 1) + (h + E,)
        source = m0
        for k in w:
            check(v2(Q * source + sign) == k, 'v2(Q * source + sign) == k')
            source = (Q * source + sign) // (1 << k)
        check(source == n0, 'source == n0')
    return {
        'Q': Q,
        'sign': sign,
        'h': h,
        'u': u,
        'N': N,
        'E': E,
        'z0_bits': z0.bit_length(),
        'zmax_floor_bits': (zmax.numerator // zmax.denominator).bit_length(),
        'interval_pass': bool(c_values),
        'candidate_count': len(c_values),
        'hits': hits,
    }


def false_relaxation_fixtures():
    """Verify retained witnesses; no orbit discovery or search is performed."""
    fixtures = json.loads((ROOT / 'assets/failed_partner_fixtures.json').read_text())
    check(len(fixtures) == 2, 'Both false-sufficiency witnesses are present')
    for row in fixtures:
        Q, m, n, word = (row['Q'], row['source'], row['end'], tuple(row['word']))
        N, u, Y = (sum(word), len(word), Q ** len(word))
        X = 1 << N
        current = m
        for k in word:
            check(gcd(current, 6) == 1, 'Fixture segment bank is a native unit')
            check(v2(Q * current + 1) == k, 'Fixture exact edge valuation')
            current = (Q * current + 1) // (1 << k)
        check(current == n, 'Fixture endpoint')
        S, g, _ = word_data(Q, 1, word)
        lo, hi = extrema(Q, 1, u, N)
        c, M, target = (m - n, X + Y, S + (m - n) * (X + Y))
        check(Y < X <= (Q + 1) ** u, 'Fixture product window')
        check(
            (S + c * X) % g == 0 and (S + c * X) // g == m,
            'Fixture old-cofactor integrality',
        )
        check(lo <= target <= hi, 'Fixture numerator in partner interval')
        check(
            decode_numerator(Q, target, u, N, 1) is None,
            'Fixture nevertheless fails full partner decoder',
        )
        trace, st, rem = ([], target, u)
        while rem > 1:
            diff = st - Q ** (rem - 1)
            check(
                diff > 0, 'Retained rejection trace has positive numerator differences'
            )
            k = v2(diff)
            trace.append(k)
            st, rem = (diff // (1 << k), rem - 1)
        check(
            (N, S, g, M, c, target, [lo, hi], trace, st)
            == (
                row['N'],
                row['S'],
                row['g'],
                row['M'],
                row['c'],
                row['partner_numerator'],
                row['partner_interval'],
                row['decoder_prefix'],
                row['decoder_final_numerator'],
            ),
            'Every retained fixture value is reproduced',
        )
    return fixtures


def binomial_lift_checks():
    count = 0
    data = []
    for Q in (3, 5, 9, 27, 81):
        for h in range(1, Q.bit_length()):
            A = 1 << h
            if A >= Q:
                continue
            B = Q - A
            u = order(A, B)
            Y = Q**u
            v = v2(Y - 1)
            for L in (3, 5, 7):
                E = v * L
                H = 1 << E
                z = ((Y - 1) ** L + 1) // Y
                check(Y * z - 1 == (Y - 1) ** L, 'Y * z - 1 == (Y - 1) ** L')
                check(
                    v2(Y * z - 1) == E and z % 2 == 1,
                    'v2(Y * z - 1) == E and z % 2 == 1',
                )
                check((A**u * z - 1) % B == 0, '(A ** u * z - 1) % B == 0')
                m = (A**u * z - 1) // B
                n = (Y * z - 1) // (B * H)
                check(
                    m > 0 and n > 0 and (m % 2 == n % 2 == 1),
                    'm > 0 and n > 0 and (m % 2 == n % 2 == 1)',
                )
                check(
                    z >= Y * Y - 3 * Y + 3 > F(Q, A) ** (2 * u - 1),
                    'z >= Y * Y - 3 * Y + 3 > F(Q, A) ** (2 * u - 1)',
                )
                zr, mm, nn = inverse_source(Q, h, u, E)
                check((z - zr) % (2 * B * H) == 0, '(z - zr) % (2 * B * H) == 0')
                check(z >= zr, 'z >= zr')
                count += 1
                if Q == 9 and h == 1 and (L == 3):
                    data.append(
                        {
                            'Q': Q,
                            'h': h,
                            'u': u,
                            'L': L,
                            'E': E,
                            'z_unreduced': z,
                            'z_reduced': zr,
                            'unreduced_segment': [m, n],
                            'reduced_segment': [mm, nn],
                        }
                    )
    return {'identity_checks': count, 'fixtures': data}


def negative_binomial_checks():
    counts = {'minus_base': 0, 'plus_base': 0, 'quadratic_tail': 0}
    for d in range(1, 7):
        Q = 3**d
        for h in (1, 2):
            A = 1 << h
            if Q <= A:
                continue
            B = Q - A
            o = order(A, B)
            for base in (-1, 1):
                if base == -1:
                    u = o
                    lengths = (2, 4, 6)
                elif B == 1:
                    u = 1
                    lengths = (1, 2, 3, 4)
                elif o % 2 == 0 and pow(A, o // 2, B) == B - 1:
                    u = o // 2
                    lengths = (1, 2, 3, 4)
                else:
                    continue
                Y = Q**u
                v = v2(Y + base)
                for L in lengths:
                    z = ((Y + base) ** L - 1) // Y
                    check(Y * z + 1 == (Y + base) ** L, 'Y * z + 1 == (Y + base) ** L')
                    check(
                        z > 0 and z % 2 == 1 and (v2(Y * z + 1) == v * L),
                        'z > 0 and z % 2 == 1 and (v2(Y * z + 1) == v * L)',
                    )
                    check((A**u * z + 1) % B == 0, '(A ** u * z + 1) % B == 0')
                    zr, m, n = inverse_source(Q, h, u, v * L, -1)
                    check(
                        (z - zr) % (2 * B * (1 << v * L)) == 0,
                        '(z - zr) % (2 * B * (1 << v * L)) == 0',
                    )
                    if L >= 3:
                        check(
                            z > F(Y * Y, 4) > F(Q, A) ** (2 * u - 1),
                            'z > F(Y * Y, 4) > F(Q, A) ** (2 * u - 1)',
                        )
                    counts['minus_base' if base == -1 else 'plus_base'] += 1
    for d in range(1, 17):
        Q = 3**d
        for h in range(1, 9):
            A = 1 << h
            if Q - 1 <= 16 * A * d * d:
                continue
            for u in range(1, 65):
                Y = Q**u
                for base in (-1, 1):
                    v = v2(Y + base)
                    check(1 << v <= 4 * d * u, '1 << v <= 4 * d * u')
                    check(
                        A**u * (1 << 2 * v) < (Q - 1) ** u,
                        'A ** u * (1 << 2 * v) < (Q - 1) ** u',
                    )
                    counts['quadratic_tail'] += 1
    return counts


def first_changed_letter_checks():
    count = 0
    for Q in (3, 5, 9, 27):
        for h in (1, 2, 3):
            for u in range(2, 6):
                for increments in product(range(3), repeat=u):
                    w = tuple((h + e for e in increments))
                    first = next((j for j in range(u - 1) if increments[j] > 0), None)
                    if first is None:
                        continue
                    seed = (h,) * (u - 1) + (h + sum(increments),)
                    sw, _, _ = word_data(Q, 1, w)
                    su, _, _ = word_data(Q, 1, seed)
                    check(
                        sw > su and v2(sw - su) == h * (first + 1),
                        'sw > su and v2(sw - su) == h * (first + 1)',
                    )
                    count += 1
    return count


def no_lift_tail_certificate():
    d = 256
    check(3**d - 1 > 540 * d**44, '3 ** d - 1 > 540 * d ** 44')
    check(F(d, d - 44) < 3, 'F(d, d - 44) < 3')
    check(1080**2 * d**84 < 1 << d * d - 1, '1080 ** 2 * d ** 84 < 1 << d * d - 1')
    check(1080**2 < 1 << 22, '1080 ** 2 < 1 << 22')
    check(d * d - 1 > 84 * d - 62, 'd * d - 1 > 84 * d - 62')
    check(F(d * d, d * d - 28) < 2, 'F(d * d, d * d - 28) < 2')
    return {
        'depth_cutoff': d,
        'period_half_lower_bound': 'u>d^2',
        'cofactor_bound': 'z/2^E < 1/(Q*2^((h-1/2)*(u-1)))',
    }


def binary_lift_checks():
    count = 0
    for q, sign in ((3, 1), (3, -1), (5, 1)):
        for d in range(1, 7):
            Q = q**d
            for h in (1, 2):
                A = 1 << h
                if A >= Q:
                    continue
                B = Q - A
                for u in (1, 2, 3, 7, 16):
                    Y = Q**u
                    zb = sign * pow(A**u, -1, B) % B if B > 1 else 0

                    def ordinary(E):
                        H = 1 << E
                        z2 = sign * pow(Y, -1, H) % H
                        k = (zb - z2) * pow(H, -1, B) % B if B > 1 else 0
                        return z2 + H * k

                    for E in range(1, 33):
                        H = 1 << E
                        a = ordinary(E)
                        check(0 < a < B * H, '0 < a < B * H')
                        check((Y * a - sign) % H == 0, '(Y * a - sign) % H == 0')
                        b = (Y * a - sign) // H % 2
                        check(
                            ordinary(E + 1) == a + b * B * H,
                            'ordinary(E + 1) == a + b * B * H',
                        )
                        z, m, n = inverse_source(Q, h, u, E, sign)
                        check(z == a + (1 - b) * B * H, 'z == a + (1 - b) * B * H')
                        count += 1
    return count


def main():
    result = {
        'false_relaxation_fixtures': false_relaxation_fixtures(),
        'binomial_lift_checks': binomial_lift_checks(),
        'negative_binomial_checks': negative_binomial_checks(),
        'first_changed_letter_checks': first_changed_letter_checks(),
        'no_lift_tail_certificate': no_lift_tail_certificate(),
        'binary_lift_checks': binary_lift_checks(),
    }
    controls = [
        (3, 1, 1, 2, 1),
        (3, 1, 2, 3, -1),
        (9, 2, 1, 3, -1),
        (5, 1, 2, 5, 1),
        (5, 1, 3, 7, 1),
    ]
    result['inverse_control_repeats'] = [
        inverse_complement(Q, h, u, N, True, s) for Q, h, u, N, s in controls
    ]
    check(
        all(
            (
                row['hits'] and all((hit['c'] == '0' for hit in row['hits']))
                for row in result['inverse_control_repeats']
            )
        ),
        "all((row['hits'] and all((hit['c'] == '0' for hit in row['hits'])) for row in result['inverse_control_repeats']))",
    )
    tests = []
    seeds = []
    for q in (3, 5):
        for d in (2, 3, 4, 5, 6) if q == 3 else (1, 2, 3):
            Q = q**d
            for h in (1, 2):
                A = 1 << h
                if Q <= A:
                    continue
                r0 = order(A, Q - A)
                for mult in (1, 2, 4, 8, 16):
                    u = r0 * mult
                    Y = Q**u
                    v = v2(Y - 1)
                    nmin = Y.bit_length()
                    nmax = ((Q + 1) ** u).bit_length() - 1
                    ns = [
                        N
                        for N in range(nmin, nmax + 1)
                        if N - h * u >= 3 * v and (N - h * u) % (2 * v) == v
                    ]
                    seeds.append(
                        {
                            'q': q,
                            'd': d,
                            'h': h,
                            'u': u,
                            'order': r0,
                            'v': v,
                            'clock_interval': [nmin, nmax],
                            'clocks': ns,
                        }
                    )
                    for N in ns:
                        row = inverse_complement(Q, h, u, N, verify_direct=u <= 128)
                        row.update({'q': q, 'd': d, 'L': (N - h * u) // v})
                        tests.append(row)
    result['reduced_binomial_seeds'] = seeds
    result['reduced_binomial_complements'] = tests
    negative = []
    negative_seeds = []
    for d in range(1, 7):
        Q = 3**d
        for h in (1, 2):
            A = 1 << h
            if A >= Q:
                continue
            B = Q - A
            o = order(A, B)
            if B == 1:
                r0 = 1
            elif o % 2 == 0 and pow(A, o // 2, B) == B - 1:
                r0 = o // 2
            else:
                negative_seeds.append(
                    {'d': d, 'h': h, 'order': o, 'minus_one_in_group': False}
                )
                continue
            for mult in (1, 3, 5, 9, 17):
                u = r0 * mult
                Y = Q**u
                v = v2(Y + 1)
                lower = (Q - 1) ** u
                nmin = (lower - 1).bit_length()
                nmax = Y.bit_length() - 1
                ns = [
                    N
                    for N in range(nmin, nmax + 1)
                    if N - h * u >= 3 * v and (N - h * u) % v == 0
                ]
                negative_seeds.append(
                    {
                        'd': d,
                        'h': h,
                        'u': u,
                        'minus_one_in_group': True,
                        'v': v,
                        'clock_interval': [nmin, nmax],
                        'clocks': ns,
                    }
                )
                for N in ns:
                    row = inverse_complement(Q, h, u, N, u <= 128, -1)
                    row.update({'q': 3, 'd': d, 'L': (N - h * u) // v})
                    negative.append(row)
    result['negative_reduced_binomial_seeds'] = negative_seeds
    result['negative_reduced_binomial_complements'] = negative
    minus_base = []
    minus_base_seeds = []
    for d in range(1, 7):
        Q = 3**d
        for h in (1, 2):
            A = 1 << h
            if A >= Q:
                continue
            r0 = order(A, Q - A)
            for mult in (1, 2, 4, 8, 16):
                u = r0 * mult
                Y = Q**u
                v = v2(Y - 1)
                lower = (Q - 1) ** u
                nmin = (lower - 1).bit_length()
                nmax = Y.bit_length() - 1
                ns = [
                    N
                    for N in range(nmin, nmax + 1)
                    if N - h * u >= 2 * v and (N - h * u) % (2 * v) == 0
                ]
                minus_base_seeds.append(
                    {
                        'd': d,
                        'h': h,
                        'u': u,
                        'v': v,
                        'clock_interval': [nmin, nmax],
                        'clocks': ns,
                    }
                )
                for N in ns:
                    row = inverse_complement(Q, h, u, N, u <= 128, -1)
                    row.update({'q': 3, 'd': d, 'L': (N - h * u) // v})
                    minus_base.append(row)
    result['negative_minus_base_seeds'] = minus_base_seeds
    result['negative_minus_base_complements'] = minus_base
    result['summary'] = {
        'seed_count': len(seeds),
        'clock_count': len(tests),
        'interval_passes': sum((row['interval_pass'] for row in tests)),
        'decoder_hits': sum((len(row['hits']) for row in tests)),
        'negative_seed_records': len(negative_seeds),
        'negative_clock_count': len(negative),
        'negative_interval_passes': sum((row['interval_pass'] for row in negative)),
        'negative_decoder_hits': sum((len(row['hits']) for row in negative)),
        'negative_minus_base_seed_count': len(minus_base_seeds),
        'negative_minus_base_clock_count': len(minus_base),
        'negative_minus_base_interval_passes': sum(
            (row['interval_pass'] for row in minus_base)
        ),
        'negative_minus_base_decoder_hits': sum(
            (len(row['hits']) for row in minus_base)
        ),
    }
    check(
        (
            len(seeds),
            len(tests),
            len(negative_seeds),
            len(negative),
            len(minus_base_seeds),
            len(minus_base),
        )
        == (80, 20, 31, 29, 55, 20),
        'Complete declared reduced-binomial seed and clock domains',
    )
    check(
        all(
            not row['interval_pass'] and not row['hits']
            for row in tests + negative + minus_base
        ),
        'All 69 reduced-binomial clocks fail the exact complement interval',
    )
    check(
        result['first_changed_letter_checks'] == 4176
        and result['binary_lift_checks'] == 5440,
        'Complete first-difference and binary-lift domains',
    )
    out = ROOT / 'output/inverse_complements.json'
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(
        json.dumps(
            {
                key: result[key]
                for key in (
                    'false_relaxation_fixtures',
                    'binomial_lift_checks',
                    'negative_binomial_checks',
                    'first_changed_letter_checks',
                    'binary_lift_checks',
                    'no_lift_tail_certificate',
                    'summary',
                )
            },
            indent=2,
        )
    )


if __name__ in ('__main__', '<run_path>'):
    main()
