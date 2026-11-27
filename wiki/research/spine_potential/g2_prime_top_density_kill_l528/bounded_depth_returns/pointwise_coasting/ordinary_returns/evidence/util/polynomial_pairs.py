"""Exact polynomial initialization and transport on fixed ordinary prefixes.

Complete finite histories, strict original payment, native controls, the
critical-point denominator law and coordinate-specific form evaluations.
No infinite-GE occurrence theorem is supplied by these checks.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from math import isqrt

from .arithmetic import require

sys.set_int_max_str_digits(0)
M = ('1101110', '1110110')
FIXTURES = (
    173654016,
    14038596381612258492094717403681372,
    14038596381612258492094717403681371,
)


def T(x, q=3, c=1):
    return (q * x + c) // 2 if x & 1 else x // 2


def v2(x):
    require(x, 'x')
    if isinstance(x, F):
        return v2(x.numerator) - v2(x.denominator)
    x = abs(x)
    return (x & -x).bit_length() - 1


def price(n):
    e = v2(n + 1)
    return (n + 1 >> e, e)


def word(n, steps, q=3, c=1):
    w = ''
    for _ in range(steps):
        w += str(n & 1)
        n = T(n, q, c)
    return (w, n)


def orbit(n, cap=200000):
    xs, lookup = ([], {})
    while n not in lookup:
        require(len(xs) < cap, 'len(xs) < cap')
        lookup[n] = len(xs)
        xs.append(n)
        n = T(n)
    return (xs, lookup[n])


def at(xs, start, t):
    return xs[t] if t < len(xs) else xs[start + (t - start) % (len(xs) - start)]


def affine(w, q=3, c=1):
    a, b = (F(1), F(0))
    for bit in w:
        if bit == '1':
            a, b = (q * a / 2, (q * b + c) / 2)
        else:
            a, b = (a / 2, b / 2)
    return (a, b)


def quadratic_value(p, y):
    a, b, c = p
    return a * y * y + b * y + c


def transport(p, U, V):
    a, b, c = p
    A, B = affine(U)
    C, D = affine(V)
    out = (
        A * a / (C * C),
        A * (b / C - 2 * a * D / (C * C)),
        A * (a * D * D / (C * C) - b * D / C + c) + B,
    )
    old_vertex, new_vertex = (-b / (2 * a), -out[1] / (2 * out[0]))
    require(new_vertex == C * old_vertex + D, 'new_vertex == C * old_vertex + D')
    return out


def merger_data(p, x, y):
    require(quadratic_value(p, y) == x, 'quadratic_value(p, y) == x')
    a, b, c = p
    delta = (b - 1) ** 2 - 4 * a * c
    r = 2 * a * y + b - 1
    require(delta == r * r - 4 * a * (x - y), 'delta == r * r - 4 * a * (x - y)')
    square = (
        delta >= 0
        and isqrt(delta.numerator) ** 2 == delta.numerator
        and (isqrt(delta.denominator) ** 2 == delta.denominator)
    )
    return {
        'coefficients': p,
        'vertex': -b / (2 * a),
        'vertex_v2': v2(-b / (2 * a)),
        'discriminant': delta,
        'gap': x - y,
        'discriminant_is_rational_square': square,
        'integer_root_test_at_actual_y': x == y,
        'root_square_expression': r,
    }


def first_merger(xs, ys):
    ylook = {y: s for s, y in reversed(list(enumerate(ys)))}
    t = next((t for t, x in enumerate(xs) if x in ylook))
    return (t, ylook[xs[t]], xs[t])


def source_pair(k):
    require(k >= 2, 'k >= 2')
    e = 2 * k - 1
    n, m = (2**e - 1, 2**k - 1)
    j = k - 1
    require(n >> j == m, 'n >> j == m')
    require(
        price(n) == (1, e) and price(m) == (1, k),
        'price(n) == (1, e) and price(m) == (1, k)',
    )
    r = v2(3**k - 1)
    t0, s0 = (2 * k + 2 + v2(k), k + r)
    A = 9**k - 1 >> 3 + v2(k)
    B = 3**k - 1 >> r
    require(
        word(n, t0)[1] == A and word(m, s0)[1] == B,
        'word(n, t0)[1] == A and word(m, s0)[1] == B',
    )
    require(
        t0 > n.bit_length() and s0 > m.bit_length(),
        't0 > n.bit_length() and s0 > m.bit_length()',
    )
    if k & 1:
        P = (F(1, 2), F(1, 2), F(0))
    else:
        P = (F(2 ** (r - 1)), F(1), F(0))
    require(quadratic_value(P, B) == A, 'quadratic_value(P, B) == A')
    xs, xc = orbit(n)
    ys, yc = orbit(m)
    require(
        set(xs[xc:]) == {1, 2} and set(ys[yc:]) == {1, 2},
        'set(xs[xc:]) == {1, 2} and set(ys[yc:]) == {1, 2}',
    )
    first = first_merger(xs, ys)
    dt, ds, value = first_merger(xs[t0:], ys[s0:])
    t, s = (dt + t0, ds + s0)
    inputword, outputword = (word(A, t - t0)[0], word(B, s - s0)[0])
    require(t >= t0 and s >= s0, 't >= t0 and s >= s0')
    Q = transport(P, inputword, outputword)
    merger = merger_data(Q, value, value)
    require(
        merger['discriminant'] == merger['root_square_expression'] ** 2,
        "merger['discriminant'] == merger['root_square_expression'] ** 2",
    )
    require(
        merger['vertex_v2'] == -r - (s - s0)
        if not k & 1
        else merger['vertex_v2'] == -1 - (s - s0),
        "merger['vertex_v2'] == -r - (s - s0) if not k & 1 else merger['vertex_v2'] == -1 - (s - s0)",
    )
    labels, x, cut = ([], A, t0)
    while word(x, 7)[0] in M:
        w, x = word(x, 7)
        labels.append(M.index(w))
        cut += 7
    cadence = []
    for h in range(len(labels) // 2 + 1):
        t1, s1 = (t0 + 14 * h, s0 + 7 * h)
        x1, y1 = (at(xs, xc, t1), at(ys, yc, s1))
        U, V = (word(A, t1 - t0)[0], word(B, s1 - s0)[0])
        R = transport(P, U, V)
        record = merger_data(R, x1, y1)
        record.update(
            {
                'input_clock': t1,
                'output_clock': s1,
                'input': x1,
                'output': y1,
                'output_word': V,
            }
        )
        cadence.append(record)
    native = {}
    for q, c in ((3, 1), (3, -1), (5, 1)):
        wa, xa = word(n, t0, q, c)
        wb, yb = word(m, s0, q, c)
        native[f'{q},{c}'] = {
            'input': xa,
            'output': yb,
            'input_word': wa,
            'output_word': wb,
            'quadratic_identity': quadratic_value(P, yb) == xa,
        }
    require(native['3,1']['quadratic_identity'], "native['3,1']['quadratic_identity']")
    require(
        not native['3,-1']['quadratic_identity']
        and not native['5,1']['quadratic_identity'],
        'both native controls fail this positive-three quadratic initialization',
    )
    return {
        'k': k,
        'n': n,
        'm': m,
        'j': j,
        'n_price': price(n),
        'm_price': price(m),
        'entry': [t0, s0, A, B],
        'quadratic': P,
        'ge_labels_from_entry': labels,
        'ge_end': cut,
        'next_input_word': word(x, 7)[0],
        'output_first_word': word(B, 7)[0],
        'max_output_complete': max(ys),
        'max_output_from_entry': max(ys[s0:]),
        'first_common_future': first,
        'first_common_future_after_both_entries': [t, s, value],
        'first_one': [xs.index(1), ys.index(1)],
        'first_source_price_drop': next(
            (i for i, x in enumerate(xs) if price(x) < price(n))
        ),
        'post_entry_merger_quadratic': merger,
        'cadence': cadence,
        'native_controls': native,
    }


def formal_word_tests():
    P = (F(1, 2), F(1, 2), F(0))
    cases = []
    for a in range(2):
        for b in range(2):
            for c in range(2):
                U, V = (M[a] + M[b], M[c])
                R = transport(P, U, V)
                require(R != P, 'R != P')
                require(v2(-R[1] / (2 * R[0])) == -8, 'v2(-R[1] / (2 * R[0])) == -8')
                residual = tuple((a - b for a, b in zip(R, P)))
                cases.append(
                    {
                        'input_labels': [a, b],
                        'output_label': c,
                        'new_polynomial': R,
                        'vertex': -R[1] / (2 * R[0]),
                        'identity_residual_in_current_output_Y': residual,
                        'fixture_residual_signs': [
                            (quadratic_value(residual, y) > 0)
                            - (quadratic_value(residual, y) < 0)
                            for y in FIXTURES
                        ],
                        'preserves_triangular': False,
                    }
                )
    count = 0
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for ell in range(1, 9):
            for residue in range(2**ell):
                w = word(residue, ell, q, c)[0]
                C, D = affine(w, q, c)
                for r in (1, 2, 3, 6):
                    vertex = C * F(-1, 2**r) + D
                    require(v2(vertex) == -r - ell, 'v2(vertex) == -r - ell')
                    count += 1
    return {
        'two_to_one_word_cases': cases,
        'vertex_denominator_checks_including_native_controls': count,
        'scope': 'Exact quadratic transport identity; not a barrier to arbitrary pointwise gates.',
    }


def two_block_fixed_pair():
    U = M[0] + M[1]
    A, B = affine(U)
    r = -int(B * 2**14) * pow(3**10, -1, 2**14) % 2**14
    target, k = (1 + 8 * r, 0)
    for bits in range(4, 18):
        if pow(9, k, 2**bits) != target % 2**bits:
            k += 2 ** (bits - 4)
        require(
            pow(9, k, 2**bits) == target % 2**bits,
            'pow(9, k, 2 ** bits) == target % 2 ** bits',
        )
    require((r, k) == (5211, 1027), '(r, k) == (5211, 1027)')
    result = source_pair(k)
    require(
        result['ge_labels_from_entry'][:2] == [0, 1],
        "result['ge_labels_from_entry'][:2] == [0, 1]",
    )
    require(
        result['entry'][0] == 2056 and result['entry'][1] == 1028,
        "result['entry'][0] == 2056 and result['entry'][1] == 1028",
    )
    require(
        result['max_output_complete'] < result['entry'][2],
        "result['max_output_complete'] < result['entry'][2]",
    )
    result['construction'] = {
        'target_word': U,
        'residue_mod_16384': r,
        'exponent_mod_16384': k,
        'fixed_originals': ['2**2053-1', '2**1027-1'],
    }
    X, Y = result['entry'][2:]
    h = 0
    lhs, rhs = (Y + 1, X + 1)
    while lhs < rhs:
        lhs *= 3
        rhs *= 2
        h += 1
    require(3**h * (Y + 1) >= 2**h * (X + 1), '3 ** h * (Y + 1) >= 2 ** h * (X + 1)')
    require(
        3 ** (h - 1) * (Y + 1) < 2 ** (h - 1) * (X + 1),
        '3 ** (h - 1) * (Y + 1) < 2 ** (h - 1) * (X + 1)',
    )
    result['first_possible_output_entry_height_after_s0'] = h
    return result


def cubic_repair():
    k, d = (3, 3)
    n, m = (2 ** (d * k) - 1, 2**k - 1)
    t, s = (d * k + 1, k + 1)
    X, Y = (word(n, t)[1], word(m, s)[1])
    require(n >> (d - 1) * k == m, 'n >> (d - 1) * k == m')
    require((2 * Y + 1) ** d == 2 * X + 1, '2 * X + 1 == (2 * Y + 1) ** d')
    require((n, m, X, Y) == (511, 7, 9841, 13), '(n, m, X, Y) == (511, 7, 9841, 13)')
    xs, xc = orbit(n)
    ys, yc = orbit(m)
    first = first_merger(xs, ys)
    dt, ds, value = first_merger(xs[t:], ys[s + 1 :])
    mt, ms = (dt + t, ds + s + 1)
    U, V = (word(X, mt - t)[0], word(Y, ms - s)[0])
    A, B = affine(U)
    C, D = affine(V)
    vertex = C * F(-1, 2) + D
    require(v2(vertex) == -1 - (ms - s), 'v2(vertex) == -1 - (ms - s)')
    require(
        A * ((2 * ((F(value) - D) / C) + 1) ** d - 1) / 2 + B == value,
        'A * ((2 * ((F(value) - D) / C) + 1) ** d - 1) / 2 + B == value',
    )
    transported_collision = (
        4 * A / C**3,
        A * (6 / C**2 - 12 * D / C**3),
        A * (3 / C - 12 * D / C**2 + 12 * D**2 / C**3) - 1,
        A * (-4 * D**3 / C**3 + 6 * D**2 / C**2 - 3 * D / C) + B,
    )
    collision_forms = []
    for label, coefficients in (
        ('entry', (F(4), F(6), F(2), F(0))),
        ('merger_with_advanced_output', transported_collision),
    ):
        evaluations = []
        for y in FIXTURES:
            z = F(0)
            for coefficient in coefficients:
                z = z * y + coefficient
            evaluations.append(
                {
                    'numeric_argument_in_Y_coordinate': y,
                    'vanishes': z == 0,
                    'sign': (z > 0) - (z < 0),
                }
            )
        collision_forms.append(
            {
                'label': label,
                'coefficients': coefficients,
                'coordinate': 'current output state Y',
                'domain': 'fixed 511/7 pair and its literal branch words at the indicated cut',
                'evaluations': evaluations,
            }
        )
    controls = {}
    for q, c in ((3, 1), (3, -1), (5, 1)):
        x, y = (word(n, t, q, c)[1], word(m, s, q, c)[1])
        controls[f'{q},{c}'] = [x, y, 2 * x + 1 == (2 * y + 1) ** d]
    require(
        not controls['3,-1'][2] and (not controls['5,1'][2]),
        "not controls['3,-1'][2] and (not controls['5,1'][2])",
    )
    return {
        'n': n,
        'm': m,
        'j': (d - 1) * k,
        'prices': [price(n), price(m)],
        'entry': [t, s, X, Y],
        'polynomial': 'P_d(Y)=((2Y+1)**d-1)/2; here d=3',
        'entry_critical_point': '-1/2',
        'first_common_future': first,
        'first_common_future_with_advanced_output': [mt, ms, value],
        'critical_point_at_merger': vertex,
        'critical_point_valuation_at_merger': v2(vertex),
        'native_controls': controls,
        'scalar_collision_forms': collision_forms,
        'scope': 'Affine word transport preserves degree and transports the critical point by the output affine word.',
    }


def old_fixed_pair():
    n, m, u, e, b = (270271, 8445, 4223, 6, 1)
    require(
        price(n) == (u, e) and price(m) == (u, b) and (n >> 5 == m),
        'price(n) == (u, e) and price(m) == (u, b) and (n >> 5 == m)',
    )
    a = F(3 ** (e - 2 * b), u)
    initial = (a, 2 * a, a - 1)
    X, Y = (word(n, e)[1], word(m, b)[1])
    require(quadratic_value(initial, Y) == X, 'quadratic_value(initial, Y) == X')
    out = []
    for t, s in ((146, 65), (250, 104)):
        x, y = (word(n, t)[1], word(m, s)[1])
        U, V = (word(X, t - e)[0], word(Y, s - b)[0])
        R = transport(initial, U, V)
        row = merger_data(R, x, y)
        require(row['vertex_v2'] == -(s - b), "row['vertex_v2'] == -(s - b)")
        row.update({'clocks': [t, s], 'states': [x, y]})
        out.append(row)
    require(out[0]['gap'] == 57834163 - 75248, "out[0]['gap'] == 57834163 - 75248")
    require(out[1]['gap'] == 0, "out[1]['gap'] == 0")
    return {
        'n': n,
        'm': m,
        'same_originals': True,
        'initial_clocks': [e, b],
        'initial_polynomial': initial,
        'not_in_price_one_halving_family': True,
        'transported_cuts': out,
    }


def general_initialization():
    records = []
    for n, k in ((31, 3), (511, 3), (270271, 1), (4223 * 2**6 - 1, 3)):
        u, e = price(n)
        require(1 <= k < e, '1 <= k < e')
        m = u * 2**k - 1
        require(
            n >> e - k == m and price(m) == (u, k),
            'n >> e - k == m and price(m) == (u, k)',
        )
        qpower = F(3 ** (e - 2 * k)) if e >= 2 * k else F(1, 3 ** (2 * k - e))
        alpha = qpower / (2 * u)
        P = (4 * alpha, 4 * alpha, alpha - F(1, 2))
        t, s = (e + 1, k + 1)
        X, Y = (word(n, t)[1], word(m, s)[1])
        require(quadratic_value(P, Y) == X, 'quadratic_value(P, Y) == X')
        require(-P[1] / (2 * P[0]) == F(-1, 2), '-P[1] / (2 * P[0]) == F(-1, 2)')
        t1, s1 = (max(t, n.bit_length() + 1), max(s, m.bit_length() + 1))
        U, V = (word(X, t1 - t)[0], word(Y, s1 - s)[0])
        R = transport(P, U, V)
        x1, y1 = (word(n, t1)[1], word(m, s1)[1])
        require(quadratic_value(R, y1) == x1, 'quadratic_value(R, y1) == x1')
        require(
            v2(-R[1] / (2 * R[0])) == -1 - (s1 - s),
            'v2(-R[1] / (2 * R[0])) == -1 - (s1 - s)',
        )
        records.append(
            {
                'n': n,
                'm': m,
                'j': e - k,
                'prices': [price(n), price(m)],
                'initial_cut': [t, s, X, Y],
                'initial_polynomial': P,
                'post_bit_cut': [t1, s1, x1, y1],
                'post_bit_polynomial': R,
            }
        )
    return records


def source_coordinate_forms():
    n, m, t, s, j = (31, 7, 8, 4, 2)
    U, V = (word(n, t)[0], word(m, s)[0])
    A, B = affine(U)
    C, D = affine(V)
    l, d = (C / 4, D - 3 * C / 4)
    Q = (-l * l / 2, A - l * (2 * d + 1) / 2, B - d * (d + 1) / 2)
    require(quadratic_value(Q, 31) == 0, 'quadratic_value(Q, 31) == 0')
    lifted, prefix = (287, 71)
    require(
        word(lifted, t)[0] == U and word(prefix, s)[0] == V,
        'word(lifted, t)[0] == U and word(prefix, s)[0] == V',
    )
    require(lifted >> j == prefix, 'lifted >> j == prefix')
    lx, ly = (word(lifted, t)[1], word(prefix, s)[1])
    require((lx, ly) == (820, 121), '(lx, ly) == (820, 121)')
    require(
        quadratic_value(Q, lifted) == lx - ly * (ly + 1) // 2 == -6561,
        'quadratic_value(Q, lifted) == lx - ly * (ly + 1) // 2 == -6561',
    )
    tests = []
    for N in FIXTURES:
        tests.append(
            {
                'original': N,
                'in_cylinder': N % 256 == 31,
                'value': quadratic_value(Q, N),
                'vanishes': quadratic_value(Q, N) == 0,
            }
        )
    require(
        all(not a['in_cylinder'] and (not a['vanishes']) for a in tests),
        "all((not a['in_cylinder'] and (not a['vanishes']) for a in tests))",
    )
    return {
        'name': 'Q_3(N)=X(N)-Y(N)(Y(N)+1)/2',
        'coordinate': 'original source N, polynomial extension',
        'orbit_domain': 'N>0, N=31 mod 256; literal prefix floor(N/4)=(N-3)/4',
        'identity_family_domain': 'the fixed original N=31 within this cylinder',
        'words': [U, V],
        'clocks': [t, s],
        'quadratic': Q,
        'failed_literal_lift': [lifted, prefix, lx, ly, -6561],
        'evaluations': tests,
        'note': 'No nonvanishing premise is used. The zero at N=31 is a relation certificate, not a merger at 8/4.',
    }


def collision_form_evaluations(records):
    """Evaluate exactly the scalar collision polynomials actually tested.

    These use current-output-state coordinate Y, not original-source N.
    The numeric fixture arguments are substituted in that declared
    coordinate; this does not assert fixture orbit-domain membership.
    """
    evaluations = []
    for label, record in records:
        a, b, c = record['coefficients']
        Fpoly = (a, b - 1, c)
        tests = []
        for y in FIXTURES:
            value = quadratic_value(Fpoly, y)
            tests.append(
                {
                    'numeric_argument_in_Y_coordinate': y,
                    'vanishes': value == 0,
                    'sign': (value > 0) - (value < 0),
                }
            )
        evaluations.append(
            {
                'label': label,
                'coordinate': 'current output state Y',
                'form': Fpoly,
                'domain': 'the fixed source pair and literal input/output branch words recorded at this cut; polynomial extension evaluated here',
                'evaluations': tests,
            }
        )
    return evaluations


def original_relation_forms():
    records = []
    for n in (31, 127, 511, 8191, 2097151, 2**2053 - 1, 270271):
        u, e = price(n)
        k = 1 if n == 270271 else (e + 1) // 2
        j = e - k
        A, B = affine('1' * e + '0')
        C, D = affine('1' * k + '0')
        ell, offset = (C / 2**j, C * (F(1, 2**j) - 1) + D)
        power = F(3 ** (e - 2 * k)) if e >= 2 * k else F(1, 3 ** (2 * k - e))
        alpha = power / (2 * u)
        pa, pb, pc = (4 * alpha, 4 * alpha, alpha - F(1, 2))
        residual = (
            -pa * ell * ell,
            A - 2 * pa * ell * offset - pb * ell,
            B - pa * offset * offset - pb * offset - pc,
        )
        require(residual[0] != 0, 'residual[0] != 0')
        require(
            residual[1] == residual[0] * (1 - n), 'residual[1] == residual[0] * (1 - n)'
        )
        require(residual[2] == -residual[0] * n, 'residual[2] == -residual[0] * n')
        tests = []
        for N in FIXTURES:
            value = (N + 1) * (N - n)
            tests.append(
                {
                    'original_N': N,
                    'vanishes': value == 0,
                    'sign_of_normalized_form': (value > 0) - (value < 0),
                    'in_initial_word_domain': N % 2 ** (e + 1) == n % 2 ** (e + 1),
                }
            )
        require(
            all(not x['vanishes'] and (not x['in_initial_word_domain']) for x in tests),
            "all((not x['vanishes'] and (not x['in_initial_word_domain']) for x in tests))",
        )
        records.append(
            {
                'source': n,
                'coordinate': 'original source N',
                'normalized_form': '(N+1)*(N-source)',
                'normalizing_multiplier': residual[0],
                'domain': f'N>0 and N=source mod 2**{e + 1}; later cut also requires both recorded branch words',
                'evaluations': tests,
            }
        )
    A, B = affine('1' * 9 + '0')
    C, D = affine('1' * 3 + '0')
    for N in (-1, 511, -513):
        Y = C * (F(N + 1, 64) - 1) + D
        require(
            A * N + B == ((2 * Y + 1) ** 3 - 1) / 2,
            'A * N + B == ((2 * Y + 1) ** 3 - 1) / 2',
        )
    records.append(
        {
            'source': 511,
            'coordinate': 'original source N',
            'normalized_cubic_relation_form': '(N+1)*(N-511)*(N+513)',
            'domain': 'N>0 and N=511 mod 1024; later cut also requires both recorded branch words',
            'evaluations': [
                {
                    'original_N': N,
                    'vanishes': (N + 1) * (N - 511) * (N + 513) == 0,
                    'in_initial_word_domain': N % 1024 == 511,
                }
                for N in FIXTURES
            ],
        }
    )
    return records


def price_one_pump():
    checks = []
    for e in (5, 9, 13, 28015):
        bound = 3 ** (e - 1) - 1
        require(bound < 3**e - 1, 'bound < 3 ** e - 1')
        checks.append(
            {
                'e': e,
                'source': f'2**{e}-1',
                'one_pump_output_bound': f'3**{e - 1}-1',
                'proof': 'y=(3**b-1)/2**r <=3**(e-1)-1 for 1<=b<e, r>=0',
            }
        )
    return checks


def default(x):
    if isinstance(x, F):
        return str(x)
    raise TypeError(type(x))


def run():
    out = {
        'price_one_pump': price_one_pump(),
        'halving_pairs': [source_pair(k) for k in (3, 4, 5, 7, 11)],
        'two_block_fixed_pair': two_block_fixed_pair(),
        'cubic_repair': cubic_repair(),
        'formal_tests': formal_word_tests(),
        'old_pair_transport': old_fixed_pair(),
        'general_initialization': general_initialization(),
        'original_coordinate_form': source_coordinate_forms(),
    }
    out['original_relation_forms'] = original_relation_forms()
    records = []
    for p in out['halving_pairs'] + [out['two_block_fixed_pair']]:
        for i, row in enumerate(p['cadence']):
            records.append((f'k={p["k"]}, cadence={i}', row))
        records.append((f'k={p["k"]}, merger', p['post_entry_merger_quadratic']))
    for row in out['old_pair_transport']['transported_cuts']:
        records.append((f'270271/8445 at {row["clocks"]}', row))
    out['scalar_collision_forms'] = collision_form_evaluations(records)
    return out
