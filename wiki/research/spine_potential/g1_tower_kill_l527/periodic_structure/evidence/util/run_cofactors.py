"""Exact first tests for the bounded-drop proof and the z=1 repair.

All numerical obligations use integers or Fractions and remain active under
Python optimization. These are finite author checks, not independent review.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from checks import check

ROOT = Path(__file__).resolve().parents[1]


def v2(n):
    check(n != 0, 'n != 0')
    return (abs(n) & -abs(n)).bit_length() - 1


def word_data(Q, sign, word):
    S, a = (0, 0)
    for k in reversed(word):
        S = Q**a + (1 << k) * S
        a += 1
    prefix = 0
    direct = 0
    for i, k in enumerate(word):
        direct += Q ** (len(word) - 1 - i) * (1 << prefix)
        prefix += k
    check(S == direct, 'S == direct')
    D = (1 << sum(word)) - Q ** len(word)
    ms = [F(sign * S, D)]
    for k in word[:-1]:
        ms.append((Q * ms[-1] + sign) / (1 << k))
    check(
        (Q * ms[-1] + sign) / (1 << word[-1]) == ms[0],
        '(Q * ms[-1] + sign) / (1 << word[-1]) == ms[0]',
    )
    return (S, D, ms)


def ln_bounds(x, terms=60):
    """Atanh series, for positive rational x near 1. Exact tail enclosure."""
    x = F(x)
    check(x > 0, 'x > 0')
    if x < 1:
        lo, hi = ln_bounds(1 / x, terms)
        return (-hi, -lo)
    z = (x - 1) / (x + 1)
    total = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
    tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return (total, total + tail)


def check_run(Q, sign, word, h):
    S, D, ms = word_data(Q, sign, word)
    A = 1 << h
    ys = [(Q - A) * m + sign for m in ms]
    if Q <= A or min(ys) <= 0:
        return False
    for i, k in enumerate(word):
        e = k - h
        check(
            A * (1 << e) * ys[(i + 1) % len(word)]
            == Q * ys[i] + sign * A * ((1 << e) - 1),
            'A * (1 << e) * ys[(i + 1) % len(word)] == Q * ys[i] + sign * A * ((1 << e) - 1)',
        )
        check(v2(ys[i].numerator) >= h, 'v2(ys[i].numerator) >= h')
        if e:
            check(v2(ys[i].numerator) == h, 'v2(ys[i].numerator) == h')
    drops = [i for i, k in enumerate(word) if k > h]
    if not drops:
        raise AssertionError('Positive y with no drop is impossible')
    runs = []
    for j, end in enumerate(drops):
        prev = drops[j - 1]
        begin = (prev + 1) % len(word)
        r = (end - prev) % len(word) or len(word)
        e = word[end] - h
        z = ys[begin] / A**r
        check(v2(z.numerator) == 0, 'v2(z.numerator) == 0')
        runs.append((begin, r, e, z))
    ratio = F(1)
    for j, (b, r, e, z) in enumerate(runs):
        bn = runs[(j + 1) % len(runs)][0]
        check(
            Q**r * z - sign == (1 << e) * (ys[bn] - sign),
            'Q ** r * z - sign == (1 << e) * (ys[bn] - sign)',
        )
        check(ys[bn] <= F(Q, A) ** r * ys[b], 'ys[bn] <= F(Q, A) ** r * ys[b]')
        if all((m.denominator == 1 for m in ms)):
            check(ys[b] >= A**r, 'ys[b] >= A ** r')
        ratio *= (1 - sign / (Q**r * z)) / (1 - sign / (A**r * z))
    check(
        ratio == F(1 << sum(word), Q ** len(word)),
        'ratio == F(1 << sum(word), Q ** len(word))',
    )
    return True


def threshold_213():
    d, T, M = (213, 119280, 340)
    C = 1080
    check(
        ((1 << M) - 1) ** 10 > C**10 * (d * T) ** 133,
        '((1 << M) - 1) ** 10 > C ** 10 * (d * T) ** 133',
    )
    check(F(1 + F(8, 5) * d) * M < T, 'F(1 + F(8, 5) * d) * M < T')
    check(
        (3**d - 2) ** 10 > C**10 * (d * T) ** 133,
        '(3 ** d - 2) ** 10 > C ** 10 * (d * T) ** 133',
    )
    check(F(399, 10) * F(3, 2) < M, 'F(399, 10) * F(3, 2) < M')
    check(F(d, d - 40) < 3, 'F(d, d - 40) < 3')
    return {'d0': d, 'h': 1, 'drops': 2, 'T0': T, 'M0': M}


def threshold_certificate(row):
    """Check a retained base tuple and every hypothesis of its infinite tail."""
    h, R, d = (row['h'], row['drops'], row['d0'])
    M, T = (row['M0'], int(row['T0']))
    theta_hi, ln2_lo = (F(317, 200), F(693, 1000))
    check(3**200 < 2**317, 'Rational upper bound on log2(3)')
    check(ln_bounds(F(2), 12)[0] > ln2_lo, 'Rational lower bound on ln(2)')
    C = 360 * R / ln2_lo
    rho = d * theta_hi / h
    G = sum((rho**j for j in range(R)), F(0)) / h
    rhs = C.numerator**10 * (d * T) ** 133
    check(
        ((1 << M) - 1) ** 10 * C.denominator**10 > rhs,
        'Logarithmic envelope at base tuple',
    )
    check(G * M < T, 'Period envelope at base tuple')
    check(
        (3**d - (1 << h)) ** 10 * C.denominator**10 > rhs,
        'Exponential contradiction at base tuple',
    )
    check(d >= 4 and C > 1, 'Period quotient monotonicity hypotheses')
    check(M > F(133, 10) * (R + 1) / ln2_lo, 'Envelope quotient decreases in depth')
    ceiling = (133 * (R + 1) + 9) // 10
    check(
        d > ceiling and F(d, d - ceiling) < 3,
        'Exponential depth tail dominates polynomial',
    )
    return row


def decode_numerator(Q, S, u, N, h):
    word = []
    while u > 1:
        delta = S - Q ** (u - 1)
        if delta <= 0:
            return None
        k = v2(delta)
        if k < h or N - k < h * (u - 1):
            return None
        word.append(k)
        S = delta // (1 << k)
        N -= k
        u -= 1
    if S != 1 or N < h:
        return None
    word.append(N)
    return tuple(word)


def complements(Q, sign, word, h):
    S, g, ms = word_data(Q, sign, word)
    check(sign * g > 0, 'sign * g > 0')
    u, N = (len(word), sum(word))
    X, Y = (1 << N, Q**u)
    A = 1 << h
    E = N - h * u
    P = lambda k: (Q**k - A**k) // (Q - A)
    low = P(u)
    high = Q ** (u - 1) + A * (1 << E) * P(u - 1)
    cmin = -((S - low) // (X + Y))
    cmax = (high - S) // (X + Y)
    modulus = abs(g)
    residue = -S * pow(X, -1, modulus) % modulus if modulus > 1 else 0
    first = cmin + (residue - cmin) % modulus
    check(
        max(0, (cmax - first) // modulus + 1) <= 10000,
        'Explicit complement budget, no silent skip',
    )
    candidates = []
    hits = []
    for c in range(first, cmax + 1, modulus):
        target = S + c * (X + Y)
        other = decode_numerator(Q, target, u, N, h)
        candidates.append(c)
        if other is not None:
            sb, gb, _ = word_data(Q, sign, other)
            check(gb == g and sb == target, 'gb == g and sb == target')
            _, _, cycle = word_data(Q, sign, word + other)
            check(
                all((m > 0 and m.denominator == 1 for m in cycle)),
                'all((m > 0 and m.denominator == 1 for m in cycle))',
            )
            hits.append({'c': c, 'other': other, 'bank': str(cycle[0])})
    return {
        'Q': Q,
        'sign': sign,
        'word': word,
        'h': h,
        'c_interval': [cmin, cmax],
        'c_residue': residue,
        'modulus': modulus,
        'candidates': candidates,
        'hits': hits,
    }


def main():
    integer_controls = [
        (3, 1, (2,)),
        (3, -1, (1, 2)),
        (3, -1, (1, 1, 1, 2, 1, 1, 4)),
        (9, -1, (3,)),
        (5, 1, (1, 4)),
        (5, 1, (1, 1, 5)),
        (5, 1, (1, 3, 3)),
    ]
    count = 0
    for Q, s, w in integer_controls:
        for h in range(1, min(w) + 1):
            _, _, ms = word_data(Q, s, w)
            check(
                all((m > 0 and m.denominator == 1 for m in ms)),
                'all((m > 0 and m.denominator == 1 for m in ms))',
            )
            if check_run(Q, s, w, h):
                count += 1
    ess_cases = 0
    for Q, s, w in integer_controls:
        _, _, ms = word_data(Q, s, w)
        for h in range(1, min(w) + 1):
            A = 1 << h
            ys = [(Q - A) * m + s for m in ms]
            if Q <= A or min(ys) <= 0:
                continue
            drops = [i for i, k in enumerate(w) if k > h]
            for j, end in enumerate(drops):
                prev = drops[j - 1]
                begin = (prev + 1) % len(w)
                run = (end - prev) % len(w) or len(w)
                bn = (end + 1) % len(w)
                e = w[end] - h
                next_run = v2(ys[bn].numerator) // h
                z = ys[begin] / A**run
                zp = ys[bn] / A**next_run
                check(
                    z.denominator == zp.denominator == 1,
                    'z.denominator == zp.denominator == 1',
                )
                terms = [s * Q**run * z, 1 << e, -s * (1 << e + h * next_run) * zp]
                check(sum(terms) == 1, 'sum(terms) == 1')
                for mask in range(1, 8):
                    check(
                        sum((terms[i] for i in range(3) if mask >> i & 1)) != 0,
                        'sum((terms[i] for i in range(3) if mask >> i & 1)) != 0',
                    )
                ess_cases += 1
    _, _, rational_banks = word_data(9, 1, (1, 1, 1, 1, 12))
    check(
        min(rational_banks) == F(8431, 6487) > 1,
        'min(rational_banks) == F(8431, 6487) > 1',
    )
    rational_y = 7 * rational_banks[0] + 1
    check(
        rational_y == F(65504, 6487) < 32 and v2(rational_y.numerator) == 5,
        'rational_y == F(65504, 6487) < 32 and v2(rational_y.numerator) == 5',
    )
    wa = (1, 1, 2, 1, 2, 2, 1, 3)
    wb = (4, 1, 1, 1, 2, 1, 1, 2)
    sa, da, _ = word_data(3, 1, wa)
    sb, db, _ = word_data(3, 1, wb)
    check(
        da == db == 1631 and sb - sa == 2 * (8192 + 6561),
        'da == db == 1631 and sb - sa == 2 * (8192 + 6561)',
    )
    _, _, ab = word_data(3, 1, wa + wb)
    check(
        ab[0] == F(3839, 233) and min(ab) == F(647, 233) > 1,
        'ab[0] == F(3839, 233) and min(ab) == F(647, 233) > 1',
    )
    rational_count = 0
    for Q, s, h in [
        (3, 1, 1),
        (9, 1, 1),
        (9, 1, 2),
        (27, 1, 2),
        (3, -1, 1),
        (9, -1, 1),
        (5, 1, 1),
        (25, 1, 2),
    ]:
        for t in range(1, 5):
            for w in product(range(h, h + 5), repeat=t):
                rational_count += check_run(Q, s, w, h)
    Q, A, m, r = (9, 2, 7, 4)
    y = (Q - A) * m - 1
    c = F(A, Q) ** r
    lo, hi = ln_bounds((y + 1) / (y + c))
    check(lo > F(1, (Q - A) * m), 'lo > F(1, (Q - A) * m)')
    for Q, h in [(3, 1), (9, 3)]:
        _, _, ms = word_data(Q, -1, (h,))
        check(
            ms == [1] and (Q - (1 << h)) * ms[0] - 1 == 0,
            'ms == [1] and (Q - (1 << h)) * ms[0] - 1 == 0',
        )
    z1_cases = 0
    for q, sign in [(3, 1), (3, -1), (5, 1)]:
        for d in range(1, 17):
            for r in range(1, 129):
                n = d * r
                num = q**n - sign
                e = v2(num)
                if q == 3 and sign == 1:
                    check(
                        e == (1 if n % 2 else 2 + v2(n)),
                        'e == (1 if n % 2 else 2 + v2(n))',
                    )
                elif q == 3:
                    check(e == (2 if n % 2 else 1), 'e == (2 if n % 2 else 1)')
                else:
                    check(e == 2 + v2(n), 'e == 2 + v2(n)')
                for h in range(1, 9):
                    if q**d > (1 << h) * 8 * d:
                        next_y = sign + F(num, 1 << e)
                        check(next_y > 1 << h * r, 'next_y > 1 << h * r')
                        z1_cases += 1
    result = {
        'integer_control_floor_pairs': count,
        'positive_rational_word_floor_pairs': rational_count,
        'native_two_drop_uniform_threshold': threshold_213(),
        'negative_sign_omitted_unit_counterexample': {
            'Q': 9,
            'h': 1,
            'run_source': 7,
            'run_length': 4,
        },
        'z1_growth_cases': z1_cases,
    }
    result['sunit_nondegenerate_integer_control_runs'] = ess_cases
    result['rational_size_counterexample'] = {
        'Q': 9,
        'word': [1, 1, 1, 1, 12],
        'minimum_bank': '8431/6487',
        'run_start_y': '65504/6487',
    }
    certs = json.loads((ROOT / 'assets/bounded_drop_certificates.json').read_text())
    expected = {
        1: [130, 213, 300, 485, 981, 3441],
        2: [119, 192, 270, 435, 883, 3135],
        4: [109, 171, 239, 384, 784, 2825],
        8: [98, 150, 207, 331, 681, 2509],
    }
    check(len(certs) == 24, 'All 24 published base certificates are present')
    check(
        [(r['h'], r['drops'], r['d0']) for r in certs]
        == [
            (h, R, d)
            for h, ds in expected.items()
            for R, d in zip([1, 2, 3, 5, 10, 32], ds)
        ],
        'Exact certificate table and order',
    )
    result['threshold_certificates'] = [threshold_certificate(row) for row in certs]
    result['fresh_complement_tests'] = [
        complements(Q, s, w, h)
        for Q, s, w, h in [
            (3, 1, wa, 1),
            (3, 1, wb, 1),
            (9, 1, (3, 4, 2, 5, 3, 2, 2, 4, 5, 2, 3), 2),
            (9, 1, (4, 4, 3, 5, 5, 4, 2, 2, 2, 2, 2), 2),
            (3, 1, (2,), 1),
            (3, -1, (1, 2), 1),
            (5, 1, (1, 4), 1),
            (5, 1, (1, 1, 5), 1),
        ]
    ]
    decode_count = 0
    for Q in (3, 5, 9, 81):
        for u in range(1, 5):
            for w in product(range(1, 5), repeat=u):
                S, _, _ = word_data(Q, 1, w)
                check(
                    decode_numerator(Q, S, u, sum(w), min(w)) == w,
                    'decode_numerator(Q, S, u, sum(w), min(w)) == w',
                )
                decode_count += 1
    result['unique_numerator_decoder_checks'] = decode_count
    fresh_seeds = []
    for d in (4, 8, 12):
        Q = 3**d
        for h in (1, 2, 4):
            for u in (16, 32, 64, 128):
                N = (Q**u).bit_length()
                E = N - h * u
                check(E >= 1, 'E >= 1')
                w = (h,) * (u - 1) + (h + E,)
                record = complements(Q, 1, w, h)
                record['d'] = d
                record['u'] = u
                record['N'] = N
                del record['word']
                fresh_seeds.append(record)
    result['growing_seed_first_tests'] = fresh_seeds
    check(
        (count, rational_count, ess_cases, z1_cases, decode_count)
        == (8, 3127, 10, 33536, 1360),
        'Complete declared run and decoder domains',
    )
    fixtures = result['fresh_complement_tests']
    check(
        all(not row['candidates'] for row in fixtures[:4]),
        'All four fixed rational seeds have empty complement residue intervals',
    )
    check(
        all(row['hits'] for row in fixtures[4:]),
        'All four exact integer complement controls recover a cycle',
    )
    check(
        len(fresh_seeds) == 36 and all(not row['candidates'] for row in fresh_seeds),
        'All 36 declared growing seeds fail the cofactor interval',
    )
    (ROOT / 'output/run_cofactors.json').write_text(json.dumps(result, indent=2) + '\n')
    print('Run checks:', count, rational_count, ess_cases, z1_cases, decode_count)


if __name__ in ('__main__', '<run_path>'):
    main()
