"""Exact finite original-source overlapping-relation checks.

Run from the repository root with uv run --no-sync python, also under -O.
The full and quick modes check the same retained witnesses. No output files
are written. Integer/Fraction, python-flint and SymPy arithmetic reconstruct
every stated finite relation; these checks do not prove an asymptotic bound.
"""

import json
import sys
from fractions import Fraction as F
from functools import reduce
from itertools import combinations_with_replacement, product
from math import gcd, log2
from pathlib import Path

from flint import fmpz_mat
from sympy import Matrix
from tools import Checker, evidence_parser

sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from core import (
    clear,
    derivative_rows,
    determinant,
    divisor,
    dot,
    formal_word,
    gram,
    gram_schmidt,
    image,
    kernel,
    linear_check,
    linear_value,
    need,
    norm,
    orbit,
    projection2,
    quadratic_rows,
    quadratic_value,
    rank,
    rows,
    saturated_basis,
    valuation,
    weight,
    zero_basis,
)


def asset(name):
    return json.loads((HERE / 'assets' / f'{name}.json').read_text())


def display(actual, recorded):
    need(
        abs(float(actual) - float(recorded)) < 1e-8,
        'display agrees with reconstructed exact input',
    )


def lattice_checks():
    data = asset('lq_audit')
    need(
        [(v['m'], v['h']) for v in data['lattices']]
        == [(27, 5), (27, 6), (31, 5), (63728127, 10), (2**55 - 1, 1), (2**55 - 1, 12)],
        'all square/wide source cases',
    )
    for item in data['lattices']:
        m, h = item['m'], item['h']
        X, p, b, O = orbit(m, h + max(v['K'] for v in item['wide']))
        A0, g0 = rows(b, O, h, h)
        c0 = item['square']['c0']
        v = [
            (-1) ** j * determinant([row[:j] + row[j + 1 :] for row in A0])
            for j in range(h + 1)
        ]
        D = abs(reduce(gcd, v))
        N0 = abs(dot(X, c0))
        need(
            D == item['square']['D0'] and c0 == [t // D for t in v],
            'full primitive square cofactors',
        )
        need(
            g0 == item['square']['row_gcds'] and N0 == item['square']['N0'],
            'square source and row contents',
        )
        need(abs(determinant([X[: h + 1]] + A0)) == N0 * D, 'augmented square source')
        for record in item['wide']:
            K = record['K']
            A, contents = rows(b, O, h, K)
            B = kernel(A)
            N = image(B, X)
            pi2 = projection2(B, X[: K + 1])
            B0 = zero_basis(B, X)
            need(
                N > 0 and N == divisor([X[: K + 1]] + A) // divisor(A) == record['N_r'],
                'full source image',
            )
            need(N0 % N == 0 and N % 16**h == 0, 'embedded source divisibility')
            need(
                determinant(gram(B)) * pi2 == determinant(gram(B0)) * N**2,
                'source covolume identity',
            )
            need(
                contents == record['row_gcds'] and divisor(A) == record['d_h(A_r)'],
                'wide full row content',
            )
            need(
                all(
                    A[i][: h + 1] == [record['rho'][i] * t for t in A0[i]]
                    for i in range(h)
                ),
                'square embedding row scales',
            )
            I = divisor([row[h + 1 :] for row in B]) if K > h else 1
            need(
                I
                == record['I_r']
                == divisor([row[: h + 1] for row in A]) // divisor(A),
                'last-coordinate image index',
            )
            c = record['mu_vec']
            S = linear_check(m, h, K, c)[-1]
            need(
                S != 0 and F(S, 16**h) == F(record['mu_phi/16^h']),
                'retained nonzero source',
            )
            need(S**2 <= dot(c, c) * pi2, 'exact projected source floor')
            need(
                max(map(abs, c)) == record['mu_search'],
                'witness height, not an optimum claim',
            )
    for m, limit, key in [
        (27, 10, 'normal_recurrence_27'),
        (2**55 - 1, 14, 'normal_recurrence_all_odd'),
    ]:
        X, p, b, O = orbit(m, 2 * limit + 2)
        Y = [F(x, 3**o) for x, o in zip(X, O)]
        normals = []
        for r in range(1, limit + 1):
            H = Matrix(r, r, lambda i, j: Y[i + j])
            D = H.det()
            if D:
                normals.append((r, D, H))
        transitions = []
        for (r, D, H), (s1, D1, _) in zip(normals, normals[1:]):
            a = H.inv() * Matrix([Y[i + r] for i in range(r)])
            residual = lambda i: Y[i + r] - sum(a[j] * Y[i + j] for j in range(r))
            s = next(i for i in range(r, s1) if residual(i))
            k = s1 - r
            need(
                s + 1 == s1 and D1 == (-1) ** (k * (k - 1) // 2) * D * residual(s) ** k,
                'normal-index first-residual identity',
            )
            transitions.append([r, s1])
        need(transitions == data[key], 'complete retained normal transitions')
    return True


def formal_checks():
    data = asset('formal_tensor')
    need(
        [(v['m'], v['h'], v['K']) for v in data]
        == [(27, 5, 5), (27, 5, 8), (27, 6, 6), (31, 5, 5)],
        'formal polynomial domains',
    )
    for item in data:
        m, h, K = item['m'], item['h'], item['K']
        X, p, b, O = orbit(m, h + K)
        A, _ = rows(b, O, h, K)
        B = kernel(A)
        pairs = list(combinations_with_replacement(range(K + 1), 2))
        constraints = [q for row in A for q in derivative_rows(pairs, row)]
        C = kernel(constraints)
        value = [X[j] * X[k] for j, k in pairs]
        need(
            len(C) == len(B) * (len(B) + 1) // 2 == item['formal_dimension'],
            'symmetric kernel dimension',
        )
        need(
            rank(constraints) == item['formal_rank']
            and len(pairs) == item['monomials'],
            'dependent formal constraints',
        )
        need(
            image(C, value) == image(B, X) ** 2 == item['source_image_quadratic'],
            'formal source image is squared',
        )
    return True


def check_quadratic(item):
    m, h, K, a = item['m'], item['h'], item['K'], item['a']
    X, p, b, O = orbit(m, h + K + 1, a)
    pairs, A, _ = quadratic_rows(X, p, b, O, h, K, a)
    B = kernel(A)
    functional = [X[j] * X[k] for j, k in pairs]
    N = image(B, functional)
    need(
        N == item['source_image']
        and len(B) == item['dimension']
        and rank(A) == item['rank'],
        'quadratic rank and complete source image',
    )
    if not N:
        return
    c = item['vector']
    need(
        len(c) == len(pairs) and all(dot(row, c) == 0 for row in A),
        'complete quadratic support and rows',
    )
    S = dot(functional, c)
    need(
        S > 0
        and S % 16 ** (2 * h) == 0
        and S // 16 ** (2 * h) == item['source_quotient'],
        'quadratic original value',
    )
    for i in range(h + 1):
        need(
            quadratic_value(c, pairs, X, O, i, a) == F(S, 16 ** (2 * i)),
            'every quadratic transport endpoint',
        )
    price = sum(abs(t * X[j] * X[k]) for t, (j, k) in zip(c, pairs))
    need(
        price >= S and max(map(abs, c)) == item['witness_height'],
        'complete original quadratic price',
    )
    display(log2(price) - 8 * h, item['weighted_price_bits'])
    LA, _ = rows(b, O, h, K, a)
    need(rank(LA) == item['linear_rank'], 'same-width linear rank')
    C2 = [[0] * (K + 1) for _ in range(K + 1)]
    for t, (j, k) in zip(c, pairs):
        C2[j][k] += t * (2 if j == k else 1)
        if j != k:
            C2[k][j] += t
    need(
        all(dot(row, v) == 0 for row in LA for v in C2)
        == item['formal_translation_invariant'],
        'actual versus formal quadratic',
    )
    lifted, pp, bb, oo = orbit(m + 16 ** (h + K), h + K, a)
    need(
        pp == p[: h + K] and bb == b[: h + K] and oo == O[: h + K + 1],
        'same finite word on a separately marked source',
    )
    failure = next(
        (
            i
            for i in range(h)
            if 256 * quadratic_value(c, pairs, lifted, oo, i + 1, a)
            != quadratic_value(c, pairs, lifted, oo, i, a)
        ),
        None,
    )
    need(
        failure == item['same_word_lift_first_failed_row'],
        'actual-state dependence survives identical parity',
    )
    reduced = item.get('basis')
    if reduced is not None:
        saturated_basis(A, reduced)
        need(
            sum(dot(functional, v) == 0 for v in reduced)
            == item['zero_source_basis_rows'],
            'retained short source-zero directions',
        )
        need(
            [max(map(abs, v)).bit_length() for v in reduced]
            == item['basis_height_bits'],
            'retained basis heights',
        )


def quadratic_checks():
    data = asset('quadratic')
    need(
        [(v['m'], v['h'], v['K']) for v in data]
        == [
            (27, 5, 2),
            (27, 6, 3),
            (27, 10, 4),
            (31, 5, 2),
            (63728127, 10, 4),
            (63728127, 20, 6),
            (63728127, 40, 9),
        ],
        'seven actual quadratic cases',
    )
    controls = asset('controls')['orbits']
    need(
        [(v['m'], v['a'], v['h'], v['K']) for v in controls]
        == [
            (-5, 3, 10, 4),
            (-17, 3, 10, 4),
            (7, 5, 10, 4),
            (7, 5, 20, 6),
            (2**55 - 1, 3, 6, 3),
        ],
        'all signed, native-five and all-odd quadratic controls',
    )
    for item in data + controls:
        check_quadratic(item)
    need(
        all(v['linear_rank'] == v['K'] + 1 for v in data),
        'all seven witnesses exceed the formal linear bank',
    )
    return True


def product_shift_checks():
    data = asset('cross_scale')
    need(len(data) == 4, 'all four product controls')
    for item in data:
        m, h1, h2, K1, K2 = (item[k] for k in ('m', 'h1', 'h2', 'K1', 'K2'))
        c, d = item['c'], item['d']
        s = linear_check(m, h1, K1, c)[-1]
        t = linear_check(m, h2, K2, d)[-1]
        need(
            [s // 16**h1, t // 16**h2] == item['source_quotients'],
            'product original quotients',
        )
        need(
            valuation(s * t) == item['v2_product'] == valuation(s) + valuation(t),
            'no new product divisibility',
        )
        X, p, b, O = orbit(m, h2 + max(K1, K2) + 2)
        i = h1 + 1
        residual = 256 * linear_value(c, X, O, i) * linear_value(
            d, X, O, i
        ) - linear_value(c, X, O, i - 1) * linear_value(d, X, O, i - 1)
        need(
            residual == F(item['first_unpaid_product_residual']) and residual != 0,
            'first unpaid product step fails',
        )
        n = max(len(c), len(d))
        cp, dp = c + [0] * (n - len(c)), d + [0] * (n - len(d))
        g = gcd(s, t)
        z = [(t // g) * x - (s // g) * y for x, y in zip(cp, dp)]
        content = reduce(gcd, z)
        need(
            content == item['zero_source_repair_content']
            and [v // content for v in z] == item['zero_source_repair'],
            'full elimination content',
        )
        need(
            linear_check(m, h1, n - 1, item['zero_source_repair'])[-1] == 0,
            'source elimination has zero original value',
        )
    base = next(v['c'] for v in data if v['m'] == 27 and v['h1'] == 6)
    for item in asset('controls')['shifts']:
        m, h, K, d = (item[k] for k in ('m', 'h', 'K', 'shift'))
        X, p, b, O = orbit(m, h + K + d + 1)
        exponents = [O[d] + O[j] - O[d + j] for j in range(K + 1)]
        q = max(0, -min(exponents))
        z = [0] * d + [base[j] * 3 ** (q + exponents[j]) for j in range(K + 1)]
        content = reduce(gcd, z)
        z = [t // content for t in z]
        S = linear_check(m, h - d, K + d, z)[-1]
        need(z == item['vector'] and content == item['content'], 'full primitive shift')
        need(
            S == item['source_after']
            and valuation(S) == valuation(dot(X, base)) - 4 * d,
            'exact binary precision loss',
        )
    for m, wanted in [(27, 59), (31, 56), (63728127, 376)]:
        x, o = m, 0
        for u in range(1, wanted + 1):
            odd = x % 2
            o += odd
            x = (3 * x + 1) // 2 if odd else x // 2
            if 3**o < 2**u:
                break
        need(u == wanted and 3**o < 2**u, 'literal first coefficient dip')
    return True


def polynomial_checks():
    data = asset('power_lemma')
    need([v['degree'] for v in data['powers']] == [2, 3, 4], 'all power degrees')
    X, p, b, O = orbit(2**64 - 1, 12)
    Y = [F(x, 3**o) for x, o in zip(X, O)]
    need(all(v == 81 for v in p), 'one actual all-odd finite source')
    for item in data['powers']:
        d = item['degree']
        coefficients = [F(1)]
        for k in range(d + 1):
            root = F(1, 16 ** (d - k) * 81**k)
            new = [F(0)] * (len(coefficients) + 1)
            for j, t in enumerate(coefficients):
                new[j] -= root * t
                new[j + 1] += t
            coefficients = new
        derivative = [v / 16 ** ((d - 1) * j) for j, v in enumerate(coefficients)]
        need(
            coefficients == list(map(F, item['recurrence']))
            and derivative == list(map(F, item['derivative_recurrence'])),
            'power recurrence coefficients',
        )
        for n in range(6):
            need(
                sum(v * Y[n + j] ** d for j, v in enumerate(coefficients)) == 0
                and sum(v * Y[n + j] for j, v in enumerate(derivative)) == 0,
                'finite power and differentiated recurrence',
            )
        for x in range(d + 1):
            need(
                sum(
                    v * (F(x + 1, 16**j) - F(1, 81**j)) ** d
                    for j, v in enumerate(coefficients)
                )
                == 0,
                'degree-d local polynomial identity',
            )
        negative = [-F(1, 81**j) for j in range(2)]
        q = [-F(1, 81**d), F(1)]
        need(
            sum(v * negative[j] ** d for j, v in enumerate(q)) == 0,
            'negative fixed-orbit power recurrence',
        )
        failed = sum(v * negative[j] / 16 ** ((d - 1) * j) for j, v in enumerate(q))
        need(
            failed == F(item['negative_control_residual']) and failed != 0,
            'escape omission is false',
        )
    count = 0
    for t in range(1, 9):
        for bits in product((0, 1), repeat=t):
            p, b, q = 1, 0, 1
            for bit in bits:
                if bit:
                    p *= 3
                    b = 3 * b + q
                q *= 2
            need(0 <= F(b, p * q) <= F(1, 6), 'all local beta bounds')
            count += 1
    need(count == data['beta_words_checked'] == 510, 'complete beta-word domain')
    return True


def persistence_checks():
    data = asset('persistence')
    need(
        len(data['cross_height']) == 4
        and len(data['derivative_bank']) == 5
        and len(data['repeated_word_controls']) == 2,
        'complete persistence domains',
    )
    for item in data['cross_height']:
        m, h, K = (item[k] for k in ('m', 'h', 'K'))
        X, p, b, O = orbit(m, h + K + 8)
        pairs, A, _ = quadratic_rows(X, p, b, O, h, K)
        z = item['primitive']
        need(
            reduce(gcd, z) == 1 and all(dot(row, z) == 0 for row in A),
            'primitive overlap kernel',
        )
        need(quadratic_value(z, pairs, X, O, 0) == 0, 'overlap has zero original value')
        failure = next(
            (i for i in range(h + 8) if quadratic_value(z, pairs, X, O, i)), None
        )
        need(
            failure == item['first_unpaid_failure'] == h + 1,
            'quadratic persistence stops at the first unpaid row',
        )
        ct = [t * 3 ** (O[j] + O[k]) for t, (j, k) in zip(z, pairs)]
        a = [F(1, 16**j) for j in range(K + 1)]
        need(len(item['roots']) == h + 1, 'all overlap roots')
        for rec in item['roots']:
            i = rec['i']
            beta = [
                F(X[i + j], 3 ** (O[i + j] - O[i])) - a[j] * X[i] for j in range(K + 1)
            ]
            aa = sum(t * a[j] * a[k] for t, (j, k) in zip(ct, pairs))
            bb = sum(
                t * (a[j] * beta[k] + a[k] * beta[j]) for t, (j, k) in zip(ct, pairs)
            )
            cc = sum(t * beta[j] * beta[k] for t, (j, k) in zip(ct, pairs))
            need(
                [aa, bb, cc] == list(map(F, rec['coefficients']))
                and aa * X[i] ** 2 + bb * X[i] + cc == 0,
                'exact local root polynomial',
            )
            need(
                any((aa, bb, cc)) and 2 * aa * X[i] + bb != 0,
                'finite root does not license differentiation',
            )
        need(
            len({tuple(b[i : i + K]) for i in range(h + 1)}) == h + 1,
            'distinct paid local words',
        )
    for item in data['derivative_bank'] + data['repeated_word_controls']:
        m, h, K = (item[k] for k in ('m', 'h', 'K'))
        X, p, b, O = orbit(m, h + K + 2)
        pairs, A, _ = quadratic_rows(X, p, b, O, h, K)
        D = derivative_rows(pairs, [3 ** O[j] * 16 ** (K - j) for j in range(K + 1)])
        B = kernel(A + D)
        value = [X[j] * X[k] for j, k in pairs]
        N = image(B, value)
        need(
            N == item['source_image'] and len(B) == item['dimension'],
            'derivative-invariant source image',
        )
        if not N:
            continue
        c = item['vector']
        need(
            all(dot(row, c) == 0 for row in A + D),
            'full transport and derivative constraints',
        )
        S = dot(value, c)
        offsets = [F(X[j]) - m * F(3 ** O[j], 16**j) for j in range(K + 1)]
        need(
            sum(t * offsets[j] * offsets[k] for t, (j, k) in zip(c, pairs)) == S,
            'complete offset source identity',
        )
        paid = sum(abs(t) * offsets[j] * offsets[k] for t, (j, k) in zip(c, pairs))
        need(
            paid >= abs(S) >= 16 ** (2 * h),
            'offset price is not a contradiction certificate',
        )
        display(log2(paid) - 8 * h, item['offset_price_bits'])
    return True


def chain_check(chain, backward=False):
    m, h0, H, r = (chain[k] for k in ('m', 'h0', 'H', 'r'))
    need(
        m == 63728127 and h0 == 10 and r == 8 and H in (20, 30, 40),
        'unchanged-source continuation domain',
    )
    need(
        [v['h'] for v in chain['records']] == list(range(h0, H)),
        'every consecutive continuation height',
    )
    X, p, b, O = orbit(m, 2 * H + r + 2)
    initial = chain['initial']
    need(
        linear_check(m, h0, h0 + r, initial)[-1] == 16**h0,
        'complete initial source and rows',
    )
    if backward:
        by_height = {row['h']: row['relation'] for row in chain['records']}
        by_height[H] = chain['terminal']
        for rec in chain['records']:
            h = rec['h']
            old, new = by_height[h], by_height[h + 1]
            need(
                linear_check(m, h, h + r, old)[-1] == 16**h, 'backward original source'
            )
            padded = old + [0] * (len(new) - len(old))
            need(
                rec['correction'] == [x - 16 * y for x, y in zip(new, padded)],
                'backward complete new-coordinate correction',
            )
        need(
            linear_check(m, H, H + r, chain['terminal'])[-1] == 16**H,
            'complete backward terminal source',
        )
    else:
        old = initial
        previous = norm(initial, O) / 16**h0
        increases = []
        for rec in chain['records']:
            h, K = rec['h'], rec.get('K', rec.get('Knext'))
            new = rec.get('relation', rec.get('source_relation'))
            padded = old + [0] * (len(new) - len(old))
            z = rec['correction']
            need(
                new == [16 * x + y for x, y in zip(padded, z)],
                'exact source-zero continuation',
            )
            need(
                dot(X, z) == 0 and linear_check(m, h + 1, K, new)[-1] == 16 ** (h + 1),
                'complete original row and source payment',
            )
            current = norm(new, O) / 16 ** (h + 1)
            if current > previous:
                increases.append(h + 1)
            old, previous = new, current
        return increases


def continuation_checks():
    chain_check(asset('coherence'))
    data = asset('weighted_chain')
    need(
        chain_check(data['forward']) == [25, 28, 29, 36],
        'exact nonmonotone weighted heights',
    )
    need([b['H'] for b in data['backward']] == [20, 30, 40], 'all backward horizons')
    for b in data['backward']:
        chain_check(b, True)
        need(
            b['initial'] == data['forward']['initial'],
            'literal shared initial boundary',
        )
    forward = data['forward']
    X, p, b, O = orbit(forward['m'], 2 * forward['H'] + forward['r'] + 2)
    old = {forward['h0']: forward['initial']}
    for rec in forward['records']:
        old[rec['h'] + 1] = rec['relation']
    floors = asset('weighted_floor')
    need(
        [v['h'] for v in floors] == [10, 20, 30, 39],
        'all complete correction-bound cases',
    )
    for rec in floors:
        h, K = rec['h'], rec['K']
        A, _ = rows(b, O, h + 1, K)
        B = kernel(A[:h] + [X[: K + 1]])
        W = weight(O, K)
        target = -16 * dot(A[h], old[h])
        pi2 = projection2(
            [[t * w for t, w in zip(c, W)] for c in B],
            [F(t, w) for t, w in zip(A[h], W)],
        )
        lower2 = F(target**2, pi2 * 256 ** (2 * K) * 16 ** (2 * h + 2))
        need(
            lower2 == F(rec['lower_squared']), 'exact forced weighted correction floor'
        )
        zero = rec['rounding_basis']
        saturated_basis(A + [X[: K + 1]], zero)
        scaled = [[t * w for t, w in zip(c, W)] for c in zero]
        U, norms = gram_schmidt(scaled)
        cover2 = sum(norms) / F(4 * 256 ** (2 * K) * 16 ** (2 * h + 2))
        need(
            cover2 == F(rec['normalized_cover_squared']),
            'complete retained covering basis cost',
        )
        bound2 = (K + 1) * (lower2 + cover2)
        need(
            bound2 == F(rec['complete_upper_squared']),
            'squared full correction upper bound',
        )
        z = rec['fresh_correction']
        need(
            dot(X, z) == 0
            and all(dot(row, z) == 0 for row in A[:h])
            and dot(A[h], z) == target,
            'all affine correction constraints',
        )
        need(
            norm(z, O) ** 2 / 16 ** (2 * h + 2) <= bound2,
            'actual correction satisfies complete bound',
        )
    q = {v['h']: F(v['lower_squared']) for v in floors}
    need(q[30] > q[20], 'forced cost is not monotone on this chain')
    return True


def analytic_native_checks():
    data = asset('analytic_controls')
    need(
        [(v['m'], v['multiplier'], v['h'], v['K']) for v in data['native']]
        == [
            (27, 3, 5, 8),
            (31, 3, 5, 8),
            (63728127, 3, 40, 48),
            (-5, 3, 10, 18),
            (-17, 3, 10, 18),
            (-17, 3, 20, 28),
            (7, 5, 10, 18),
            (7, 5, 20, 28),
            (7, 5, 40, 48),
            (2**255 - 1, 3, 10, 14),
            (2**255 - 1, 3, 20, 24),
        ],
        'all signed and native analytic domains',
    )
    for item in data['native']:
        m, a, h, K = (item[k] for k in ('m', 'multiplier', 'h', 'K'))
        X, p, b, O = orbit(m, h + K + 2, a)
        A, _ = rows(b, O, h, K, a)
        B = kernel(A)
        N = image(B, X)
        need(
            N == item['source_image'] and len(B) == item['dimension'],
            'native full source image',
        )
        need(X[h + K] == item['endpoint'], 'native actual endpoint')
        if not N:
            continue
        c = item['vector']
        need(
            linear_check(m, h, K, c, a)[-1] == N,
            'native witness uses its actual source generator',
        )
        need(
            F(item['analytic_norm']) == norm(c, O, a) / N
            and F(item['critical_norm']) == norm(c, O, a, F(1, 16)) / N,
            'native complete actual-column norms',
        )
        need(
            (N == 16**h) == item['source_one_admitted'],
            'source-one admission is not presumed',
        )
    return True


def formal_boundary_checks():
    data = asset('controls')['formal_growth']
    O, b, g, Y, bits = formal_word(128)
    need(
        O == data['O'] and ''.join(map(str, bits)) == data['bits'],
        'literal formal polynomial-growth word',
    )
    for n, t in enumerate(g):
        need(
            F(5, 3 * (n + 5) ** 2) < 16**n * t <= F(19, (n + 5) ** 2),
            'inverse-square formal carry mass',
        )
    for item in data['admission']:
        source = item['source']
        x = source
        for bit in bits[: 4 * item['blocks']]:
            need(x % 2 == bit, 'each marked finite least source admits its entire word')
            x = (3 * x + 1) // 2 if bit else x // 2
        need(
            x == item['endpoint'] and source.bit_length() == item['source_bits'],
            'finite admitted endpoint, without a fixed infinite original',
        )
    critical = asset('analytic_controls')['critical_escape']
    for item in critical['rows']:
        J = item['J']
        coefficient = 1 / Y[J]
        need(
            F(item['critical_norm']) == coefficient / 16**J <= 1, 'critical source mass'
        )
        need(
            coefficient * Y[J] == 1
            and max(coefficient * g[J + i] for i in range(4))
            <= 65 / (Y[J] * 3 ** O[J]),
            'critical fixed-row residual control',
        )
    exact = asset('critical_exact')
    need(
        [(v['h'], v['J']) for v in exact['records']]
        == [(h, J) for h in (3, 6) for J in (16, 32, 64, 120)],
        'all exact critical-correction cases',
    )
    for item in exact['records']:
        h, J = item['h'], item['J']
        a = list(map(F, item['vector']))
        need(len(a) == J + 1 and dot(a, Y) == 1, 'exact critical source pairing')
        need(
            all(sum(t * g[i + j] for j, t in enumerate(a)) == 0 for i in range(h)),
            'all critical carry rows vanish exactly',
        )
        cost = sum(abs(t) / 16**j for j, t in enumerate(a))
        need(cost == F(item['critical_norm']), 'complete critical correction norm')
        need(
            a[J] == 1 / Y[J]
            and all(not t or j in item['pivots'] or j == J for j, t in enumerate(a)),
            'fixed-support correction and tail atom',
        )
    return True


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for label, operation in (
        ('full source images, widening indices and normal-index gaps', lattice_checks),
        ('formal polynomial dimension and exact source image', formal_checks),
        ('actual quadratic transport, full prices and source lifts', quadratic_checks),
        (
            'product, source elimination, shift loss and first dips',
            product_shift_checks,
        ),
        ('power differentiation, escape control and beta bounds', polynomial_checks),
        ('cross-height roots and derivative-compatible offsets', persistence_checks),
        (
            'complete forward/backward continuations and weighted correction bounds',
            continuation_checks,
        ),
        (
            'native signed, five-multiplier and all-odd source admission',
            analytic_native_checks,
        ),
        (
            'formal analytic boundary and exact critical-row mass escape',
            formal_boundary_checks,
        ),
    ):
        try:
            checker.check(label, operation())
        except Exception as exc:
            checker.check(label, False, f'{type(exc).__name__}: {exc}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
